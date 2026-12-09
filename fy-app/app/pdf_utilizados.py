"""PDF "Detalle de materiales utilizados": lo que se le entrega al cliente con los
materiales que salieron del stock para su obra, con el precio de cada uno.

Mismo lenguaje visual que el presupuesto y la lista de materiales (marca de
agua, logo, tabla con zebra) -- se reusan esas piezas de pdf_presupuesto.py.

El recargo se aplica sobre el precio de lista: el cliente ve sólo el precio
unitario final (ya con el recargo incluido), no el costo ni el porcentaje.
"""
from __future__ import annotations
import io
from datetime import datetime
import pymupdf
from . import config as cfgmod
from .pdf_presupuesto import _marca_de_agua, _logo, MARGEN, ANCHO, ALTO, NAVY, FONDO_TABLA_OPACIDAD

FIELD_COLOR = (0x28/255, 0x28/255, 0x28/255)
ITEM_COLOR = (0x50/255, 0x50/255, 0x50/255)
FOOTER_COLOR = (0x6e/255, 0x6e/255, 0x6e/255)
ZEBRA = (0.95, 0.95, 0.95)
FILA_ALTO = 20.35
PIE_RESERVA = 70                       # espacio libre abajo en cada página (pie y margen)
_HELV = pymupdf.Font("helv")           # Font.text_length mide bien los acentos
_HEBO = pymupdf.Font("hebo")


def _w(texto: str, size: float) -> float:
    return _HELV.text_length(texto, fontsize=size)


def _plata(n: float) -> str:
    return f"$ {n:,.2f}".replace(",", "@").replace(".", ",").replace("@", ".")


def _cant(n: float) -> str:
    return f"{n:,.3f}".rstrip("0").rstrip(".").replace(",", "@").replace(".", ",").replace("@", ".")


def _recortar(texto: str, ancho: float, size: float) -> str:
    if _w(texto, size) <= ancho:
        return texto
    while texto and _w(texto + "...", size) > ancho:     # "…" no existe en la fuente base del PDF
        texto = texto[:-1]
    return texto.rstrip() + "..."


def calcular(lineas: list[dict]) -> tuple[list[dict], float]:
    """Precio final de cada línea (precio de lista + su recargo) y total. Una
    línea sin precio queda con unitario None y no suma al total."""
    filas, total = [], 0.0
    for l in lineas:
        cantidad = float(l.get("cantidad") or 0)
        base = l.get("precioBase")
        base = float(base) if base not in (None, "") else None
        recargo = float(l.get("recargoPct") or 0)
        unitario = round(base * (1 + recargo / 100), 2) if base is not None else None
        sub = round(unitario * cantidad, 2) if unitario is not None else None
        if sub is not None:
            total += sub
        filas.append({**l, "cantidad": cantidad, "unitario": unitario, "subtotal": sub})
    return filas, round(total, 2)


def _nueva_pagina(doc, cfg):
    pg = doc.new_page(width=ANCHO, height=ALTO)
    _marca_de_agua(pg, cfg)
    return pg, MARGEN + 10


def _encabezado(pg, datos: dict) -> float:
    _logo(pg)
    pg.insert_text((MARGEN, 50), "Detalle de materiales utilizados", fontsize=18, fontname="hebo", color=NAVY)
    campos = [("Cliente:", datos.get("cliente")), ("Obra:", datos.get("obra")),
              ("Dirección:", datos.get("direccion")), ("Período:", datos.get("periodo")),
              ("Fecha:", datetime.now().strftime("%d/%m/%Y"))]
    y = 78
    for etiqueta, valor in campos:
        if etiqueta in ("Dirección:", "Período:", "Cliente:") and not valor:
            continue
        pg.insert_text((MARGEN, y), etiqueta, fontsize=10, fontname="hebo", color=FIELD_COLOR)
        pg.insert_text((MARGEN + 80, y), str(valor or "-")[:80], fontsize=10, color=FIELD_COLOR)
        y += 16
    return y + 20


def _cabecera_tabla(pg, y, xs):
    x0, x1 = xs[0], xs[-1]
    pg.draw_rect(pymupdf.Rect(x0, y, x1, y + FILA_ALTO), color=None, fill=NAVY, fill_opacity=FONDO_TABLA_OPACIDAD)
    for i, h in enumerate(["Ítem", "Unidad", "Cant.", "P. unitario", "Subtotal"]):
        if i < 2:
            pg.insert_text((xs[i] + 5, y + FILA_ALTO - 6), h, fontsize=9, fontname="hebo", color=(1, 1, 1))
        else:
            pg.insert_text((xs[i + 1] - 5 - _w(h, 9), y + FILA_ALTO - 6), h, fontsize=9, fontname="hebo", color=(1, 1, 1))
    return y + FILA_ALTO


def generar(datos: dict) -> bytes:
    """datos: {cliente, obra, direccion, periodo, notas, lineas:[{item, unidad, cantidad,
    precioBase, recargoPct}]}. Devuelve el PDF."""
    cfg = cfgmod.leer_config()
    filas, total = calcular(datos.get("lineas") or [])
    doc = pymupdf.open()
    pg = doc.new_page(width=ANCHO, height=ALTO)
    _marca_de_agua(pg, cfg)
    y = _encabezado(pg, datos)

    x0, x1 = MARGEN, ANCHO - MARGEN
    ancho = x1 - x0
    col_item, col_un, col_cant, col_pu = ancho * 0.40, ancho * 0.10, ancho * 0.12, ancho * 0.19
    xs = [x0, x0 + col_item, x0 + col_item + col_un, x0 + col_item + col_un + col_cant,
          x0 + col_item + col_un + col_cant + col_pu, x1]
    y = _cabecera_tabla(pg, y, xs)

    for i, f in enumerate(filas):
        if y + FILA_ALTO > ALTO - PIE_RESERVA:
            pg, y = _nueva_pagina(doc, cfg)
            y = _cabecera_tabla(pg, y, xs)
        fill = ZEBRA if i % 2 == 0 else (1, 1, 1)
        pg.draw_rect(pymupdf.Rect(x0, y, x1, y + FILA_ALTO), color=None, fill=fill, fill_opacity=FONDO_TABLA_OPACIDAD)
        base = y + FILA_ALTO - 6
        pg.insert_text((xs[0] + 5, base), _recortar(str(f.get("item") or ""), col_item - 10, 9), fontsize=9, color=ITEM_COLOR)
        pg.insert_text((xs[1] + 5, base), _recortar(str(f.get("unidad") or "u"), col_un - 8, 9), fontsize=9, color=ITEM_COLOR)
        for valor, xd in ((_cant(f["cantidad"]), xs[3] - 5),
                          (_plata(f["unitario"]) if f["unitario"] is not None else "-", xs[4] - 5),
                          (_plata(f["subtotal"]) if f["subtotal"] is not None else "-", xs[5] - 5)):
            pg.insert_text((xd - _w(valor, 9), base), valor, fontsize=9, color=ITEM_COLOR)
        y += FILA_ALTO

    if y + 60 > ALTO - PIE_RESERVA:
        pg, y = _nueva_pagina(doc, cfg)
    y += 8
    pg.draw_line((xs[3], y), (x1, y), color=NAVY, width=0.8)
    texto = f"Total: {_plata(total)}"
    pg.insert_text((x1 - _HEBO.text_length(texto, fontsize=13), y + 18), texto, fontsize=13, fontname="hebo", color=NAVY)
    y += 30
    if any(f["unitario"] is None for f in filas):
        pg.insert_text((MARGEN, y + 8), "(-) Precio a confirmar, no incluido en el total.", fontsize=8.5, color=FOOTER_COLOR)
        y += 14
    notas = (datos.get("notas") or "").strip()
    if notas:
        for linea in notas.splitlines()[:6]:
            y += 12
            if y > ALTO - PIE_RESERVA:
                pg, y = _nueva_pagina(doc, cfg)
            pg.insert_text((MARGEN, y), linea[:110], fontsize=9, color=FIELD_COLOR)

    for p in doc:
        p.insert_text((MARGEN, ALTO - 40), f"Detalle emitido el {datetime.now().strftime('%d/%m/%Y')}.",
                      fontsize=8.5, fontname="helv", color=FOOTER_COLOR)
    salida = io.BytesIO()
    doc.save(salida, garbage=3, deflate=True)
    doc.close()
    return salida.getvalue()
