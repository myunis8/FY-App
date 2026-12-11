"""Servidor local. Sirve la interfaz y expone la API sobre el almacen."""
from __future__ import annotations
import json, mimetypes, platform, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from . import (almacen, automatizaciones as aut_mod, config as cfgmod, jornadas as jor_mod, contrato as C, canalizacion as canal_mod, extraccion, github as gh,
               materiales as mat_mod, pdf_automatizacion, pdf_informe, pdf_materiales, pdf_presupuesto, pdf_routeo, pdf_tablero, pdf_utilizados,
               precios as precios_mod, presupuesto as pres_mod, red as red_mod, stock as stock_mod, sync, tablero as tablero_mod,
               vinculos)

if getattr(sys, "frozen", False):
    DIR_WEB = Path(sys._MEIPASS) / "web"        # bundle de PyInstaller
else:
    DIR_WEB = Path(__file__).resolve().parent.parent / "web"

# latido: cada pestaña de la app manda un "sigo abierta" cada pocos segundos
# (ver web/latido.js). main.py vigila esto para cerrar el servidor solo
# cuando hace rato que no llega ninguno -- así no hace falta la consola
# para salir, alcanza con cerrar el navegador.
_ultimo_latido = time.time()


def registrar_latido() -> None:
    global _ultimo_latido
    _ultimo_latido = time.time()


def segundos_sin_latido() -> float:
    return time.time() - _ultimo_latido


class Handler(BaseHTTPRequestHandler):
    server_version = "FY Manager"

    # ------------------------------------------------------------ utilidades
    def _json(self, datos, codigo=200):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def _error(self, mensaje, codigo=400, extra=None):
        self._json({"error": mensaje, **(extra or {})}, codigo)

    def _cuerpo(self):
        n = int(self.headers.get("Content-Length") or 0)
        if not n:
            return {}
        try:
            return json.loads(self.rfile.read(n).decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return {}

    def log_message(self, *a):
        pass                                    # sin ruido en la consola

    _MODULOS_POR_PAGINA = {
        "circuitos.html": "Circuitos", "revisor.html": "Revisor", "tablero.html": "Tablero",
        "canaliza.html": "Routeo", "presupuesto.html": "Presupuesto", "materiales.html": "Materiales",
        "automatizaciones.html": "Automatizaciones",
    }

    def _modulo_origen(self) -> str:
        """De qué página vino el pedido (para historial), a partir del
        Referer -- así una ruta que comparten dos módulos (como el PUT de
        guardado completo de la obra) igual queda etiquetada bien."""
        ref = self.headers.get("Referer") or ""
        nombre = ref.rsplit("/", 1)[-1].split("?", 1)[0]
        return self._MODULOS_POR_PAGINA.get(nombre, "Obra")

    # --------------------------------------------------------------- rutas
    def do_GET(self):
        ruta = urlparse(self.path).path
        if ruta.startswith("/api/"):
            return self._api_get(ruta)
        return self._estatico(ruta)

    def do_POST(self):
        ruta = urlparse(self.path).path
        if not ruta.startswith("/api/"):
            return self._error("Ruta desconocida", 404)
        try:
            partes = [p for p in ruta.split("/") if p]
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "plano":
                return self._subir_plano(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "extraer":
                return self._extraer(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "revalidar":
                return self._revalidar(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "seguimiento":
                return self._actualizar_seguimiento(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "datos":
                return self._actualizar_datos_proyecto(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "modulos":
                return self._marcar_modulo(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "checkpoint":
                return self._guardar_checkpoint(partes[2])
            if len(partes) == 4 and partes[:3] == ["api", "config", "imagen"]:
                return self._subir_imagen(partes[3])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "tableros":
                return self._nuevo_tablero(partes[2])
            if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "canalizacion":
                return self._guardar_canalizacion(partes[2])
            if len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "mover":
                return self._mover_dispositivo(partes[2], partes[4])
            if len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "dispositivos":
                return self._agregar_dispositivo(partes[2], partes[4])
            if len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "conexiones":
                return self._crear_conexion(partes[2], partes[4])
            if len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "peine":
                return self._crear_peine(partes[2], partes[4])
            if len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "conectorPeine":
                return self._agregar_conector_peine(partes[2], partes[4])
            if len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "canos":
                return self._agregar_entrada_cano(partes[2], partes[4])
            if len(partes) == 7 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "canos":
                return self._editar_entrada_cano(partes[2], partes[4], partes[6])
            if len(partes) == 8 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "canos" and partes[7] == "reordenar":
                return self._reordenar_entrada_cano(partes[2], partes[4], partes[6])
            if len(partes) == 5 and partes[:2] == ["api", "obras"] and partes[3] == "tableros":
                return self._sincronizar_tablero(partes[2], partes[4])
            return self._api_post(ruta)
        except gh.ErrorSync as e:
            return self._error(e.mensaje, 409 if e.conflicto else 502,
                               {"conflicto": e.conflicto})
        except Exception as e:
            # red de contención: sin esto, un error inesperado acá dejaba el
            # hilo del pedido sin responder nada y el navegador lo veía como
            # "NetworkError" -- sin pista de qué pasó en realidad.
            return self._error(f"Error inesperado: {e}", 500)

    def do_PUT(self):
        ruta = urlparse(self.path).path
        partes = [p for p in ruta.split("/") if p]
        if len(partes) == 3 and partes[:2] == ["api", "obras"]:
            obra = self._cuerpo()
            if not obra:
                return self._error("No llegó ninguna obra para guardar.")
            obra.setdefault("obra", {})["id"] = partes[2]
            guardada = almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                                            modulo=self._modulo_origen(), resumen="Guardó cambios")
            return self._json({"ok": True, "resumen": C.resumen(guardada)})
        return self._error("Ruta desconocida", 404)

    def do_DELETE(self):
        partes = [p for p in urlparse(self.path).path.split("/") if p]
        if len(partes) == 4 and partes[:3] == ["api", "stock", "movimientos"]:
            datos = stock_mod.leer()
            ok = stock_mod.borrar(datos, partes[3])
            stock_mod.guardar(datos)
            return self._json({"ok": ok, **stock_mod.payload(datos)})
        if len(partes) == 3 and partes[:2] == ["api", "obras"]:
            return self._json({"ok": almacen.borrar_obra(partes[2])})
        if len(partes) == 7 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "dispositivos":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            t = next((x for x in obra.get("tableros") or [] if x["id"] == partes[4]), None)
            if t is None:
                return self._error("Ese tablero no existe.", 404)
            ok = tablero_mod.eliminar_dispositivo(t, partes[6])
            almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
            return self._json({"ok": ok})
        if len(partes) == 7 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "conexiones":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            t = next((x for x in obra.get("tableros") or [] if x["id"] == partes[4]), None)
            if t is None:
                return self._error("Ese tablero no existe.", 404)
            t.setdefault("conexiones", [])
            ok = tablero_mod.eliminar_conexion(t, partes[6])
            almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
            return self._json({"ok": ok})
        if len(partes) == 7 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "peines":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            t = next((x for x in obra.get("tableros") or [] if x["id"] == partes[4]), None)
            if t is None:
                return self._error("Ese tablero no existe.", 404)
            t.setdefault("peines", [])
            ok = tablero_mod.eliminar_peine(t, partes[6])
            almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
            return self._json({"ok": ok})
        if len(partes) == 7 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "conectoresPeine":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            t = next((x for x in obra.get("tableros") or [] if x["id"] == partes[4]), None)
            if t is None:
                return self._error("Ese tablero no existe.", 404)
            t.setdefault("conectoresPeine", [])
            ok = tablero_mod.eliminar_conector_peine(t, partes[6])
            almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
            return self._json({"ok": ok})
        if len(partes) == 7 and partes[:2] == ["api", "obras"] and partes[3] == "tableros" and partes[5] == "canos":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            t = next((x for x in obra.get("tableros") or [] if x["id"] == partes[4]), None)
            if t is None:
                return self._error("Ese tablero no existe.", 404)
            t.setdefault("canos", [])
            ok = tablero_mod.eliminar_entrada_cano(t, partes[6])
            almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
            return self._json({"ok": ok})
        if len(partes) == 5 and partes[:2] == ["api", "obras"] and partes[3] == "tableros":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            obra["tableros"] = [t for t in obra.get("tableros") or [] if t["id"] != partes[4]]
            # los circuitos que apuntaban a este tablero quedan sin tablero, no se borran
            for c in obra.get("circuitos") or []:
                if c.get("tableroId") == partes[4]:
                    c["tableroId"] = None
            almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
            return self._json({"ok": True})
        return self._error("Ruta desconocida", 404)

    # ----------------------------------------------------------------- API
    def _api_get(self, ruta):
        partes = [p for p in ruta.split("/") if p]
        if ruta == "/api/estado":
            cfg = cfgmod.leer_config()
            from . import __version__
            return self._json({
                "version": __version__,
                "contrato": C.CONTRATO,
                "config": cfgmod.config_publica(cfg),
                "carpetaDatos": str(cfgmod.DIR_OBRAS),
                "listoParaSync": bool(cfg.get("repo") and cfg.get("token")),
            })
        if ruta == "/api/obras":
            return self._json({"obras": almacen.listar_resumenes()})
        if ruta == "/api/historial":
            return self._json({"historial": almacen.listar_historial()})
        if ruta == "/api/finanzas":
            return self._json(almacen.listar_finanzas())
        if ruta == "/api/precios":
            return self._json(precios_mod.leer())
        if ruta == "/api/materiales":
            return self._json(mat_mod.leer())
        if ruta == "/api/stock":
            return self._json(stock_mod.payload())
        if ruta == "/api/stock/kpis":
            return self._json(stock_mod.kpis())
        if ruta == "/api/stock/utilizados":
            qs = parse_qs(urlparse(self.path).query)
            g = lambda k: (qs.get(k) or [""])[0]
            datos = stock_mod.leer()
            return self._json({"lineas": stock_mod.utilizados(datos, g("obra"), g("desde"), g("hasta")),
                               "recargoPct": datos.get("recargoPct") or 0})
        if ruta == "/api/stock/obra":
            oid = (parse_qs(urlparse(self.path).query).get("obra") or [""])[0]
            return self._json(stock_mod.materiales_obra(stock_mod.leer(), oid))
        if ruta == "/api/estadisticas":
            return self._json(self._estadisticas())
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "jornadas":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            return self._json(self._respuesta_jornadas(obra))
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "canalizacion":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            proyecto = canal_mod.leer_proyecto(obra)
            return self._json({
                "proyecto": proyecto,
                "circuitos": canal_mod.circuitos_para_canaliza(obra),
                "nodos": canal_mod.nodos_para_canaliza(obra),
                "pxPerM": canal_mod.pxpermetro_para_canaliza(obra),
                "planoUrl": (f"/api/obras/{partes[2]}/plano.png?zoom={canal_mod.ZOOM_PLANO}"
                            if (obra.get("plano") or {}).get("referencia") else None),
                "caidaTension": canal_mod.caida_tension_para_canaliza(),
            })
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "materiales":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            return self._json({
                "catalogo": mat_mod.leer(),
                "obra": obra.get("materiales") or {"extras": [], "cables": []},
                "cajas": mat_mod.computar_cajas(obra),
                "tableros": mat_mod.computar_tableros(obra),
                "generales": mat_mod.computar_generales(obra),
                "termicas": mat_mod.computar_termicas(obra),
                "jabalina": mat_mod.computar_jabalina(obra),
                "canalizacion": mat_mod.computar_canalizacion(obra),
            })
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "verificaciones":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            return self._json(mat_mod.computar_verificaciones(obra))
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "red":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            px_por_m = canal_mod.pxpermetro_para_canaliza(obra)
            return self._json({
                "obra": obra.get("red") or {"ofertas": [], "dispositivos": [], "tramos": []},
                "planoUrl": (f"/api/obras/{partes[2]}/plano.png?zoom={canal_mod.ZOOM_PLANO}"
                            if (obra.get("plano") or {}).get("referencia") else None),
                "pxPerM": px_por_m,
                "totalesOferta": red_mod.totales_oferta((obra.get("red") or {}).get("ofertas") or []),
                "verificaciones": red_mod.verificar(obra, px_por_m),
            })
        if ruta == "/api/tablero/presets":
            return self._json({"presets": tablero_mod.PRESETS})
        if len(partes) == 4 and partes[:3] == ["api", "config", "imagen"]:
            destino = cfgmod.ruta_imagen(partes[3])
            if destino is None:
                return self._error("No hay imagen cargada.", 404)
            datos = destino.read_bytes()
            tipo = mimetypes.guess_type(str(destino))[0] or "image/png"
            self.send_response(200)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(datos)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(datos)
            return
        if len(partes) == 3 and partes[:2] == ["api", "obras"]:
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            # obras que ya estaban bajadas antes de que la sincronización
            # supiera traer el PDF del plano nunca vuelven a pasar por
            # traer_obra() sólo por abrirse -- esto las pone al día sin
            # tocar el resto de obra.json (best-effort, no interrumpe la
            # vista de la obra si falla)
            sync.asegurar_plano(cfgmod.leer_config(), partes[2], obra)
            return self._json(obra)
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "modulos":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            return self._json({"modulos": C.estado_modulos(obra)})
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "lock":
            return self._json(sync.estado_lock(cfgmod.leer_config(), partes[2]))
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "plano.png":
            return self._render_plano(partes[2], urlparse(self.path).query)
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "automatizaciones":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            return self._json(self._respuesta_automatizaciones(obra))
        if (len(partes) == 5 and partes[:2] == ["api", "obras"] and partes[3] == "automatizaciones"
                and partes[4].endswith(".pdf")):
            return self._pdf_automatizacion(partes[2], partes[4][:-4])
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "presupuesto.pdf":
            return self._pdf_presupuesto(partes[2], urlparse(self.path).query)
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "informe.pdf":
            return self._pdf_informe(partes[2], urlparse(self.path).query)
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "materiales.pdf":
            return self._pdf_materiales(partes[2], urlparse(self.path).query)
        if (len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros"
                and partes[5] == "pdf"):
            return self._pdf_tablero(partes[2], partes[4])
        if (len(partes) == 6 and partes[:2] == ["api", "obras"] and partes[3] == "tableros"
                and partes[5] == "unifilar.pdf"):
            return self._pdf_tablero_unifilar(partes[2], partes[4])
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "tableros.pdf":
            return self._pdf_tableros_todos(partes[2])
        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "plano":
            obra = almacen.leer_obra(partes[2])
            nombre = ((obra or {}).get("plano") or {}).get("archivo")
            destino = almacen.ruta_plano(partes[2], nombre) if nombre else None
            if destino is None:
                return self._error("Esta obra todavía no tiene plano.", 404)
            datos = destino.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/pdf")
            self.send_header("Content-Length", str(len(datos)))
            self.end_headers()
            self.wfile.write(datos)
            return
        return self._error("Ruta desconocida", 404)

    def _api_post(self, ruta):
        if ruta == "/api/latido":
            registrar_latido()
            return self._json({"ok": True})

        cuerpo = self._cuerpo()
        cfg = cfgmod.leer_config()
        partes = [p for p in ruta.split("/") if p]

        if ruta == "/api/config":
            nueva = cfgmod.guardar_config(cuerpo)
            return self._json({"ok": True, "config": cfgmod.config_publica(nueva)})

        if ruta == "/api/precios":
            return self._json(precios_mod.guardar(cuerpo))
        if ruta == "/api/materiales":
            return self._json(mat_mod.guardar(cuerpo))
        if ruta == "/api/stock/minimo":
            datos = stock_mod.leer()
            try:
                stock_mod.fijar_minimo(datos, cuerpo.get("itemId"), cuerpo.get("minimo"))
            except ValueError as e:
                return self._error(str(e))
            stock_mod.guardar(datos)
            return self._json({"ok": True, **stock_mod.payload(datos)})
        if ruta == "/api/stock/cobros":
            datos = stock_mod.leer()
            try:
                stock_mod.fijar_cobros(datos, cuerpo.get("obraId"), cuerpo.get("precios"))
            except ValueError as e:
                return self._error(str(e))
            stock_mod.guardar(datos)
            return self._json({"ok": True, **stock_mod.materiales_obra(datos, cuerpo["obraId"])})
        if ruta == "/api/stock/pdf-utilizados":
            lineas = cuerpo.get("lineas") or []
            if not lineas:
                return self._error("No hay materiales para el PDF.")
            datos = stock_mod.leer()
            try:
                datos["recargoPct"] = float(cuerpo.get("recargoPct") or 0)
            except (TypeError, ValueError):
                datos["recargoPct"] = 0
            try:
                if cuerpo.get("obraId"):              # lo que va en el PDF es lo que se le cobra al cliente
                    filas, _ = pdf_utilizados.calcular(lineas)
                    stock_mod.fijar_cobros(datos, cuerpo["obraId"], {
                        f["itemId"]: f["unitario"] for f in filas if f.get("itemId") and f["unitario"] is not None})
                stock_mod.guardar(datos)
                pdf = pdf_utilizados.generar(cuerpo)
            except Exception as e:
                return self._error(f"No pude generar el PDF: {e}", 500)
            self.send_response(200)
            self.send_header("Content-Type", "application/pdf")
            self.send_header("Content-Length", str(len(pdf)))
            self.send_header("Content-Disposition", 'inline; filename="materiales_utilizados.pdf"')
            self.end_headers()
            self.wfile.write(pdf)
            return
        if ruta == "/api/stock/importar":
            datos = stock_mod.leer()
            try:
                r = stock_mod.importar_compra(datos, cuerpo, cfg.get("usuario", ""))
            except ValueError as e:
                return self._error(str(e))
            stock_mod.guardar(datos)
            return self._json({"ok": True, "importado": r, **stock_mod.payload(datos)})
        if ruta == "/api/stock/movimientos" or (len(partes) == 4 and partes[:3] == ["api", "stock", "movimientos"]):
            datos = stock_mod.leer()
            try:
                if ruta == "/api/stock/movimientos":
                    stock_mod.agregar(datos, cuerpo, cfg.get("usuario", ""))
                else:
                    stock_mod.actualizar(datos, partes[3], cuerpo)
            except ValueError as e:
                return self._error(str(e))
            stock_mod.guardar(datos)
            return self._json({"ok": True, **stock_mod.payload(datos)})

        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "presupuesto":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            pres = cuerpo.get("presupuesto")
            if pres is not None:
                obra["presupuesto"] = pres
            if cuerpo.get("recalcularCantidades"):
                sug, avisos_precios = pres_mod.sugerir_items(obra)
                previos = {i.get("clave"): i for i in (obra["presupuesto"].get("items") or [])}
                for it in sug:                       # conserva precios ya congelados
                    viejo = previos.get(it["clave"])
                    if viejo and viejo.get("congelado"):
                        it["precioUnitario"] = viejo["precioUnitario"]
                        it["congelado"] = True
                # los items que el usuario agregó a mano (tableros, PAT, lo
                # que sea que no se cuenta solo desde el plano) no tienen
                # origen "computo" -- se conservan tal cual, igual que ya se
                # hace con los extras cargados a mano
                items_manuales = [i for i in (obra["presupuesto"].get("items") or [])
                                  if i.get("origen") != "computo"]
                obra["presupuesto"]["items"] = items_manuales + sug
                obra["presupuesto"]["avisosPrecios"] = avisos_precios

                # elementos marcados "fuera del presupuesto original" (ver
                # circuitos.html): van a extras, no a items, y se recalculan
                # de la misma forma -- sin pisar los extras que el usuario
                # haya cargado a mano, que no tienen este origen
                sug_extra, avisos_extra = pres_mod.sugerir_items(obra, extra=True)
                extras_previos = {i.get("clave"): i for i in (obra["presupuesto"].get("extras") or [])}
                for it in sug_extra:
                    viejo = extras_previos.get(it["clave"])
                    if viejo and viejo.get("congelado"):
                        it["precioUnitario"] = viejo["precioUnitario"]
                        it["congelado"] = True
                extras_manuales = [i for i in (obra["presupuesto"].get("extras") or [])
                                   if i.get("origen") != "computo_extra"]
                obra["presupuesto"]["extras"] = extras_manuales + sug_extra
                obra["presupuesto"]["avisosPreciosExtra"] = avisos_extra
            cambios_precios = None
            if cuerpo.get("actualizarPrecios"):
                cambios_precios = pres_mod.actualizar_precios(obra)
                if obra["presupuesto"].get("congeladoEl"):
                    # estaba congelado: se vuelve a congelar, ahora con los precios de hoy
                    pres_mod.congelar(obra, cfg.get("usuario", ""))
                    for seccion in ("items", "extras", "diferencia"):
                        for it in obra["presupuesto"].get(seccion) or []:
                            it["congelado"] = True
            if cuerpo.get("congelar"):
                pres_mod.congelar(obra, cfg.get("usuario", ""))
                for it in obra["presupuesto"].get("items") or []:
                    it["congelado"] = True
            if cuerpo.get("guardar"):
                almacen.guardar_obra(obra, cfg.get("usuario", ""), modulo="Presupuesto",
                                     resumen="Congeló precios" if cuerpo.get("congelar") else
                                     "Actualizó precios a la lista de hoy" if cuerpo.get("actualizarPrecios")
                                     else "Guardó cambios")
            return self._json({
                "ok": True,
                "preciosActualizados": cambios_precios,
                "presupuesto": obra.get("presupuesto") or {},
                "cantidades": pres_mod.cantidades(obra),
                "cantidadesExtra": pres_mod.cantidades(obra, extra=True),
                "totales": pres_mod.totales(obra.get("presupuesto") or {}, obra.get("red")),
                "comparacion": precios_mod.comparar(
                    [i for sec in ("items", "extras", "diferencia")
                     for i in (obra.get("presupuesto") or {}).get(sec) or []]),
            })

        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "materiales":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            mat = cuerpo.get("materiales")
            if mat is not None:
                obra["materiales"] = mat
            if cuerpo.get("recalcularComputo"):
                obra["materiales"] = mat_mod.actualizar_computo_obra(obra, obra.get("materiales") or {})
            if cuerpo.get("guardar"):
                almacen.guardar_obra(obra, cfg.get("usuario", ""), modulo="Materiales",
                                     resumen="Actualizó el cómputo automático" if cuerpo.get("recalcularComputo")
                                     else "Guardó cambios")
            return self._json({
                "ok": True,
                "materiales": obra.get("materiales") or {"extras": [], "cables": []},
                "cajas": mat_mod.computar_cajas(obra),
                "tableros": mat_mod.computar_tableros(obra),
                "generales": mat_mod.computar_generales(obra),
                "termicas": mat_mod.computar_termicas(obra),
                "jabalina": mat_mod.computar_jabalina(obra),
                "canalizacion": mat_mod.computar_canalizacion(obra),
            })

        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "red":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            red = cuerpo.get("red")
            if red is not None:
                obra["red"] = red
            if cuerpo.get("guardar"):
                almacen.guardar_obra(obra, cfg.get("usuario", ""), modulo="Red",
                                     resumen="Guardó cambios")
            px_por_m = canal_mod.pxpermetro_para_canaliza(obra)
            return self._json({
                "ok": True,
                "red": obra.get("red") or {"ofertas": [], "dispositivos": [], "tramos": []},
                "totalesOferta": red_mod.totales_oferta((obra.get("red") or {}).get("ofertas") or []),
                "verificaciones": red_mod.verificar(obra, px_por_m),
            })

        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "jornadas":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            usuario = cfg.get("usuario", "")
            if cuerpo.get("jornadas") is not None:
                obra["jornadas"] = [jor_mod.normalizar_jornada(j, usuario) for j in cuerpo["jornadas"]]
            if isinstance(cuerpo.get("rollosUsados"), dict):
                obra["rollosUsados"] = {k: int(v) for k, v in cuerpo["rollosUsados"].items()
                                        if isinstance(v, (int, float)) and int(v) > 0}
            if cuerpo.get("guardar"):
                almacen.guardar_obra(obra, usuario, modulo="Jornadas", resumen="Guardó cambios")
            return self._json({"ok": True, **self._respuesta_jornadas(obra)})

        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "automatizaciones":
            obra = almacen.leer_obra(partes[2])
            if obra is None:
                return self._error("Esa obra no está en este equipo.", 404)
            lista = cuerpo.get("automatizaciones")
            if lista is not None:
                obra["automatizaciones"] = [
                    {**{k: v for k, v in a.items() if k != "resultado"}, "tipo": a.get("tipo", "bomba_agua"),
                     "params": aut_mod.normalizar_params(a.get("tipo", "bomba_agua"), a.get("params"))}
                    for a in lista if a.get("tipo", "bomba_agua") in aut_mod.CATALOGO]
            if cuerpo.get("guardar"):
                almacen.guardar_obra(obra, cfg.get("usuario", ""), modulo="Automatizaciones",
                                     resumen="Guardó cambios")
            return self._json({"ok": True, **self._respuesta_automatizaciones(obra)})

        if len(partes) == 4 and partes[:2] == ["api", "obras"] and partes[3] == "routeo.pdf":
            return self._pdf_routeo(partes[2], cuerpo)

        if len(partes) == 5 and partes[:2] == ["api", "obras"] and partes[3] == "lock":
            usuario = cfg.get("usuario", "")
            if partes[4] == "tomar":
                return self._json(sync.tomar_lock(cfg, partes[2], usuario, platform.node(),
                                                  bool(cuerpo.get("forzar"))))
            if partes[4] == "latido":
                return self._json(sync.latido_lock(cfg, partes[2], usuario))
            if partes[4] == "liberar":
                return self._json(sync.liberar_lock(cfg, partes[2], usuario))

        if ruta == "/api/config/verificar":
            datos = gh.verificar({**cfg, **{k: v for k, v in cuerpo.items() if v}},
                                 probar_escritura=cuerpo.get("probarEscritura", True))
            return self._json(datos)

        if ruta == "/api/obras":
            obra = C.obra_vacia(cuerpo.get("nombre", ""), cuerpo.get("cliente", ""),
                                cfg.get("usuario", ""))
            obra["obra"]["sinPlano"] = bool(cuerpo.get("sinPlano"))
            almacen.guardar_obra(obra)
            return self._json({"ok": True, "obra": obra})

        if ruta == "/api/sync/bajar":
            res = sync.bajar_todo(cfg)
            try:                                        # el stock con el celular no debe frenar la bajada de obras
                res["stock"] = sync.sincronizar_stock(cfg)
            except Exception as e:
                res["stockError"] = str(e)
            try:                                        # jornadas cargadas desde el celular
                res["jornadas"] = sync.sincronizar_jornadas(cfg)
            except Exception as e:
                res["jornadasError"] = str(e)
            return self._json(res)

        if ruta == "/api/stock/sync":
            try:
                return self._json({"ok": True, **sync.sincronizar_stock(cfg), **stock_mod.payload()})
            except gh.ErrorSync as e:
                return self._error(e.mensaje)

        if len(partes) == 4 and partes[:3] == ["api", "sync", "traer"]:
            return self._json({"ok": True, "obra": sync.traer_obra(cfg, partes[3])})

        if len(partes) == 4 and partes[:3] == ["api", "sync", "subir"]:
            return self._json(sync.subir_obra(cfg, partes[3], bool(cuerpo.get("forzar"))))

        if len(partes) == 4 and partes[:3] == ["api", "sync", "borrar"]:
            return self._json(sync.borrar_obra_remota(cfg, partes[3]))

        return self._error("Ruta desconocida", 404)

    def _subir_plano(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        n = int(self.headers.get("Content-Length") or 0)
        if not n:
            return self._error("No llegó ningún archivo.")
        if n > 40 * 1024 * 1024:
            return self._error("El PDF supera los 40 MB.", 413)
        datos = self.rfile.read(n)
        if not datos.startswith(b"%PDF"):
            return self._error("El archivo no es un PDF.")
        nombre = unquote(self.headers.get("X-Nombre-Archivo") or "plano.pdf")
        obra["plano"] = almacen.guardar_plano(obra_id, nombre, datos)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "plano": obra["plano"]})

    def _extraer(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        cuerpo = self._cuerpo()
        try:
            info = extraccion.ejecutar(obra, cuerpo.get("escalaPtPorMetro"),
                                       cuerpo.get("correcciones"))
        except ValueError as e:
            return self._error(str(e))
        except ImportError:
            return self._error("Falta instalar PyMuPDF y OpenCV para leer planos.", 500)
        except Exception as e:
            return self._error(f"No pude leer el plano: {e}", 500)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                             modulo="Revisor", resumen="Extrajo elementos del plano")
        return self._json({"ok": True, "obra": obra, **info})

    def _subir_imagen(self, clave):
        if clave not in cfgmod.IMAGENES:
            return self._error("Imagen desconocida.", 404)
        n = int(self.headers.get("Content-Length") or 0)
        if not n:
            return self._error("No llegó ninguna imagen.")
        if n > 6 * 1024 * 1024:
            return self._error("La imagen supera los 6 MB.", 413)
        datos = self.rfile.read(n)
        firmas = {b"\x89PNG": ".png", b"\xff\xd8\xff": ".jpg", b"RIFF": ".webp",
                  b"<svg": ".svg", b"<?xm": ".svg"}
        ext = next((v for k, v in firmas.items() if datos.startswith(k)), None)
        if ext is None:
            return self._error("El archivo tiene que ser PNG, JPG, WEBP o SVG.")
        cfgmod.guardar_imagen(clave, datos, ext)
        return self._json({"ok": True, "clave": clave})

    def _revalidar(self, obra_id):
        """Recalcula vínculos y avisos con los elementos que manda el revisor.

        No guarda: el revisor puede pedirlo en cada cambio y decidir después si
        guarda o descarta.
        """
        obra = self._cuerpo() or almacen.leer_obra(obra_id)
        if not obra:
            return self._error("Esa obra no está en este equipo.", 404)
        obra["validacion"] = vinculos.recalcular(obra)
        return self._json({"ok": True, "validacion": obra["validacion"],
                           "elementos": obra.get("elementos") or [],
                           "resumen": vinculos.resumen(obra)})

    def _actualizar_datos_proyecto(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        cuerpo = self._cuerpo() or {}
        C.actualizar_datos_proyecto(obra, cliente=cuerpo.get("cliente"), direccion=cuerpo.get("direccion"))
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""), modulo="Obra",
                             resumen="Editó los datos del proyecto")
        return self._json({"ok": True, "obra": obra["obra"]})

    def _actualizar_seguimiento(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        cuerpo = self._cuerpo() or {}
        pago = cuerpo.get("pago") or {}
        antes = len((obra.get("seguimiento") or {}).get("historial") or [])
        seg = C.actualizar_seguimiento(obra, estado=cuerpo.get("estado"),
                                       pago_estado=pago.get("estado"),
                                       pago_porcentaje=pago.get("porcentaje"),
                                       pago_monto=pago.get("monto"),
                                       usuario=cfgmod.leer_config().get("usuario", ""))
        nuevos = (seg.get("historial") or [])[antes:]
        resumen = " · ".join(self._texto_cambio_seguimiento(h) for h in nuevos)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                             modulo="Seguimiento" if resumen else None, resumen=resumen)
        return self._json({"ok": True, "seguimiento": seg})

    @staticmethod
    def _texto_cambio_seguimiento(h: dict) -> str:
        if h.get("campo") == "estado":
            return f'Cambió el estado a "{C.ESTADOS.get(h["a"], h["a"])}"'
        if h.get("campo") == "pago":
            a = h.get("a") or {}
            et = C.ESTADOS_PAGO.get(a.get("estado"), a.get("estado"))
            pct = f' ({a["porcentaje"]}%)' if a.get("estado") == "parcial" else ""
            delta = h.get("montoDelta")
            cobro = f' -- cobró ${delta:,.0f}'.replace(",", ".") if delta else ""
            return f'Marcó el pago como "{et}"{pct}{cobro}'
        return "Actualizó el seguimiento"

    _MODULO_ETIQUETAS = {"circuitos": "Circuitos", "tablero": "Tablero", "routeo": "Routeo",
                         "presupuesto": "Presupuesto", "materiales": "Lista de materiales",
                         "verificaciones": "Verificaciones técnicas", "red": "Red"}

    def _marcar_modulo(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        cuerpo = self._cuerpo() or {}
        modulo = cuerpo.get("modulo")
        if modulo not in C.MODULOS:
            return self._error("Módulo desconocido.")
        finalizado = bool(cuerpo.get("finalizado"))
        etiqueta = self._MODULO_ETIQUETAS[modulo]
        resumen = f'Marcó "{etiqueta}" como {"terminado" if finalizado else "no terminado"}'
        modulos = C.marcar_modulo(obra, modulo, finalizado, cfgmod.leer_config().get("usuario", ""))
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                             modulo="Módulos", resumen=resumen)
        return self._json({"ok": True, "modulos": modulos})

    def _guardar_checkpoint(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        usuario = cfgmod.leer_config().get("usuario", "")
        total = C.total_presupuesto(obra)
        checkpoint = {"el": C.ahora(), "por": usuario, "total": round(total, 2)}
        obra.setdefault("checkpoints", []).append(checkpoint)
        almacen.guardar_obra(obra, usuario, modulo="Checkpoint",
                             resumen=f'Guardó un checkpoint del presupuesto: ${total:,.0f}'.replace(",", "."))
        return self._json({"ok": True, "checkpoint": checkpoint, "checkpoints": obra["checkpoints"]})

    def _guardar_canalizacion(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        cuerpo = self._cuerpo()
        # formato nuevo: {"proyecto": <lo que produce Canaliza>, "reasignaciones": [...]}
        # se mantiene compatible con el formato viejo (el proyecto directo, sin envolver)
        if isinstance(cuerpo, dict) and "proyecto" in cuerpo:
            proyecto, reasignaciones = cuerpo.get("proyecto"), cuerpo.get("reasignaciones") or []
        else:
            proyecto, reasignaciones = cuerpo, []
        canal_mod.guardar_proyecto(obra, proyecto)
        if canal_mod.aplicar_reasignaciones(obra, reasignaciones):
            obra["validacion"] = vinculos.recalcular(obra)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                             modulo="Routeo", resumen="Guardó cambios de canalización")
        return self._json({"ok": True})

    def _nuevo_tablero(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        cuerpo = self._cuerpo()
        fases = 3 if (cuerpo.get("fases") == 3) else 1
        t = tablero_mod.tablero_nuevo(cuerpo.get("nombre", ""), cuerpo.get("tipo", "principal"),
                                      cuerpo.get("preset", "12"), fases)
        if cuerpo.get("bocas") and cuerpo.get("pisos"):
            t["bocas"] = int(cuerpo["bocas"]); t["pisos"] = int(cuerpo["pisos"])
            t["bocasPorPiso"] = tablero_mod.bocas_por_piso(t["bocas"], t["pisos"])
        obra.setdefault("tableros", []).append(t)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                             modulo="Tablero", resumen=f'Creó el tablero "{t.get("nombre") or t["id"]}"')
        return self._json({"ok": True, "tablero": t, "obra": obra})

    def _sincronizar_tablero(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        cuerpo = self._cuerpo()
        if "tablero" in cuerpo:                       # el cliente mandó ediciones (nombre, etc)
            t.update({k: v for k, v in cuerpo["tablero"].items() if k != "dispositivos"})
        reclamar = len(obra.get("tableros") or []) == 1
        tablero_mod.sincronizar_circuitos(t, obra.get("circuitos") or [], t.get("fases", 1),
                                          reclamar_sueltos=reclamar)
        avisos = tablero_mod.validar(t, obra.get("circuitos") or [])
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""),
                             modulo="Tablero", resumen=f'Sincronizó circuitos en "{t.get("nombre") or t["id"]}"')
        return self._json({"ok": True, "tablero": t, "avisos": avisos})

    def _agregar_dispositivo(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        cuerpo = self._cuerpo()
        try:
            d = tablero_mod.agregar_dispositivo(t, cuerpo.get("tipo", "termica"), cuerpo)
        except ValueError as e:
            return self._error(str(e))
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "dispositivo": d, "tablero": t})

    def _crear_conexion(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        t.setdefault("conexiones", [])
        cuerpo = self._cuerpo()
        con, msg = tablero_mod.crear_conexion(t, obra.get("circuitos") or [],
                                              cuerpo.get("origen"), cuerpo.get("destino"),
                                              cuerpo.get("ruta"))
        if con is None:
            return self._error(msg)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "conexion": con, "tablero": t})

    def _crear_peine(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        t.setdefault("peines", [])
        cuerpo = self._cuerpo()
        peine, msg = tablero_mod.crear_peine(t, cuerpo.get("piso"), cuerpo.get("desde"), cuerpo.get("hasta"))
        if peine is None:
            return self._error(msg)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "peine": peine, "tablero": t})

    def _agregar_conector_peine(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        t.setdefault("conectoresPeine", [])
        cuerpo = self._cuerpo()
        con, msg = tablero_mod.agregar_conector_peine(t, cuerpo.get("peineId"), cuerpo.get("polaridad"),
                                                      cuerpo.get("posicion"), cuerpo.get("tipo"))
        if con is None:
            return self._error(msg)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "conector": con, "tablero": t})

    def _agregar_entrada_cano(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        t.setdefault("canos", [])
        cuerpo = self._cuerpo()
        circ = next((c for c in obra.get("circuitos") or [] if c["id"] == cuerpo.get("circuitoId")), None)
        cano, msg = tablero_mod.agregar_entrada_cano(t, cuerpo.get("lado"), cuerpo.get("tipo"),
                                                     cuerpo.get("circuitoId"),
                                                     circ.get("tipo") if circ else None)
        if cano is None:
            return self._error(msg)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "cano": cano, "tablero": t})

    def _editar_entrada_cano(self, obra_id, tablero_id, cano_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        cuerpo = self._cuerpo()
        circ = next((c for c in obra.get("circuitos") or [] if c["id"] == cuerpo.get("circuitoId")), None)
        cano, msg = tablero_mod.editar_entrada_cano(t, cano_id, cuerpo.get("tipo"),
                                                    cuerpo.get("circuitoId"),
                                                    circ.get("tipo") if circ else None)
        if cano is None:
            return self._error(msg)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "cano": cano, "tablero": t})

    def _reordenar_entrada_cano(self, obra_id, tablero_id, cano_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        cuerpo = self._cuerpo()
        ok, msg = tablero_mod.reordenar_entrada_cano(t, cano_id, int(cuerpo.get("orden", 0)))
        if not ok:
            return self._error(msg)
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "tablero": t})

    def _mover_dispositivo(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        cuerpo = self._cuerpo()
        ok, msg = tablero_mod.mover_dispositivo(t, cuerpo.get("dispositivoId"),
                                                cuerpo.get("piso"), cuerpo.get("posicion"))
        if not ok:
            return self._error(msg, 409)
        avisos = tablero_mod.validar(t, obra.get("circuitos") or [])
        almacen.guardar_obra(obra, cfgmod.leer_config().get("usuario", ""))
        return self._json({"ok": True, "tablero": t, "avisos": avisos})

    @staticmethod
    def _respuesta_jornadas(obra):
        jornadas = sorted(obra.get("jornadas") or [], key=lambda j: (j.get("fecha") or "", j.get("creadoEl") or 0),
                          reverse=True)
        return {"categorias": jor_mod.CATEGORIAS_GASTO, "rolloM": jor_mod.ROLLO_M,
                "jornadas": jornadas, "resumen": jor_mod.resumen_obra(obra),
                "rollos": jor_mod.rollos_vista(obra), "nombre": (obra.get("obra") or {}).get("nombre") or ""}

    @staticmethod
    def _estadisticas():
        """Una fila por obra de este equipo, para comparar entre obras."""
        filas = []
        resumenes = almacen.listar_resumenes()
        for r in resumenes:
            obra = almacen.leer_obra(r.get("id"))
            if obra is None:
                continue
            res = jor_mod.resumen_obra(obra)
            if not res["jornadas"] and not res["gastos"]:
                continue
            filas.append({"id": r.get("id"), "nombre": r.get("nombre"), "cliente": r.get("cliente"), **res})
        pagadas = [f for f in filas if f["pagada"] and f["pesosPorHora"] is not None]
        promedio = None
        horas = sum(f["horasHombre"] for f in pagadas)
        if horas > 0:
            promedio = round(sum(f["neto"] for f in pagadas) / horas, 2)      # ponderado por horas
        materiales = stock_mod.ganancias(stock_mod.leer(), {r.get("id"): r.get("nombre") for r in resumenes})
        return {"obras": filas, "promedioPagadas": promedio, "nPagadas": len(pagadas), "materiales": materiales}

    @staticmethod
    def _respuesta_automatizaciones(obra):
        """Lista guardada + todo lo derivado de cada una (se recalcula siempre)."""
        lista = obra.get("automatizaciones") or []
        return {
            "catalogo": aut_mod.CATALOGO,
            "automatizaciones": [{**a, "resultado": aut_mod.resultado(a)} for a in lista],
        }

    def _pdf_automatizacion(self, obra_id, auto_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        a = next((x for x in obra.get("automatizaciones") or [] if x.get("id") == auto_id), None)
        if a is None:
            return self._error("Esa automatización no existe.", 404)
        try:
            datos = pdf_automatizacion.generar(a, obra)
        except Exception as e:
            return self._error(f"No pude generar el PDF: {e}", 500)
        nombre = ((a.get("params") or {}).get("nombre") or "automatizacion").replace(" ", "_")
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_tablero(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        try:
            datos = pdf_tablero.generar(t, obra)
        except Exception as e:
            return self._error(f"No pude generar el PDF: {e}", 500)
        nombre = (t.get("nombre") or "tablero").replace(" ", "_")
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_tablero_unifilar(self, obra_id, tablero_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        t = next((x for x in obra.get("tableros") or [] if x["id"] == tablero_id), None)
        if t is None:
            return self._error("Ese tablero no existe.", 404)
        try:
            datos = pdf_tablero.generar_unifilar(t, obra)
        except Exception as e:
            return self._error(f"No pude generar el PDF: {e}", 500)
        nombre = (t.get("nombre") or "tablero").replace(" ", "_") + "_unifilar"
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_tableros_todos(self, obra_id):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        if not obra.get("tableros"):
            return self._error("Esta obra todavía no tiene ningún tablero.", 404)
        try:
            datos = pdf_tablero.generar_todos(obra)
        except Exception as e:
            return self._error(f"No pude generar el PDF: {e}", 500)
        nombre = (obra["obra"].get("nombre") or "obra").replace(" ", "_") + "_tableros"
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_presupuesto(self, obra_id, query):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        qs = parse_qs(query)
        modo = (qs.get("modo") or ["con"])[0]
        if modo not in ("con", "sin", "solo"):
            modo = "con"
        try:
            datos = pdf_presupuesto.generar(obra, modo=modo)
        except Exception as e:
            return self._error(f"No pude generar el PDF: {e}", 500)
        nombre = (obra["obra"].get("nombre") or "presupuesto").replace(" ", "_")
        if modo != "con":
            nombre += "_" + modo
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_informe(self, obra_id, query):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        qs = parse_qs(query)
        pedido = (qs.get("modulos") or [""])[0]
        if pedido:
            modulos = [m for m in pedido.split(",") if m in pdf_informe.MODULOS]
        else:
            modulos = pdf_informe.MODULOS_POR_DEFECTO
        materiales_con_precio = (qs.get("precio") or ["1"])[0] != "0"
        try:
            datos = pdf_informe.generar(obra, modulos, materiales_con_precio=materiales_con_precio)
        except Exception as e:
            return self._error(f"No pude generar el informe: {e}", 500)
        nombre = (obra["obra"].get("nombre") or "informe").replace(" ", "_")
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}_informe.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_materiales(self, obra_id, query):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        qs = parse_qs(query)
        mostrar_precio = (qs.get("precio") or ["1"])[0] != "0"
        try:
            datos = pdf_materiales.generar(obra, mostrar_precio=mostrar_precio)
        except Exception as e:
            return self._error(f"No pude generar la lista de materiales: {e}", 500)
        nombre = (obra["obra"].get("nombre") or "obra").replace(" ", "_") + "_materiales"
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _pdf_routeo(self, obra_id, cuerpo):
        obra = almacen.leer_obra(obra_id)
        if obra is None:
            return self._error("Esa obra no está en este equipo.", 404)
        proyecto = cuerpo.get("proyecto") or obra.get("canalizacion") or {}
        try:
            datos = pdf_routeo.generar(
                obra, proyecto, cuerpo.get("hojas") or {},
                formato=cuerpo.get("formato", "a4"),
                orientacion=cuerpo.get("orientacion", "landscape"),
                ocultos=cuerpo.get("ocultos"))
        except ValueError as e:
            return self._error(str(e), 400)
        except Exception as e:
            return self._error(f"No pude generar el PDF de Routeo: {e}", 500)
        nombre = (obra["obra"].get("nombre") or "obra").replace(" ", "_") + "_routeo"
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Content-Disposition", f'inline; filename="{nombre}.pdf"')
        self.end_headers()
        self.wfile.write(datos)

    def _render_plano(self, obra_id, consulta):
        import io
        obra = almacen.leer_obra(obra_id) or {}
        nombre = (obra.get("plano") or {}).get("archivo")
        ruta = almacen.ruta_plano(obra_id, nombre) if nombre else None
        if ruta is None:
            return self._error("Esta obra todavía no tiene plano.", 404)
        try:
            import pymupdf
        except ImportError:
            return self._error("Falta instalar PyMuPDF.", 500)
        zoom = 2.0
        try:
            zoom = max(0.5, min(4.0, float(parse_qs(consulta).get("zoom", ["2"])[0])))
        except ValueError:
            pass
        doc = pymupdf.open(str(ruta))
        pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
        datos = pix.tobytes("png")
        doc.close()
        self.send_response(200)
        self.send_header("Content-Type", "image/png")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    # ------------------------------------------------------------ estaticos
    def _estatico(self, ruta):
        if ruta in ("/", ""):
            ruta = "/index.html"
        destino = (DIR_WEB / ruta.lstrip("/")).resolve()
        if not str(destino).startswith(str(DIR_WEB.resolve())) or not destino.is_file():
            self.send_error(404, "No encontrado")
            return
        tipo = mimetypes.guess_type(str(destino))[0] or "application/octet-stream"
        datos = destino.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(datos)


def crear(puerto=0):
    """Puerto 0 = el sistema elige uno libre; evita choques con otras apps."""
    return ThreadingHTTPServer(("127.0.0.1", puerto), Handler)
