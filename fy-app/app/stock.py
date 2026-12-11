"""Stock propio: materiales que tenemos guardados para cubrir imprevistos en
una obra (algo que no se había previsto) sin ir a comprarlo en el momento.

NO está atado a la lista de materiales de ninguna obra: esa lista es una
estimación de "lo que hace falta" y nunca toca el stock. Acá sólo se mueve
stock a mano, con dos tipos de movimiento:

  - reposición: entra material (una compra, o un sobrante de obra);
  - consumo:    sale material (se usó en una obra).

El stock actual de cada ítem es la suma de reposiciones menos consumos --
siempre se calcula del registro de movimientos, nunca se guarda un "saldo".
Los ítems posibles son los de la lista de materiales (materiales.json).

Costos: se usa el ÚLTIMO PRECIO DE REPOSICIÓN. Un movimiento puede traer su
precio; si no lo trae, toma el último precio cargado de ese ítem; si no hay
ninguno, queda marcado como "falta precio" -- nunca es un error. Un sobrante
de obra no es una compra: puede traer un precio de referencia, pero nunca cambia
el último precio.

Ganancia de materiales (siempre por obra o por mes, sin total general):
  - lo consumido: (precio cobrado - precio de reposición) x cantidad. La
    reposición es la PRIMERA compra posterior al consumo (lo que costó volver a
    tener ese material, así la inflación no cuenta como ganancia); mientras no se
    haya vuelto a comprar se usa el último precio y queda "provisorio";
  - lo sobrante de la obra: cuenta entero, a su precio de referencia. Es global
(no va dentro de ninguna obra): vive en stock.json junto a precios.json y
materiales.json.
"""
from __future__ import annotations
import json, re, time
from datetime import date
from pathlib import Path
from . import config as cfgmod, materiales as mat_mod

ARCHIVO = "stock.json"
TIPOS = ("reposicion", "consumo")


def _ruta() -> Path:
    return cfgmod.DIR_CONFIG / ARCHIVO


def leer() -> dict:
    p = _ruta()
    if not p.exists():
        return {"movimientos": []}
    try:
        datos = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"movimientos": []}
    datos.setdefault("movimientos", [])
    datos.setdefault("alias", {})          # nombre de producto de una compra -> id del ítem (se aprende al importar)
    datos.setdefault("minimos", {})        # id del ítem -> stock mínimo (alerta de "bajo stock"); sin clave = sin alerta
    datos.setdefault("recargoPct", 0)      # último recargo usado en el PDF de materiales utilizados
    datos.setdefault("cobros", {})         # id de obra -> {id del ítem: precio unitario cobrado al cliente}
    return datos


def guardar(datos: dict) -> dict:
    cfgmod.DIR_CONFIG.mkdir(parents=True, exist_ok=True)
    tmp = _ruta().with_suffix(".tmp")
    tmp.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(_ruta())
    return datos


def _num(v):
    """float o None -- un campo vacío o ilegible no es error, es 'sin dato'."""
    if v is None or v == "":
        return None
    try:
        return float(str(v).replace(",", "."))
    except ValueError:
        return None


def _clave_orden(m: dict):
    return (m.get("fecha") or "", m.get("creadoEl") or 0, m.get("id") or "")


def ultimo_precio(movs: list[dict], item_id: str):
    """Último precio de reposición CARGADO (no heredado) de un ítem, o None."""
    con_precio = [m for m in movs if m.get("itemId") == item_id and m.get("tipo") == "reposicion"
                  and m.get("precioOrigen") == "cargado" and m.get("precioUnitario") is not None]
    return max(con_precio, key=_clave_orden)["precioUnitario"] if con_precio else None


def _fecha(v) -> str:
    return v if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v) else date.today().isoformat()


def agregar(datos: dict, mov: dict, usuario: str = "") -> dict:
    """Registra un movimiento. Los errores son sólo de datos imposibles (tipo
    desconocido, cantidad no positiva, ítem inexistente); la falta de precio
    nunca lo es."""
    tipo = mov.get("tipo")
    if tipo not in TIPOS:
        raise ValueError("El movimiento tiene que ser una reposición o un consumo.")
    cantidad = _num(mov.get("cantidad"))
    if cantidad is None or cantidad <= 0:
        raise ValueError("La cantidad tiene que ser mayor que cero (puede tener decimales).")
    item = next((i for i in mat_mod.leer().get("items") or [] if i.get("id") == mov.get("itemId")), None)
    if item is None:
        raise ValueError("Ese ítem no está en la lista de materiales.")
    precio = _num(mov.get("precioUnitario"))
    if precio is not None and precio < 0:
        raise ValueError("El precio no puede ser negativo.")
    sobrante = bool(mov.get("sobrante")) and tipo == "reposicion"
    # en un sobrante el precio es de referencia: no es una compra
    origen = None if precio is None else ("referencia" if sobrante else "cargado")
    if precio is None:
        ultimo = ultimo_precio(datos["movimientos"], item["id"])
        if ultimo is not None:
            precio, origen = ultimo, "ultimo"
    m = {
        "id": f"mv_{int(time.time() * 1000):x}_{len(datos['movimientos'])}",
        "fecha": _fecha(mov.get("fecha")), "tipo": tipo,
        "itemId": item["id"], "item": item["item"], "unidad": item.get("unidad") or "u",
        "cantidad": cantidad, "precioUnitario": precio, "precioOrigen": origen,
        "sobrante": sobrante,
        "obraId": mov.get("obraId") or None, "obraNombre": (mov.get("obraNombre") or "").strip() or None,
        "nota": (mov.get("nota") or "").strip(),
        "creadoEl": int(time.time() * 1000), "creadoPor": usuario,
    }
    datos["movimientos"].append(m)
    return m


def actualizar(datos: dict, mov_id: str, campos: dict) -> dict:
    """Corrige un movimiento ya cargado (típico: completar el precio que
    faltaba). Sólo se tocan los campos que vienen."""
    m = next((x for x in datos["movimientos"] if x.get("id") == mov_id), None)
    if m is None:
        raise ValueError("Ese movimiento no existe.")
    if "cantidad" in campos:
        c = _num(campos["cantidad"])
        if c is None or c <= 0:
            raise ValueError("La cantidad tiene que ser mayor que cero.")
        m["cantidad"] = c
    if "precioUnitario" in campos:
        p = _num(campos["precioUnitario"])
        if p is not None and p < 0:
            raise ValueError("El precio no puede ser negativo.")
        m["precioUnitario"] = p
        m["precioOrigen"] = None if p is None else ("referencia" if m.get("sobrante") else "cargado")
    if "fecha" in campos:
        m["fecha"] = _fecha(campos["fecha"])
    for k in ("nota", "obraNombre"):
        if k in campos:
            m[k] = (campos[k] or "").strip() or ("" if k == "nota" else None)
    return m


def borrar(datos: dict, mov_id: str) -> bool:
    antes = len(datos["movimientos"])
    datos["movimientos"] = [m for m in datos["movimientos"] if m.get("id") != mov_id]
    return len(datos["movimientos"]) != antes


# ---------------------------------------------------------------- vistas
def listado(datos: dict) -> list[dict]:
    """Movimientos, el más nuevo primero, con el precio que se les atribuye
    HOY: el cargado, el último vigente al registrarlo, o -- si en su momento
    no había ninguno y desde entonces se cargó uno -- el último de ahora
    (marcado 'estimado'). Sin ninguno: 'falta'."""
    movs = datos["movimientos"]
    out = []
    for m in sorted(movs, key=_clave_orden, reverse=True):
        precio, estado = m.get("precioUnitario"), m.get("precioOrigen") or "falta"
        if precio is None:
            ult = ultimo_precio(movs, m["itemId"])
            if ult is not None:
                precio, estado = ult, "estimado"
        out.append({**m, "precioEfectivo": precio, "estadoPrecio": estado if precio is not None else "falta"})
    return out


def resumen(datos: dict) -> list[dict]:
    """Stock actual por ítem (sólo los que tuvieron algún movimiento)."""
    movs = datos["movimientos"]
    minimos = datos.get("minimos") or {}
    catalogo = {i["id"]: i for i in mat_mod.leer().get("items") or []}
    por_item: dict[str, dict] = {}
    for m in movs:
        f = por_item.setdefault(m["itemId"], {"itemId": m["itemId"], "item": m.get("item"),
                                              "unidad": m.get("unidad") or "u", "cantidad": 0.0,
                                              "ultimaFecha": ""})
        f["cantidad"] += m["cantidad"] if m["tipo"] == "reposicion" else -m["cantidad"]
        f["ultimaFecha"] = max(f["ultimaFecha"], m.get("fecha") or "")
    for iid in minimos:                           # un ítem con alerta configurada aparece aunque no tenga movimientos
        cat = catalogo.get(iid)
        if cat and iid not in por_item:
            por_item[iid] = {"itemId": iid, "item": cat["item"], "unidad": cat.get("unidad") or "u",
                             "cantidad": 0.0, "ultimaFecha": ""}
    out = []
    for iid, f in por_item.items():
        cat = catalogo.get(iid)
        if cat:                                   # el nombre actual de la lista manda
            f["item"], f["unidad"] = cat["item"], cat.get("unidad") or f["unidad"]
            f["categoria"] = cat.get("categoria")
        f["cantidad"] = round(f["cantidad"], 4)
        f["minimo"] = minimos.get(iid)
        f["bajo"] = f["minimo"] is not None and f["cantidad"] <= f["minimo"]
        f["ultimoPrecio"] = ultimo_precio(movs, iid)
        f["valor"] = round(f["cantidad"] * f["ultimoPrecio"], 2) if f["ultimoPrecio"] is not None else None
        f["faltaPrecio"] = f["ultimoPrecio"] is None and f["cantidad"] > 0
        f["negativo"] = f["cantidad"] < 0
        out.append(f)
    out.sort(key=lambda f: (f.get("item") or "").lower())
    return out


def payload(datos: dict | None = None) -> dict:
    """Todo lo que necesita la pantalla."""
    datos = datos if datos is not None else leer()
    movs = datos["movimientos"]
    items = []
    # mismo orden que en Materiales típicos (categoría y, dentro, el que armó el usuario)
    for i in sorted(mat_mod.leer().get("items") or [], key=lambda i: (i.get("categoria") or "", i.get("orden") or 0)):
        items.append({"id": i["id"], "item": i["item"], "unidad": i.get("unidad") or "u",
                      "categoria": i.get("categoria"), "subcategoria": i.get("subcategoria") or "",
                      "ultimoPrecio": ultimo_precio(movs, i["id"])})
    return {"items": items, "resumen": resumen(datos), "movimientos": listado(datos),
            "alias": datos.get("alias") or {}, "categorias": mat_mod.CATEGORIAS,
            "recargoPct": datos.get("recargoPct") or 0}


def fijar_minimo(datos: dict, item_id: str, minimo) -> None:
    """Stock mínimo de un ítem: por debajo (o igual) se marca "bajo stock".
    Vacío = sin alerta para ese ítem."""
    if not any(i.get("id") == item_id for i in mat_mod.leer().get("items") or []):
        raise ValueError("Ese ítem no está en la lista de materiales.")
    v = _num(minimo)
    if v is not None and v < 0:
        raise ValueError("El mínimo no puede ser negativo.")
    if v is None:
        datos.setdefault("minimos", {}).pop(item_id, None)
    else:
        datos.setdefault("minimos", {})[item_id] = v


def kpis(datos: dict | None = None) -> dict:
    """Lo que muestra el home: valor del stock, ítems en bajo stock y el valor por
    categoría. El valor suma sólo los ítems con stock positivo y precio conocido;
    los que no tienen precio se cuentan aparte (nunca se esconden)."""
    datos = datos if datos is not None else leer()
    filas = resumen(datos)
    con_stock = [f for f in filas if f["cantidad"] > 0]
    por_cat: dict[str, float] = {}
    for f in con_stock:
        if f["valor"]:
            por_cat[f.get("categoria") or "Otros"] = por_cat.get(f.get("categoria") or "Otros", 0.0) + f["valor"]
    bajos = sorted((f for f in filas if f["bajo"]), key=lambda f: (f["cantidad"] - (f["minimo"] or 0), f["item"] or ""))
    return {
        "valorTotal": round(sum(f["valor"] or 0 for f in con_stock), 2),
        "itemsConStock": len(con_stock),
        "faltaPrecio": sum(1 for f in con_stock if f["faltaPrecio"]),
        "bajoStock": len(bajos),
        "bajos": [{"item": f["item"], "unidad": f["unidad"], "cantidad": f["cantidad"], "minimo": f["minimo"]}
                  for f in bajos[:5]],
        "porCategoria": sorted(({"categoria": c, "valor": round(v, 2)} for c, v in por_cat.items()),
                               key=lambda x: -x["valor"]),
    }


def utilizados(datos: dict, obra_id: str = "", desde: str = "", hasta: str = "") -> list[dict]:
    """Consumos agrupados por ítem, para el detalle de materiales utilizados que
    se le entrega al cliente. Filtra por obra (si se pide) y por rango de fechas.
    El precio base es el promedio ponderado del precio con que se valuó cada
    consumo (el último de reposición); si algún consumo no tiene precio queda
    marcado en `faltaPrecio` y el precio base de esa línea sólo cuenta los que sí."""
    movs = {m["id"]: m for m in listado(datos)}
    catalogo = {i["id"]: i for i in mat_mod.leer().get("items") or []}
    por_item: dict[str, dict] = {}
    for m in movs.values():
        if m["tipo"] != "consumo":
            continue
        if obra_id and m.get("obraId") != obra_id:
            continue
        f = m.get("fecha") or ""
        if (desde and f < desde) or (hasta and f > hasta):
            continue
        l = por_item.setdefault(m["itemId"], {"itemId": m["itemId"], "item": m.get("item"), "unidad": m.get("unidad") or "u",
                                              "categoria": None, "cantidad": 0.0, "_valor": 0.0, "_cant_precio": 0.0,
                                              "faltaPrecio": False})
        l["cantidad"] += m["cantidad"]
        if m.get("precioEfectivo") is not None:
            l["_valor"] += m["cantidad"] * m["precioEfectivo"]
            l["_cant_precio"] += m["cantidad"]
        else:
            l["faltaPrecio"] = True
    out = []
    for iid, l in por_item.items():
        cat = catalogo.get(iid)
        if cat:
            l["item"], l["unidad"], l["categoria"] = cat["item"], cat.get("unidad") or l["unidad"], cat.get("categoria")
        l["cantidad"] = round(l["cantidad"], 4)
        l["precioBase"] = round(l["_valor"] / l["_cant_precio"], 2) if l["_cant_precio"] else None
        del l["_valor"], l["_cant_precio"]
        out.append(l)
    out.sort(key=lambda l: ((l.get("categoria") or "~"), (l.get("item") or "").lower()))
    return out


# ---------------------------------------------------------- ganancia de materiales
def _reposicion(movs: list[dict], consumo: dict):
    """(precio, es_definitivo) de lo que cuesta reponer lo que sacó un consumo."""
    despues = [m for m in movs if m.get("itemId") == consumo["itemId"] and m.get("tipo") == "reposicion"
               and m.get("precioOrigen") == "cargado" and m.get("precioUnitario") is not None
               and _clave_orden(m) > _clave_orden(consumo)]
    if despues:
        return min(despues, key=_clave_orden)["precioUnitario"], True
    ult = ultimo_precio(movs, consumo["itemId"])
    return (ult if ult is not None else consumo.get("precioUnitario")), False


def _partidas(datos: dict) -> list[dict]:
    """Una partida por cada movimiento de una obra que suma (o resta) ganancia:
    los consumos y los sobrantes. `ganancia` es None si le falta un precio."""
    movs = datos["movimientos"]
    cobros = datos.get("cobros") or {}
    out = []
    for m in listado(datos):
        oid = m.get("obraId")
        if not oid or not (m["tipo"] == "consumo" or m.get("sobrante")):
            continue
        p = {"obraId": oid, "obraNombre": m.get("obraNombre"), "itemId": m["itemId"], "item": m.get("item"),
             "unidad": m.get("unidad") or "u", "cantidad": m["cantidad"], "fecha": m.get("fecha") or "",
             "sobrante": bool(m.get("sobrante")), "provisorio": False}
        if p["sobrante"]:
            p["precio"] = m.get("precioEfectivo")
            p["ganancia"] = None if p["precio"] is None else p["precio"] * m["cantidad"]
        else:
            costo, fijo = _reposicion(movs, m)
            venta = (cobros.get(oid) or {}).get(m["itemId"])
            p["costo"], p["venta"] = costo, venta
            completo = costo is not None and venta is not None
            p["ganancia"] = (venta - costo) * m["cantidad"] if completo else None
            p["provisorio"] = completo and not fijo
        out.append(p)
    return out


def materiales_obra(datos: dict, obra_id: str) -> dict:
    """Lo que una obra usó del stock (con costo de reposición, precio cobrado y
    ganancia) y lo que le sobró."""
    partidas = [p for p in _partidas(datos) if p["obraId"] == obra_id]
    lineas = utilizados(datos, obra_id)
    for l in lineas:
        suyas = [p for p in partidas if p["itemId"] == l["itemId"] and not p["sobrante"]]
        con_costo = [p for p in suyas if p["costo"] is not None]
        cant = sum(p["cantidad"] for p in con_costo)
        l["costo"] = round(sum(p["costo"] * p["cantidad"] for p in con_costo) / cant, 2) if cant else None
        l["venta"] = ((datos.get("cobros") or {}).get(obra_id) or {}).get(l["itemId"])
        completas = [p["ganancia"] for p in suyas if p["ganancia"] is not None]
        l["ganancia"] = round(sum(completas), 2) if completas else None
        l["provisorio"] = any(p["provisorio"] for p in suyas)
    sobrantes = [{"item": p["item"], "unidad": p["unidad"], "cantidad": p["cantidad"], "fecha": p["fecha"],
                  "precio": p["precio"], "ganancia": None if p["ganancia"] is None else round(p["ganancia"], 2)}
                 for p in sorted((p for p in partidas if p["sobrante"]), key=lambda p: (p["fecha"], p["item"] or ""))]
    return {"lineas": lineas, "sobrantes": sobrantes, "recargoPct": datos.get("recargoPct") or 0,
            "ganancia": round(sum(p["ganancia"] or 0 for p in partidas), 2),
            "sinPrecio": sum(1 for l in lineas if l["venta"] is None or l["costo"] is None)
                         + sum(1 for s in sobrantes if s["precio"] is None),
            "provisorio": any(p["provisorio"] for p in partidas)}


def ganancias(datos: dict, nombres: dict | None = None) -> dict:
    """Ganancia de materiales por obra y por mes. A propósito no hay total general."""
    nombres = nombres or {}
    obras: dict[str, dict] = {}
    meses: dict[str, float] = {}
    for p in _partidas(datos):
        o = obras.setdefault(p["obraId"], {"obraId": p["obraId"], "nombre": nombres.get(p["obraId"]) or p["obraNombre"]
                                           or "(obra borrada)", "usados": 0.0, "sobrantes": 0.0,
                                           "sinPrecio": 0, "provisorio": False, "ultimaFecha": ""})
        o["ultimaFecha"] = max(o["ultimaFecha"], p["fecha"])
        o["provisorio"] = o["provisorio"] or p["provisorio"]
        if p["ganancia"] is None:
            o["sinPrecio"] += 1
            continue
        o["sobrantes" if p["sobrante"] else "usados"] += p["ganancia"]
        meses[p["fecha"][:7]] = meses.get(p["fecha"][:7], 0.0) + p["ganancia"]
    for o in obras.values():
        o["total"] = round(o["usados"] + o["sobrantes"], 2)
        o["usados"], o["sobrantes"] = round(o["usados"], 2), round(o["sobrantes"], 2)
    return {"obras": sorted(obras.values(), key=lambda o: o["ultimaFecha"], reverse=True),
            "meses": [{"mes": k, "total": round(v, 2)} for k, v in sorted(meses.items(), reverse=True)]}


def fijar_cobros(datos: dict, obra_id: str, precios: dict) -> None:
    """Precio unitario cobrado al cliente por cada ítem en una obra. Vacío = se borra."""
    if not obra_id:
        raise ValueError("Falta la obra.")
    nuevos = dict((datos.get("cobros") or {}).get(obra_id) or {})
    for item_id, valor in (precios or {}).items():
        v = _num(valor)
        if v is not None and v < 0:
            raise ValueError("El precio no puede ser negativo.")
        if v is None:
            nuevos.pop(item_id, None)
        else:
            nuevos[item_id] = round(v, 2)
    datos.setdefault("cobros", {})[obra_id] = nuevos


# -------------------------------------------------- otros dispositivos (celular)
def ingerir(datos: dict, mov: dict) -> bool:
    """Suma un movimiento cargado en otro dispositivo (el celular, ver
    docs/index.html), tal cual vino: ya trae su propio id y el precio que
    tenía a la vista cuando lo cargó. Si el id ya existe no se duplica.
    Devuelve True si se agregó. Un movimiento ilegible se descarta (no frena
    al resto)."""
    if not isinstance(mov, dict) or not mov.get("id") or mov.get("tipo") not in TIPOS:
        return False
    if any(m.get("id") == mov["id"] for m in datos["movimientos"]):
        return False
    cantidad = _num(mov.get("cantidad"))
    if cantidad is None or cantidad <= 0 or not mov.get("itemId"):
        return False
    item = next((i for i in mat_mod.leer().get("items") or [] if i.get("id") == mov["itemId"]), None)
    precio = _num(mov.get("precioUnitario"))
    datos["movimientos"].append({
        "id": mov["id"], "fecha": _fecha(mov.get("fecha")), "tipo": mov["tipo"], "itemId": mov["itemId"],
        "item": (item or {}).get("item") or mov.get("item") or "(ítem borrado)",
        "unidad": (item or {}).get("unidad") or mov.get("unidad") or "u",
        "cantidad": cantidad, "precioUnitario": precio,
        "precioOrigen": mov.get("precioOrigen") if precio is not None else None,
        "sobrante": bool(mov.get("sobrante")) and mov["tipo"] == "reposicion",
        "obraId": mov.get("obraId") or None, "obraNombre": (mov.get("obraNombre") or "").strip() or None,
        "nota": (mov.get("nota") or "").strip(),
        "creadoEl": int(mov.get("creadoEl") or time.time() * 1000), "creadoPor": mov.get("creadoPor") or "celular",
        "origen": "celular",
    })
    return True


def estado_publico(datos: dict | None = None) -> dict:
    """Lo que la PC publica en el repositorio para que el celular lo lea:
    el catálogo de ítems posibles y todos los movimientos (el celular calcula
    stock y último precio con ellos). Sólo la PC escribe este archivo."""
    datos = datos if datos is not None else leer()
    catalogo = [{"id": i["id"], "item": i["item"], "unidad": i.get("unidad") or "u", "categoria": i.get("categoria")}
                for i in sorted(mat_mod.leer().get("items") or [], key=lambda i: (i.get("categoria") or "", i.get("item") or ""))]
    return {"generadoEl": int(time.time() * 1000), "catalogo": catalogo, "movimientos": datos["movimientos"]}


# ------------------------------------------------------------ importar una compra
def norm_nombre(t: str) -> str:
    """Nombre de producto normalizado (sin acentos, mayúsculas ni puntuación) para
    reconocer el mismo producto escrito de otra forma en la próxima compra."""
    import unicodedata
    t = unicodedata.normalize("NFD", (t or "").lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def crear_item_catalogo(nombre: str, unidad: str = "u", categoria: str | None = None) -> str:
    """Agrega un ítem a Materiales típicos (o devuelve el que ya existe con ese
    nombre, sin duplicarlo) y devuelve su id."""
    nombre = (nombre or "").strip()
    if not nombre:
        raise ValueError("El ítem nuevo necesita un nombre.")
    cat = mat_mod.leer()
    existente = next((i for i in cat["items"] if (i.get("item") or "").strip().lower() == nombre.lower()), None)
    if existente:
        return existente["id"]
    from .contrato import ahora
    nuevo = {"id": f"mt_{ahora()}_{len(cat['items'])}",
             "categoria": categoria if categoria in mat_mod.CATEGORIAS else "Otros",
             "item": nombre, "unidad": (unidad or "u").strip() or "u", "link": "", "precioEstimado": None,
             "orden": max((i.get("orden", -1) for i in cat["items"]), default=-1) + 1}
    cat["items"].append(nuevo)
    mat_mod.guardar(cat)
    return nuevo["id"]


def importar_compra(datos: dict, compra: dict, usuario: str = "") -> dict:
    """Carga de una vez todos los productos de una compra como reposiciones, cada
    uno con su precio unitario. `compra` ya viene resuelta por la pantalla:
    {compraId, fecha, proveedor, nota, lineas:[{nombre, itemId | crear:{item,unidad,categoria},
    cantidad, precioUnitario}]}. Todo o nada: si una línea no es válida no se carga
    ninguna. Una misma compra (mismo compraId) no se puede importar dos veces. Se
    recuerda a qué ítem corresponde cada nombre de producto (alias) para que la
    próxima compra lo reconozca sola."""
    compra_id = (compra.get("compraId") or "").strip()
    if compra_id:
        previa = next((m for m in datos["movimientos"] if m.get("compraId") == compra_id), None)
        if previa:
            raise ValueError(f"Esta compra ya se importó (el {previa.get('fecha')}). Si querés cargarla de nuevo, "
                             "borrá antes sus movimientos del historial.")
    lineas = compra.get("lineas") or []
    if not lineas:
        raise ValueError("La compra no tiene ninguna línea para importar.")
    catalogo = {i["id"] for i in mat_mod.leer().get("items") or []}
    for n, l in enumerate(lineas, 1):
        c = _num(l.get("cantidad"))
        if c is None or c <= 0:
            raise ValueError(f"Línea {n}: la cantidad tiene que ser mayor que cero.")
        p = _num(l.get("precioUnitario"))
        if p is not None and p < 0:
            raise ValueError(f"Línea {n}: el precio no puede ser negativo.")
        if not l.get("itemId") and not (l.get("crear") or {}).get("item"):
            raise ValueError(f"Línea {n}: elegí a qué ítem de Materiales típicos corresponde (o creá uno nuevo).")
        if l.get("itemId") and l["itemId"] not in catalogo:
            raise ValueError(f"Línea {n}: ese ítem ya no está en Materiales típicos.")
    proveedor = (compra.get("proveedor") or "").strip()
    nota_base = " · ".join(x for x in (f"Compra a {proveedor}" if proveedor else "Compra", (compra.get("nota") or "").strip()) if x)
    cargados, nuevos = [], []
    for l in lineas:
        item_id = l.get("itemId")
        if not item_id:
            cr = l["crear"]
            item_id = crear_item_catalogo(cr.get("item"), cr.get("unidad"), cr.get("categoria"))
            nuevos.append(cr.get("item"))
        m = agregar(datos, {"tipo": "reposicion", "itemId": item_id, "cantidad": l.get("cantidad"),
                            "precioUnitario": l.get("precioUnitario"), "fecha": compra.get("fecha"), "nota": nota_base}, usuario)
        if compra_id:
            m["compraId"] = compra_id
        if proveedor:
            m["proveedor"] = proveedor
        cargados.append(m["id"])
        nombre = norm_nombre(l.get("nombre"))
        if nombre:
            datos.setdefault("alias", {})[nombre] = item_id
    return {"movimientos": len(cargados), "itemsNuevos": nuevos}
