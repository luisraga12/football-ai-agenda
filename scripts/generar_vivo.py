"""Genera data/vivo.json: marcador en vivo desde ESPN (Football AI Agenda).

Lee la configuracion de la semana actual (scripts/config/semana-actual.json
y, si existe, scripts/config/semana-<N>-entresemana.json), pide los
scoreboards de ESPN para cada par (liga, fecha) y escribe un JSON con el
marcador, el minuto y el estado de cada partido de la semana.

Reglas (orden del jefe, 24 nov 2026; propuesta-vivo-cache.md):
  1. Solo API publica de ESPN, sin clave. Se intenta primero
     site.api.espn.com y, si falla, site.web.api.espn.com (el respaldo
     que el jefe preparo para el navegador; aqui no hay CORS, pero el
     400 intermitente de ESPN afecta a los dos hosts).
  2. Los partidos se identifican por liga + fecha + IDs de equipo, nunca
     por nombre: si un partido del config no aparece en ESPN, queda
     registrado como fallo, no se inventa nada.
  3. El archivo se escribe de forma segura: se genera en un temporal,
     se valida (JSON bien formado, lista de partidos, campos requeridos)
     y solo entonces se reemplaza data/vivo.json. Si TODAS las consultas
     fallan, el archivo anterior se conserva intacto y el script sale
     con codigo 1 (el workflow lo registra, no escribe nada roto).
  4. Mezcla (merge): los partidos de fechas que no se consultaron en
     esta corrida conservan su ultimo dato conocido (con su
     actualizado_en). Y siembra (seed): todo partido del config que
     aun no tiene entrada en vivo.json recibe una entrada
     programada (estado 'pre', sin marcador, origen 'config'), para
     que vivo.json siempre traiga TODOS los partidos de la semana y
     la pagina nunca se quede sin marcador en vivo por un partido
     descubierto tarde. La siembra nunca inventa un resultado: la
     entrada programada no muestra marcador hasta que ESPN lo
     publique.
  5. Latido (heartbeat, 18 dic 2026 — cambia la regla anterior):
     una entrada solo se actualiza cuando cambia su contenido real
     (estado, minuto o marcador) y conserva su actualizado_en si no
     cambio; PERO el archivo se reescribe en cada corrida en que al
     menos una consulta a ESPN salio bien, aunque ningun partido
     haya cambiado, para que generado_en siempre marque la ultima
     corrida sana. Antes, si nada cambiaba, no se reescribia y
     generado_en quedaba congelado en el ultimo cambio real (18 dic
     2026: 15:41 CST todo el dia con ESPN respondiendo bien), y la
     vigilancia de respaldo lo leia como marcador muerto y disparaba
     respaldos en falso. Si TODAS las consultas a ESPN fallan y el
     contenido no cambio, NO se reescribe: generado_en viejo ahi si
     significa dato congelado de verdad y la vigilancia debe verlo.
     Costo aceptado: un commit por corrida del workflow en ventana
     de partidos (cada 5 min segun el cron) aunque solo cambie la
     hora; a cambio generado_en es una senal de salud confiable.
  6. Los fallos se registran en data/vivo-log.json (ultimas 50 entradas)
     para auditarlos; vivo.json lleva solo un campo "advertencia" corto.

  7. En juego: cada partido con estado "in" pide su summary de ESPN
     (mismo respaldo de host que el scoreboard) y publica rojas,
     stats (posesion/tiros/TDA/corners) y cambios en vivo.json. Si el
     summary falla, se conservan las ultimas conocidas y el fallo
     queda en vivo-log.json; la corrida no falla. Un partido
     terminado conserva sus ultimas stats (las finales).
  8. Log de snapshots (M3, 3 dic 2026 — cambia la regla anterior):
     CADA partido en juego deja UN snapshot por corrida en
     data/live-log/YYYY-MM-DD.jsonl (fecha de Mexico, append-only),
     tenga o no stats nuevas: minuto, marcador, TDA, posesion, tiros,
     corners, rojas y cambios. Antes solo se guardaba si el contenido
     habia cambiado y habia al menos un stat, asi que el log quedaba
     con 1-2 snapshots por partido (ver DIAGNOSTICO.md: 46 lineas
     para 39 partidos; 28 de 37 terminados sin ningun snapshot).
     Los duplicados exactos se evitan leyendo el archivo del dia
     (y el de ayer) antes de escribir: no se repite un snapshot con
     mismo (evento, minuto, marcador, TDA). Nunca se borra ni se
     reescribe el archivo: solo se anade al final.
  9. Snapshot de cierre: cuando un partido pasa de "in" a "post" en
     esta corrida se pide el summary una ultima vez y se guarda un
     snapshot con cierre=true y las stats FINALES. Sin esto el ultimo
     snapshot podia ser del 45' o del 76' y nunca habia estado final.
     El cierre no se duplica: si ya existe uno para ese evento, no se
     escribe otro. Los snapshots de cierre son para calibrar (punto
     final), no para la prediccion en vivo mostrada (ver el parche de
     generar_resultados.py en M3).
  10. Procedencia de las stats: cada snapshot lleva stats_de =
      "summary" (frescas de esta corrida), "anterior" (heredadas
      porque el summary fallo) o "ninguna" (sin stats: se guarda
      igual minuto+marcador, con nulls, nunca 0 inventado). La
      calibracion solo usa stats_de="summary" para la regresion;
      "anterior"/"ninguna" solo valen para la trayectoria de
      minuto+marcador. stats_completas=true exige TDA de ambos lados.

Uso:
    python3 scripts/generar_vivo.py [--config scripts/config/semana-actual.json]
                                     [--salida data/vivo.json] [--todas]
                                     [--live-log-dir data/live-log]
    --todas: consulta todas las fechas de la semana (no solo hoy y ayer).
             Sin --todas se consultan las fechas de hoy y de ayer (hora
             de Mexico), que es lo que corre el workflow cada 5 minutos.
             Ayer se consulta para cerrar en "post" con su marcador
             final real los partidos terminados el dia anterior: el
             scoreboard de hoy ya no los trae, y sin ayer quedarian
             congelados en su ultimo estado conocido (26 nov 2026).
"""

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# Modulo hermano (scripts/): los scripts siempre se corren como
# `python3 scripts/*.py` desde la raiz del repo, asi que resuelve.
from http_resiliente import descargar_json
from rutas_seguras import ruta_segura, semana_valida, validar_rutas_args  # noqa: E402

MX = ZoneInfo("America/Mexico_City")
UTC = timezone.utc

HOSTS = [
    "https://site.api.espn.com/apis/site/v2/sports/soccer",
    "https://site.web.api.espn.com/apis/site/v2/sports/soccer",
]

CAMPOS = ("liga", "fecha", "home_id", "away_id", "home", "away",
          "estado", "detalle", "minuto", "marcador_local",
          "marcador_visita", "actualizado_en", "evento_id")

TIPOS_ROJA = ("Red Card", "Second Yellow Card")


def fetch_json(url):
    """Pide una URL y devuelve el JSON. Lanza la excepcion si falla.
    Con reintentos (ver http_resiliente.py): un error transitorio
    ya no tumba el vivo de un partido."""
    return descargar_json(url)


def scoreboard(liga, fecha):
    """Scoreboard de ESPN para (liga, fecha), con respaldo de host.

    Devuelve (datos, host_usado). Lanza la ultima excepcion si los dos
    hosts fallan.
    """
    url_path = f"{liga}/scoreboard?dates={fecha.replace('-', '')}"
    ultimo_error = None
    for host in HOSTS:
        try:
            return fetch_json(f"{host}/{url_path}"), host
        except Exception as e:  # noqa: BLE001 - se reintenta con el otro host
            ultimo_error = e
    raise ultimo_error


def summary(liga, event_id):
    """Summary de ESPN para un evento, con respaldo de host.

    Devuelve el JSON. Lanza la ultima excepcion si los dos hosts
    fallan. Usa el mismo mecanismo resiliente que scoreboard()
    (http_resiliente.py): un error transitorio no tumba la corrida.
    """
    url_path = f"{liga}/summary?event={event_id}"
    ultimo_error = None
    for host in HOSTS:
        try:
            return fetch_json(f"{host}/{url_path}")
        except Exception as e:  # noqa: BLE001 - se reintenta con el otro host
            ultimo_error = e
    raise ultimo_error


def extraer_partido(evento, liga, fecha, ahora_iso):
    """Saca marcador/minuto/estado de un evento de ESPN (o None)."""
    comps = (evento.get("competitions") or [None])[0]
    if not comps:
        return None
    competidores = comps.get("competitors") or []
    ids = {}
    nombres = {}
    for c in competidores:
        equipo = c.get("team") or {}
        rol = c.get("homeAway")
        ids[rol] = str(equipo.get("id"))
        nombres[rol] = equipo.get("displayName", "")
        marcador = c.get("score")
        try:
            marcador = None if marcador is None else int(float(marcador))
        except (TypeError, ValueError):
            marcador = None
        ids[rol + "_score"] = marcador
    st = comps.get("status") or {}
    tipo = st.get("type") or {}
    minuto = st.get("displayClock") or ""
    return {
        "liga": liga,
        "fecha": fecha,
        "home_id": int(ids["home"]) if ids.get("home") else None,
        "away_id": int(ids["away"]) if ids.get("away") else None,
        "home": nombres.get("home", ""),
        "away": nombres.get("away", ""),
        "estado": tipo.get("state", "pre"),
        "detalle": tipo.get("detail") or tipo.get("shortDetail") or "",
        "minuto": minuto,
        "marcador_local": ids.get("home_score"),
        "marcador_visita": ids.get("away_score"),
        "actualizado_en": ahora_iso,
        "evento_id": evento.get("id"),
    }


def _num_stat(stats, nombre):
    """Valor numerico de una estadistica del boxscore (o None).

    ESPN trae "value" en null y el numero en "displayValue" como
    texto; se acepta value si es numero y si no se parsea
    displayValue. Nunca se inventa un 0.
    """
    for s in stats or []:
        if s.get("name") != nombre:
            continue
        v = s.get("value")
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return v
        dv = s.get("displayValue")
        if dv is None:
            return None
        try:
            return int(str(dv))
        except (TypeError, ValueError):
            pass
        try:
            return float(str(dv))
        except (TypeError, ValueError):
            return None
    return None


def extraer_rojas_stats(summary, home_id, away_id):
    """(rojas, stats, cambios, minuto) de un summary ESPN.

    - rojas: keyEvents "Red Card"/"Second Yellow Card": equipo por
      team.id ("H"/"A"), minuto de clock.displayValue, jugador del
      primer participant.
    - stats: boxscore.teams[].statistics por team.id (no por orden):
      possessionPct, totalShots, shotsOnTarget, wonCorners. Valores
      numericos (value, respaldo displayValue); None si falta un
      dato, nunca 0 inventado.
    - cambios: keyEvents "Substitution" -> {local: [minutos],
      visita: [minutos]} (solo minuto y equipo; no se registra quien
      entra/sale porque el orden de participants no esta documentado).
    - minuto: displayClock del summary ("" si no lo trae, p. ej. un
      partido terminado: el llamador usa el minuto del scoreboard
      como respaldo).
    """
    rojas = []
    cambios = {"local": [], "visita": []}
    for k in summary.get("keyEvents") or []:
        tipo = (k.get("type") or {}).get("text", "")
        team_id = str((k.get("team") or {}).get("id", ""))
        if team_id == str(home_id):
            lado = "local"
        elif team_id == str(away_id):
            lado = "visita"
        else:
            lado = None
        reloj = (k.get("clock") or {}).get("displayValue", "") or ""
        m = re.search(r"(\d+)", reloj)
        minuto_ev = (m.group(1) + "'") if m else ""
        if tipo in TIPOS_ROJA:
            parts = k.get("participants") or []
            jugador = ""
            if parts:
                jugador = ((parts[0].get("athlete") or {})
                           .get("displayName") or "")
            rojas.append({"equipo": "H" if lado == "local" else "A",
                          "minuto": minuto_ev, "jugador": jugador})
        elif tipo == "Substitution" and lado is not None and m:
            try:
                cambios[lado].append(int(m.group(1)))
            except ValueError:
                pass
    status = ((summary.get("header") or {}).get("competitions") or [{}])[0]
    minuto_sum = ((status.get("status") or {}).get("displayClock")) or ""
    stats = None
    vals = {}
    for t in ((summary.get("boxscore") or {}).get("teams") or []):
        tid = str((t.get("team") or {}).get("id", ""))
        if tid == str(home_id):
            suf = "h"
        elif tid == str(away_id):
            suf = "a"
        else:
            continue
        st = t.get("statistics") or []
        vals[suf] = {
            "pos": _num_stat(st, "possessionPct"),
            "tiros": _num_stat(st, "totalShots"),
            "tda": _num_stat(st, "shotsOnTarget"),
            "corn": _num_stat(st, "wonCorners"),
        }
    if vals:
        stats = {"min": minuto_sum,
                 "pos_h": vals.get("h", {}).get("pos"),
                 "pos_a": vals.get("a", {}).get("pos"),
                 "tiros_h": vals.get("h", {}).get("tiros"),
                 "tiros_a": vals.get("a", {}).get("tiros"),
                 "tda_h": vals.get("h", {}).get("tda"),
                 "tda_a": vals.get("a", {}).get("tda"),
                 "corn_h": vals.get("h", {}).get("corn"),
                 "corn_a": vals.get("a", {}).get("corn")}
    return rojas, stats, cambios, minuto_sum


def contenido_igual(a, b):
    """True si dos entradas de vivo.json dicen lo mismo (estado,
    minuto, marcador, rojas, stats y cambios). actualizado_en y origen
    no cuentan: si el contenido no cambio, la entrada se conserva tal
    cual (su actualizado_en no avanza; el que avanza siempre es el
    generado_en del archivo, ver regla 5)."""
    for campo in ("estado", "detalle", "minuto", "marcador_local",
                  "marcador_visita", "rojas", "stats", "cambios"):
        if a.get(campo) != b.get(campo):
            return False
    return True


def _minuto_num(txt):
    """Minuto como entero ("45'+2'" -> 45, "90'+8'" -> 90, "" -> None).

    La calibracion ordena por minuto numerico; el texto original se
    conserva en el snapshot como "minuto".
    """
    m = re.match(r"^\s*(\d+)", str(txt or ""))
    return int(m.group(1)) if m else None


def _armar_snapshot(cuando_iso, semana, liga, ext, stats, stats_de,
                    cierre=False, backfill=False):
    """Un snapshot v2 (compatible con v1: conserva todos sus campos).

    Campos nuevos: semana, fecha_partido (para rearmar la trayectoria
    de un partido que cruza la medianoche de Mexico), minuto_num,
    cambios, stats_de, stats_completas, cierre, backfill. Los valores
    que ESPN no trae son null, nunca 0 inventado. backfill=true solo
    lo pone scripts/backfill_cierre.py (snapshot final rescatado
    despues, no observado en vivo)."""
    st = stats if isinstance(stats, dict) else {}
    completas = (stats_de == "summary"
                 and st.get("tda_h") is not None
                 and st.get("tda_a") is not None)
    return {
        "cuando": cuando_iso, "evento": ext.get("evento_id"),
        "liga": liga, "semana": semana,
        "fecha_partido": ext.get("fecha"),
        "home": ext["home"], "away": ext["away"],
        "minuto": ext.get("minuto", ""),
        "minuto_num": _minuto_num(ext.get("minuto", "")),
        "marcador": [ext.get("marcador_local"),
                     ext.get("marcador_visita")],
        "tiros": [st.get("tiros_h"), st.get("tiros_a")],
        "tda": [st.get("tda_h"), st.get("tda_a")],
        "pos": [st.get("pos_h"), st.get("pos_a")],
        "corners": [st.get("corn_h"), st.get("corn_a")],
        "rojas": ext.get("rojas", []),
        "cambios": ext.get("cambios", {"local": [], "visita": []}),
        "stats_de": stats_de,
        "stats_completas": completas,
        "cierre": cierre,
        "backfill": backfill,
    }


def _clave_snapshot(s):
    """Clave anti-duplicado: mismo evento, minuto, marcador y TDA.

    Dos corridas en el mismo minuto con los mismos datos son el mismo
    estado del partido: no se guarda dos veces. Si cambia CUALQUIERA
    de los cuatro (minuto, marcador o TDA de un lado), es un estado
    nuevo y si se guarda. El "cuando" NO entra en la clave: dos
    corridas con 5 min de diferencia que ven lo mismo no duplican.
    """
    tda = s.get("tda") or [None, None]
    marc = s.get("marcador") or [None, None]
    return (str(s.get("evento")), str(s.get("minuto")),
            marc[0], marc[1], tda[0], tda[1], bool(s.get("cierre")))


def _claves_existentes(log_dir, fechas):
    """Claves de snapshots ya guardadas en los archivos de esas fechas.

    Se leen el archivo de hoy y el de ayer (un partido que cruza la
    medianoche de Mexico reparte sus snapshots en dos archivos). Los
    archivos son pequenos (decenas de lineas/dia a cadencia real,
    ~200/dia a cadencia ideal de 5 min); leerlos enteros es barato.
    Las lineas rotas se saltan, nunca tumban la corrida.
    """
    claves = set()
    for fecha in fechas:
        path = ruta_segura(os.path.join(log_dir, f"{fecha}.jsonl"))
        if not os.path.isfile(path):
            continue
        try:
            with open(path, encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    try:
                        claves.add(_clave_snapshot(json.loads(linea)))
                    except ValueError:
                        continue
        except OSError:
            continue
    return claves


def _ya_hay_cierre(log_dir, evento_id):
    """True si ya existe un snapshot de cierre para ese evento.

    Se revisan TODOS los .jsonl del directorio (son pocos archivos,
    uno por dia). El cierre se escribe una sola vez por partido.
    """
    if not os.path.isdir(log_dir):
        return False
    for nombre in sorted(os.listdir(log_dir)):
        if not nombre.endswith(".jsonl"):
            continue
        try:
            with open(os.path.join(log_dir, nombre),
                      encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    try:
                        s = json.loads(linea)
                    except ValueError:
                        continue
                    if (str(s.get("evento")) == str(evento_id)
                            and s.get("cierre")):
                        return True
        except OSError:
            continue
    return False


def registrar_snapshots(snapshots, log_dir, fecha_mx, fecha_ayer_mx=None):
    """Anade snapshots a data/live-log/YYYY-MM-DD.jsonl (fecha de
    Mexico, append-only). Devuelve cuantos se escribieron.

    M3 (3 dic 2026): se escribe UN snapshot por partido en juego por
    corrida, tenga o no stats nuevas, y un snapshot de cierre por
    partido terminado. Anti-duplicado: antes de escribir se leen las
    claves ya guardadas (hoy + ayer) y se salta el snapshot cuya
    clave ya existe. Nunca se borra ni se reescribe el archivo: solo
    se anade al final (open "a" + flush + fsync). Si no hay snapshots
    no se crea nada.
    """
    if not snapshots:
        return 0
    fechas = [fecha_mx] + ([fecha_ayer_mx] if fecha_ayer_mx else [])
    vistas = _claves_existentes(log_dir, fechas)
    os.makedirs(log_dir, exist_ok=True)
    path = ruta_segura(os.path.join(log_dir, f"{fecha_mx}.jsonl"))
    escritos = 0
    with open(path, "a", encoding="utf-8") as f:
        for s in snapshots:
            clave_s = _clave_snapshot(s)
            if clave_s in vistas:
                continue
            vistas.add(clave_s)
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
            escritos += 1
        f.flush()
        os.fsync(f.fileno())
    return escritos


def registrar_fallos(fallos, log_path):
    """Agrega fallos a data/vivo-log.json (ultimas 50 entradas)."""
    registro = []
    if os.path.isfile(log_path):
        try:
            with open(log_path, encoding="utf-8") as f:
                registro = json.load(f)
        except (OSError, ValueError):
            registro = []
    registro.extend(fallos)
    registro = registro[-50:]
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(registro, f, ensure_ascii=False, indent=2)
        f.write("\n")


def cargar_config(path_config):
    """Partidos de la semana actual + entre semana (si hay)."""
    with open(path_config, encoding="utf-8") as f:
        actual = json.load(f)
    semana = actual.get("semana")
    semana_valida(semana)  # se usa en rutas; tipo original intacto
    partidos = list(actual.get("partidos") or [])
    base = os.path.dirname(path_config)
    entresemana = os.path.join(base, f"semana-{semana}-entresemana.json")
    if os.path.isfile(entresemana):
        with open(entresemana, encoding="utf-8") as f:
            partidos += list(json.load(f).get("partidos") or [])
    return semana, partidos


def clave(p):
    return (p["liga"], p["fecha"], str(p["home_id"]), str(p["away_id"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="scripts/config/semana-actual.json")
    ap.add_argument("--salida", default="data/vivo.json")
    ap.add_argument("--log", default="data/vivo-log.json")
    ap.add_argument("--todas", action="store_true",
                    help="consultar todas las fechas, no solo hoy")
    ap.add_argument("--live-log-dir", default="data/live-log",
                    help="directorio del log de snapshots en vivo "
                         "(JSONL por fecha, Mexico; default data/live-log)")
    args = ap.parse_args()
    validar_rutas_args(args)

    ahora_utc = datetime.now(UTC)
    ahora_iso = ahora_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    hoy_mx_dt = datetime.now(MX)
    hoy_mx = hoy_mx_dt.strftime("%Y-%m-%d")
    # Ayer (hora de Mexico): se consulta ademas de hoy para cerrar en
    # "post" con su marcador final real los partidos terminados el dia
    # anterior. El scoreboard de hoy ya no los trae; sin ayer, el merge
    # los dejaba congelados en su ultimo estado conocido (p. ej.
    # Toluca-Atlas "in" 23' 1-0 y Monterrey-America "pre" en main la
    # noche del 25-26 nov 2026).
    ayer_mx = (hoy_mx_dt - timedelta(days=1)).strftime("%Y-%m-%d")

    semana, partidos = cargar_config(args.config)
    pares = sorted({(p["liga"], p["fecha"]) for p in partidos})
    if not args.todas:
        pares = [par for par in pares if par[1] in (hoy_mx, ayer_mx)]
    if not pares:
        print(f"Sin fechas que consultar hoy ni ayer ({hoy_mx}, {ayer_mx}); "
              "no se escribe nada.")
        return 0

    # Datos previos (merge): si el archivo existe y es valido, se conserva.
    previos = {}
    viejo = None
    if os.path.isfile(args.salida):
        try:
            with open(args.salida, encoding="utf-8") as f:
                viejo = json.load(f)
            for p in viejo.get("partidos") or []:
                p.setdefault("evento_id", None)
                previos[clave(p)] = p
        except (OSError, ValueError):
            print("AVISO: vivo.json anterior ilegible; se regenera desde cero.")
            viejo = None

    nuevos = dict(previos)
    fallos = []
    snapshots = []
    cierres = []  # M3: partidos que en esta corrida pasan in -> post
    consultados = 0
    consultas_ok = 0  # scoreboards de ESPN que respondieron bien
    encontrados = 0
    for liga, fecha in pares:
        consultados += 1
        try:
            datos, host = scoreboard(liga, fecha)
        except Exception as e:  # noqa: BLE001 - se registra y se sigue
            fallos.append({"cuando": ahora_iso, "liga": liga, "fecha": fecha,
                           "error": f"{type(e).__name__}: {e}"})
            print(f"FALLO {liga} {fecha}: {e}")
            continue
        consultas_ok += 1
        eventos = datos.get("events") or []
        por_ids = {}
        for ev in eventos:
            ext = extraer_partido(ev, liga, fecha, ahora_iso)
            if ext and ext["home_id"] and ext["away_id"]:
                por_ids[(str(ext["home_id"]), str(ext["away_id"]))] = ext
        for p in partidos:
            if (p["liga"], p["fecha"]) != (liga, fecha):
                continue
            ext = por_ids.get((str(p["home_id"]), str(p["away_id"])))
            if ext is None:
                fallos.append({"cuando": ahora_iso, "liga": liga,
                               "fecha": fecha,
                               "error": f"partido no en ESPN: "
                                        f"{p['home']} vs {p['away']}"})
                continue
            anterior = nuevos.get(clave(ext))
            # Vivo (27 nov 2026): rojas/stats/cambios del summary, solo
            # en juego. Si el summary falla se conservan las ultimas
            # conocidas y el fallo queda en vivo-log.json; la corrida
            # no falla. Un partido terminado conserva sus ultimas
            # stats (las finales).
            # M3: stats_de registra DE DONDE salen las stats de este
            # snapshot: "summary" (frescas), "anterior" (heredadas
            # porque el summary fallo) o "ninguna" (sin stats).
            stats_de = "ninguna"
            if ext["estado"] == "in" and ext.get("evento_id"):
                sumario = None
                try:
                    sumario = summary(liga, ext["evento_id"])
                except Exception as e:  # noqa: BLE001 - fail-soft
                    fallos.append({"cuando": ahora_iso, "liga": liga,
                                   "fecha": fecha,
                                   "error": f"summary no disponible: "
                                            f"{ext['home']} vs {ext['away']}: "
                                            f"{type(e).__name__}: {e}"})
                    print(f"AVISO summary {liga} {ext['evento_id']}: {e}")
                if sumario:
                    rojas, stats, cambios, minuto_sum = extraer_rojas_stats(
                        sumario, ext["home_id"], ext["away_id"])
                    ext["rojas"] = rojas
                    ext["stats"] = stats
                    ext["cambios"] = cambios
                    stats_de = "summary" if stats is not None else "ninguna"
                    min_ef = minuto_sum or ext.get("minuto") or ""
                    if stats is not None:
                        stats["min"] = min_ef
                    if min_ef:
                        ext["minuto"] = min_ef
                elif anterior is not None:
                    for campo in ("rojas", "stats", "cambios"):
                        if campo in anterior:
                            ext[campo] = anterior[campo]
                    stats_de = ("anterior"
                                if anterior.get("stats") is not None
                                else "ninguna")
            elif anterior is not None:
                # No en juego (o sin evento): conserva sus ultimas
                # rojas/stats (las finales de un terminado).
                for campo in ("rojas", "stats", "cambios"):
                    if campo in anterior:
                        ext[campo] = anterior[campo]
            # M3: snapshot para el log en vivo: UNO por corrida por
            # cada partido en juego, tenga o no stats nuevas. Antes
            # solo se guardaba si habia stats Y el contenido habia
            # cambiado: con el programador de GitHub disparando tan
            # poco, eso dejo 28 de 37 terminados sin ningun snapshot.
            # Sin stats se guarda igual (minuto+marcador, nulls en
            # stats, nunca 0 inventado); el anti-duplicado de
            # registrar_snapshots evita repetir el mismo estado.
            if ext["estado"] == "in":
                snapshots.append(_armar_snapshot(
                    ahora_iso, semana, liga, ext, ext.get("stats"),
                    stats_de))
            # M3: transicion in -> post: se marca para el snapshot de
            # cierre (summary final despues del bucle). Sin esto el
            # ultimo snapshot podia ser del 45' o del 76'.
            if (anterior is not None and anterior.get("estado") == "in"
                    and ext["estado"] == "post"):
                cierres.append({"liga": liga, "ext": dict(ext),
                                "anterior": anterior})
            if anterior is not None and contenido_igual(anterior, ext):
                # Sin cambio real: se conserva la entrada tal cual (con
                # su actualizado_en); solo avanza el generado_en del
                # archivo (regla 5).
                pass
            else:
                nuevos[clave(ext)] = ext
            encontrados += 1
        print(f"OK {liga} {fecha} via {host.split('/')[2]}: "
              f"{len(eventos)} eventos en el scoreboard.")

    # M3: snapshots de cierre. Por cada partido que en esta corrida
    # paso de "in" a "post" se pide el summary una ultima vez y se
    # guarda un snapshot con cierre=true y las stats FINALES (FT).
    # Si el summary falla, se cierra con las ultimas stats conocidas
    # y stats_de="anterior" (nunca se inventa un 0). Si el partido
    # nunca se vio "in" (el programador no disparo en todo el
    # partido), aqui NO se inventa trayectoria: esos casos los cubre
    # el backfill aparte (scripts/backfill_cierre.py, M3).
    for c in cierres:
        ext_c = c["ext"]
        evento_c = ext_c.get("evento_id")
        if evento_c and _ya_hay_cierre(args.live_log_dir, str(evento_c)):
            continue
        stats_c = ext_c.get("stats")
        stats_de_c = "anterior" if stats_c is not None else "ninguna"
        if evento_c:
            try:
                sum_c = summary(c["liga"], evento_c)
                rojas_c, stats_n, cambios_c, _min_c = extraer_rojas_stats(
                    sum_c, ext_c["home_id"], ext_c["away_id"])
                if stats_n is not None:
                    stats_c = stats_n
                    stats_de_c = "summary"
                    ext_c["rojas"] = rojas_c
                    ext_c["cambios"] = cambios_c
            except Exception as e:  # noqa: BLE001 - fail-soft
                fallos.append({"cuando": ahora_iso, "liga": c["liga"],
                               "fecha": ext_c.get("fecha"),
                               "error": "summary de cierre no disponible: "
                                        f"{ext_c['home']} vs "
                                        f"{ext_c['away']}: "
                                        f"{type(e).__name__}: {e}"})
                print(f"AVISO summary cierre {c['liga']} {evento_c}: {e}")
        snapshots.append(_armar_snapshot(
            ahora_iso, semana, c["liga"], ext_c, stats_c, stats_de_c,
            cierre=True))

    # Siembra: todo partido del config sin entrada recibe una entrada
    # programada (estado 'pre', sin marcador, origen 'config'). Asi
    # vivo.json cubre la semana completa aunque ESPN aun no publique
    # el partido, la corrida solo consulte las fechas de hoy o el
    # partido se haya descubierto tarde (paso 0). La siembra nunca
    # inventa un resultado: la entrada programada no muestra marcador
    # hasta que ESPN lo publique, y en la siguiente corrida el dato
    # real de ESPN la reemplaza (misma clave liga/fecha/ids).
    sembrados = 0
    for p in partidos:
        k = (p["liga"], p["fecha"], str(p["home_id"]), str(p["away_id"]))
        if k not in nuevos:
            nuevos[k] = {
                "liga": p["liga"], "fecha": p["fecha"],
                "home_id": p["home_id"], "away_id": p["away_id"],
                "home": p["home"], "away": p["away"],
                "estado": "pre", "detalle": "", "minuto": "",
                "marcador_local": None, "marcador_visita": None,
                "actualizado_en": ahora_iso, "origen": "config",
                "evento_id": None,
            }
            sembrados += 1

    if not partidos:
        print("FALLO TOTAL: el config no trae partidos; vivo.json "
              "no se toca.")
        return 1
    # Si todas las consultas fallaron, igual se escribe la siembra
    # (partidos programados, sin marcador): la pagina muestra los
    # partidos programados en vez de quedarse sin vivo.json. Los
    # fallos quedan en vivo-log.json.

    lista = [nuevos[k] for k in sorted(nuevos)]
    # Log de snapshots en vivo (append-only, uno por partido en juego
    # por corrida + un cierre por partido terminado; M3). Se escribe
    # antes de decidir la escritura de vivo.json: un snapshot nuevo se
    # publica aunque vivo.json no haya cambiado, y el latido de
    # generado_en no crea snapshots (anti-duplicado intacto).
    n_snaps = registrar_snapshots(snapshots, args.live_log_dir, hoy_mx,
                                  ayer_mx)
    previos_lista = (viejo.get("partidos")
                     if isinstance(viejo, dict) else None)
    sin_cambios = previos_lista == lista
    if sin_cambios and consultas_ok == 0:
        # Ninguna consulta a ESPN salio bien y el contenido es el
        # mismo de antes: NO se reescribe. generado_en conserva su
        # hora vieja a proposito, para que la vigilancia vea el dato
        # congelado de verdad (regla 5). Los fallos igual se
        # registran.
        if fallos:
            registrar_fallos(fallos, args.log)
        print(f"vivo.json: sin cambios y sin consultas exitosas a ESPN "
              f"({len(lista)} partidos, {len(fallos)} fallo(s), "
              f"{n_snaps} snapshot(s) en esta corrida); "
              "no se reescribe.")
        return 0
    # Latido (regla 5, 18 dic 2026): aunque sin_cambios sea True, si
    # al menos una consulta salio bien se reescribe el archivo con
    # generado_en = ahora. Asi generado_en marca la ultima corrida
    # sana y la vigilancia no confunde "sin cambios" con "muerto".
    # Los snapshots ya se registraron arriba con su anti-duplicado:
    # reescribir vivo.json no crea snapshots falsos.
    advertencia = None
    if fallos:
        advertencia = (f"{len(fallos)} fallo(s) en la ultima corrida "
                       f"({ahora_iso}); se conserva el ultimo dato bueno.")
    salida = {
        "version": 1,
        "generado_en": ahora_iso,
        "generado_en_mx": datetime.now(MX).strftime("%Y-%m-%dT%H:%M:%S-06:00"),
        "semana": semana,
        "fuente": "ESPN scoreboard (site.api.espn.com, respaldo "
                  "site.web.api.espn.com)",
        "partidos": lista,
        "advertencia": advertencia,
    }
    # Validacion antes de escribir: estructura minima.
    assert isinstance(salida["partidos"], list)
    for p in salida["partidos"]:
        for campo in CAMPOS:
            assert campo in p, f"falta {campo} en {p}"

    os.makedirs(os.path.dirname(args.salida) or ".", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(args.salida) or ".",
                               prefix=".vivo-", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, args.salida)

    if fallos:
        registrar_fallos(fallos, args.log)

    if sin_cambios:
        print(f"vivo.json: sin cambios de contenido ({len(lista)} "
              f"partidos, {len(fallos)} fallo(s), "
              f"{n_snaps} snapshot(s) en esta corrida); "
              f"generado_en actualizado a {ahora_iso}.")
    else:
        print(f"vivo.json: {len(lista)} partidos "
              f"({encontrados} actualizados en esta corrida, "
              f"{sembrados} sembrados del config, "
              f"{len(fallos)} fallo(s), "
              f"{n_snaps} snapshot(s) en esta corrida).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
