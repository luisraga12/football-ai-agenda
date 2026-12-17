#!/usr/bin/env python3
"""Historial de aciertos del modelo — RUTINA AUTOMATICA DE LOS LUNES (A4).

Reemplaza la rutina manual de cada lunes (nota del 24 nov 2026 en PLAN.md:
"el historial de aciertos de la semana cerrada se calcula a mano cada
lunes"). Si alguien se olvida, la tabla se queda vieja: el calculo manual
de la semana 2 se hizo el viernes 27 nov 2026 (fecha_calculo 2026-11-27)
con solo 4/40 partidos terminados (0/4 en 1X2) y asi quedo incrustado en
index.html; el cierre real de esa semana (lunes 30 nov) nunca se calculo.

Que hace este script (un solo paso, sin tocar index.html):
  1. Lee los ev.json CONGELADOS de la semana cerrada (fin de semana +
     entre semana): los partidos, el estado y el marcador final, y los
     mercados con momios + EV.
  2. Lee las PREDICCIONES PRE-PARTIDO (probabilidades Poisson y mercados
     con momios + EV) de los archivos pre-partido (--tabla-pre y
     --ev-pre), que el wrapper resuelve solos desde el historial de git:
     la última versión de cada archivo antes del segundo día de la
     semana (regla verificada en la semana 2, ver README). Solo los
     partidos sin registro pre-partido (descubiertos ya empezada la
     semana) usan el ev.json congelado, y quedan marcados como
     fuente_prediccion "congelado" en el detalle.
     POR QUÉ NO BASTA EL EV.JSON CONGELADO: el flujo diario REGENERA
     ev.json y la tabla Poisson cada día, y a partir del sábado 28 nov
     2026 las probabilidades ya incluyen los resultados del viernes en
     los últimos 5: en la semana 2, 9/38 favoritos 1X2 cambiaron entre
     la tabla del 27 nov (la del cálculo manual) y el ev.json congelado,
     y los EV 1X2 pasaron p. ej. de +21.9% a -3.7% (Werder). Puntuar el
     congelado es puntuar con ventaja (look-ahead): el 1X2 sale 44/95
     en vez del 28/75 real pre-partido. Sin --tabla-pre/--ev-pre el
     script sigue funcionando con el congelado, pero lo dice en voz alta
     (aviso + campo "advertencia_deriva" en el JSON).
  3. Busca el resultado final de cada partido, en este orden (nada se
     inventa; sin resultado final el partido queda "sin resultado" y no
     entra en los denominadores):
       a. scoreboards guardados en data/semana-N/raw/ (solo completed);
       b. el marcador del propio ev.json, solo si estado_partido == 'post';
       c. ESPN en vivo (scoreboard keyless por liga y fecha) para los que
          sigan sin final — imprescindible: en la semana 2 el raw quedo
          congelado con 5 partidos en 'in'/'pre' (Guadalajara-Pachuca,
          Cruz Azul-Leon, Boca-Gimnasia, Atletico-MG-Vasco,
          Medellin-Once Caldas) y sin este paso la semana no cierra;
       d. archivo de resultados verificados (--verificados), si existe.
  3. Evalua por partido, con las MISMAS definiciones que la revision de
     la Semana 1 que el jefe ya verifico (calcular_historial.py):
       - Favorito 1X2: el 1/X/2 con mayor P. Acierto si coincide.
       - Mas 2.5: solo cuando P(+2.5) > 50%; Menos 2.5 cuando <= 50%.
       - BTTS: cuando P(BTTS) > 50%; No-BTTS cuando <= 50%.
       - Empates: cuantos terminaron en X y en cuantos el favorito era X.
     Y ADEMAS, lo que el calculo manual no cubria:
       - Recomendacion por partido (regla de Luis, 28 nov 2026, misma
         que generar_resultados.py): el pick con MAS PROBABILIDAD entre
         los de EV >= +5% en TODOS los mercados; si ninguno llega, el de
         mayor EV marcado "No cumple la regla". Acierto/fallo con la
         misma evaluacion de picks de generar_resultados.py
         (_evaluar_pick): 1X2, Total, Spread, AH, BTTS, Doble, DNB,
         Total 1.5/3.5. Los picks de Corners NO se evaluan con goles
         (no hay corners en el resultado) y el DNB en empate queda en
         "sin evaluar": se cuentan aparte, nunca como acierto ni fallo.
  4. Escribe, con el MISMO esquema que el historial manual (compatible
     hacia atras: las claves viejas de "resumen" no cambian, solo se
     anaden):
       - data/semana-N/historial.json (resumen + resumen_pre_partido +
         recomendacion + por_mercado + detalle por partido con su fuente
         de resultado y de prediccion + advertencias)
       - data/semana-N/historial.html (fragmento "Como le fue al modelo"
         con los mismos marcadores HISTORIAL-INICIO/FIN que el jefe ya
         porta a index.html; la tabla original va intacta y se anade el
         resumen de la recomendacion + una tabla de recomendaciones).

NO va en run_semana.py (flujo diario): ahi los partidos aun no se
juegan y el historial saldria vacio o parcial — lo mismo dice el
docstring de run_historial.py. Tampoco toca index.html (eso sigue
siendo el port del jefe, con el fragmento que este script genera).
Se enchufa en su propio workflow .github/workflows/actualizar-historial.yml
(lunes 13:00 UTC = 07:00 CST, tras el cierre del domingo) o a mano con
scripts/run_historial_auto.py, que detecta sola cual es la semana cerrada.

Uso:
    python3 scripts/calcular_historial_auto.py --semana 2 --fecha 2026-11-30
    python3 scripts/calcular_historial_auto.py --semana 2 \
        --tabla-pre /tmp/prematch/tabla-poisson-semana-2.md \
        --tabla-pre /tmp/prematch/tabla-poisson-semana-2-entresemana.md \
        --ev-pre /tmp/prematch/ev-fs.json --ev-pre /tmp/prematch/ev-mw.json
    python3 scripts/run_historial_auto.py            # lunes: autodetecta
    python3 scripts/run_historial_auto.py --semana 3 --fecha 2026-12-07
    python3 scripts/run_historial_auto.py --sin-git  # sin arqueología git

Codigos de salida: 0 semana cerrada y escrita; 2 semana PARCIAL (algun
partido sin resultado final) y no se escribio nada, salvo
--permitir-parcial (escribe con estado "parcial" y lista los pendientes);
1 error de entradas (falta ev.json, config o raw).
"""

import argparse
import json
import os
import re
import sys
import unicodedata
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
from http_resiliente import url_segura
from rutas_seguras import validar_rutas_args  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MX = ZoneInfo("America/Mexico_City")
DIAS = ("Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom")

# Mapa display name (ev.json) -> slug ESPN, para el fetch en vivo de los
# partidos sin final. Primero se lee de los configs de la semana
# (scripts/config/semana-N.json); esto es solo el respaldo para las ligas
# que el descubrimiento agrego sin actualizar el mapa del config.
LIGAS_ESPN = {
    "Premier League": "eng.1",
    "LaLiga": "esp.1",
    "Bundesliga": "ger.1",
    "Serie A": "ita.1",
    "Liga MX": "mex.1",
    "Eredivisie": "ned.1",
    "Turkish Super Lig": "tur.1",
    "MLS": "usa.1",
    "Ligue 1": "fra.1",
    "Portuguese Primeira Liga": "por.1",
    "Danish Superliga": "den.1",
    "Greek Super League": "gre.1",
    "Argentine Liga Profesional de Fútbol": "arg.1",
    "Brazilian Serie A": "bra.1",
    "Colombian Primera A": "col.1",
    "Champions League": "uefa.champions",
    "Europa League": "uefa.europa",
}


def fecha_mexico():
    """Fecha de hoy en Mexico (America/Mexico_City), no la de la VM (UTC)."""
    return datetime.now(MX).date().isoformat()


def _norm(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s.lower())


def _linea_txt(linea):
    return ("%.1f" % float(linea)).rstrip("0").rstrip(".")


# ---------------------------------------------------------------------------
# Picks: copia fiel de generar_resultados.py (28 nov 2026) — _candidatos,
# _color_por_prob_ev y _evaluar_pick. Se copian (no se importan) porque
# generar_resultados.py fija sus configs a la semana actual en import.
# Mantener sincronizadas con ese archivo y con calcular_ev.py.
# ---------------------------------------------------------------------------

def _color_por_prob_ev(prob, momio=None):
    """Semáforo base de Luis, regla v5 (28 nov 2026)."""
    if momio is None or prob is None:
        return None
    if prob >= 60 and momio >= 2.0:
        return "verde"
    ev = prob / 100.0 * momio - 1.0
    if ev >= 0.0 and prob >= 25 and momio < 8.0:
        return "amarillo"
    return "rojo"


def _candidatos(p):
    """Todos los picks de todos los mercados con momio, EV y probabilidad."""
    mercados = p.get("mercados") or {}
    picks = []

    def agregar(mercado, nombre, momio, ev, prob):
        if momio is None or ev is None or prob is None:
            return
        try:
            momio = float(momio)
            ev = float(ev)
            prob = float(prob)
        except (TypeError, ValueError):
            return
        picks.append({"mercado": mercado, "pick": nombre,
                      "momio": momio, "ev": ev, "prob": prob})

    x12 = mercados.get("1X2") or {}
    if isinstance(x12.get("momios"), dict) and isinstance(x12.get("ev"), dict):
        for nombre, mk, ek in (("Local", "home", "1"),
                               ("Empate", "draw", "X"),
                               ("Visita", "away", "2")):
            momio = x12["momios"].get(mk)
            evv = x12["ev"].get(ek)
            prob = ((evv + 1) / momio * 100
                    if momio and evv is not None else None)
            agregar("1X2", nombre, momio, evv, prob)
    tot = mercados.get("total") or {}
    if isinstance(tot.get("momios"), dict) and isinstance(tot.get("ev"), dict):
        linea = tot.get("linea")
        p_over = tot.get("p_over")
        if linea is not None and p_over is not None:
            lt = _linea_txt(linea)
            agregar("Total", f"Más {lt}", tot["momios"].get("over"),
                    tot["ev"].get("mas"), p_over)
            agregar("Total", f"Menos {lt}", tot["momios"].get("under"),
                    tot["ev"].get("menos"), 100 - p_over)
    spr = mercados.get("spread") or {}
    if isinstance(spr.get("momios"), dict) and isinstance(spr.get("ev"), dict):
        pc = spr.get("p_cubre_local")
        hl = spr["momios"].get("home_linea")
        al = spr["momios"].get("away_linea")
        if pc is not None and hl is not None and al is not None:
            agregar("Spread", f"Spread local {hl:+.1f}",
                    spr["momios"].get("home"), spr["ev"].get("local"), pc)
            agregar("Spread", f"Spread visitante {al:+.1f}",
                    spr["momios"].get("away"), spr["ev"].get("visitante"),
                    100 - pc)
    btts = mercados.get("btts") or {}
    if isinstance(btts.get("momios"), dict) and isinstance(btts.get("ev"), dict):
        agregar("BTTS", "BTTS Sí", btts["momios"].get("si"),
                btts["ev"].get("si"), btts.get("p_btts"))
        agregar("BTTS", "BTTS No", btts["momios"].get("no"),
                btts["ev"].get("no"), btts.get("p_no_btts"))
    ah = mercados.get("asian_handicap") or {}
    if isinstance(ah.get("momios"), dict) and isinstance(ah.get("ev"), dict):
        la = ah.get("linea")
        pc_ah = ah.get("p_cubre_local")
        if la is not None and pc_ah is not None:
            agregar("AH", f"AH local {la:+.1f}",
                    ah["momios"].get("local"), ah["ev"].get("local"), pc_ah)
            agregar("AH", f"AH visitante {(-la):+.1f}",
                    ah["momios"].get("visitante"),
                    ah["ev"].get("visitante"), 100 - pc_ah)
    dob = mercados.get("double_chance") or {}
    if (isinstance(dob.get("momios"), dict)
            and isinstance(dob.get("ev"), dict)
            and isinstance(dob.get("prob"), dict)):
        for nombre, clave in (("Doble 1X", "1X"), ("Doble 12", "12"),
                              ("Doble X2", "X2")):
            agregar("Doble", nombre, dob["momios"].get(clave),
                    dob["ev"].get(clave), dob["prob"].get(clave))
    dnb = mercados.get("draw_no_bet") or {}
    if (isinstance(dnb.get("momios"), dict)
            and isinstance(dnb.get("ev"), dict)
            and isinstance(dnb.get("prob"), dict)):
        agregar("DNB", "DNB local", dnb["momios"].get("local"),
                dnb["ev"].get("local"), dnb["prob"].get("local"))
        agregar("DNB", "DNB visitante", dnb["momios"].get("visitante"),
                dnb["ev"].get("visitante"), dnb["prob"].get("visitante"))
    for clave_ou in ("over_under_15", "over_under_35"):
        ou = mercados.get(clave_ou) or {}
        if isinstance(ou.get("momios"), dict) and isinstance(ou.get("ev"), dict):
            linea_ou = ou.get("linea")
            p_over_ou = ou.get("p_over")
            if linea_ou is not None and p_over_ou is not None:
                lt_ou = _linea_txt(linea_ou)
                nombre_ou = f"Total {lt_ou}"
                agregar(nombre_ou, f"{nombre_ou} más",
                        ou["momios"].get("over"), ou["ev"].get("mas"),
                        p_over_ou)
                agregar(nombre_ou, f"{nombre_ou} menos",
                        ou["momios"].get("under"), ou["ev"].get("menos"),
                        100 - p_over_ou)
    cor = mercados.get("total_corners") or {}
    if isinstance(cor.get("momios"), dict) and isinstance(cor.get("ev"), dict):
        linea_cor = cor.get("linea")
        p_over_cor = cor.get("p_over")
        if linea_cor is not None and p_over_cor is not None:
            lt_cor = _linea_txt(linea_cor)
            agregar("Córners", f"Córners más {lt_cor}",
                    cor["momios"].get("over"), cor["ev"].get("mas"),
                    p_over_cor)
            agregar("Córners", f"Córners menos {lt_cor}",
                    cor["momios"].get("under"), cor["ev"].get("menos"),
                    100 - p_over_cor)
    return picks


def _evaluar_pick(pick, gl, ga):
    """True si el pick acerto con el marcador final, False si fallo,
    None si no se puede evaluar con goles (Corners, DNB en empate) o el
    formato no se reconoce. Nunca se inventa un acierto."""
    if pick in ("Local", "Visita", "Empate"):
        real = "Local" if gl > ga else ("Visita" if ga > gl else "Empate")
        return pick == real
    m = re.match(r"^(Más|Menos)\s+(\d+[.,]\d+)$", pick or "")
    if m:
        linea = float(m.group(2).replace(",", "."))
        total = gl + ga
        return total > linea if m.group(1) == "Más" else total < linea
    m = re.match(r"^Spread\s+(local|visita|visitante)\s+([+-]?\d+[.,]\d+)$",
                 pick or "")
    if m:
        linea = float(m.group(2).replace(",", "."))
        margen = (gl - ga) if m.group(1) == "local" else (ga - gl)
        return margen + linea > 0
    m = re.match(r"^AH\s+(local|visita|visitante)\s+([+-]?\d+[.,]\d+)$",
                 pick or "")
    if m:
        linea = float(m.group(2).replace(",", "."))
        margen = (gl - ga) if m.group(1) == "local" else (ga - gl)
        return margen + linea > 0
    if pick in ("BTTS Sí", "BTTS No"):
        ambos = gl > 0 and ga > 0
        return ambos if pick == "BTTS Sí" else not ambos
    m = re.match(r"^Doble\s+(1X|12|X2)$", pick or "")
    if m:
        lado = m.group(1)
        if lado == "1X":
            return gl >= ga
        if lado == "12":
            return gl != ga
        return ga >= gl
    m = re.match(r"^DNB\s+(local|visitante)$", pick or "")
    if m:
        if gl == ga:
            return None
        return gl > ga if m.group(1) == "local" else ga > gl
    m = re.match(r"^Total\s+(\d+[.,]\d+)\s+(más|menos)$", pick or "")
    if m:
        linea = float(m.group(1).replace(",", "."))
        total = gl + ga
        return total > linea if m.group(2) == "más" else total < linea
    # Corners: no se evalua con el marcador de goles (no hay corners
    # en los datos de resultado); nunca se inventa un acierto.
    if (pick or "").startswith("Córners "):
        return None
    return None


def recomendacion(p):
    """Recomendacion del partido, regla de Luis (28 nov 2026): el pick con
    MAS PROBABILIDAD entre los de EV >= +5% en todos los mercados; si
    ninguno llega, el de mayor EV marcado 'No cumple la regla'."""
    picks = _candidatos(p)
    if not picks and p.get("mejor_pick") and p.get("mejor_ev") is not None \
            and p.get("mejor_decimal") is not None \
            and p.get("mejor_prob") is not None:
        # Respaldo: ev.json viejo sin mercados (no deberia pasar).
        picks = [{"mercado": "1X2", "pick": p["mejor_pick"],
                  "momio": p["mejor_decimal"],
                  "ev": p["mejor_ev"], "prob": p["mejor_prob"]}]
    con_valor = [c for c in picks if c["ev"] >= 0.05]
    if con_valor:
        elegido = max(con_valor, key=lambda c: c["prob"])
        return {"pick": elegido["pick"], "mercado": elegido["mercado"],
                "momio": elegido["momio"],
                "prob": round(elegido["prob"], 1), "ev": elegido["ev"],
                "color": _color_por_prob_ev(elegido["prob"],
                                            elegido["momio"]),
                "cumple_regla": True}
    if picks:
        elegido = max(picks, key=lambda c: c["ev"])
        return {"pick": elegido["pick"], "mercado": elegido["mercado"],
                "momio": elegido["momio"],
                "prob": round(elegido["prob"], 1), "ev": elegido["ev"],
                "color": _color_por_prob_ev(elegido["prob"],
                                            elegido["momio"]),
                "cumple_regla": False}
    return None


# ---------------------------------------------------------------------------
# Fuentes de resultados
# ---------------------------------------------------------------------------

def leer_resultados_raw(raw_dirs):
    """Resultados reales de los scoreboards guardados (solo completed).

    Devuelve {(norm_home, norm_away): (goles_local, goles_visita)}."""
    res = {}
    for raw_dir in raw_dirs:
        if not raw_dir or not os.path.isdir(raw_dir):
            print(f"AVISO: sin raw/ en {raw_dir}, se salta.")
            continue
        for fn in sorted(os.listdir(raw_dir)):
            if not fn.startswith("scoreboard_"):
                continue
            try:
                sb = json.load(open(os.path.join(raw_dir, fn),
                                    encoding="utf-8"))
            except (OSError, ValueError) as e:
                print(f"AVISO: {fn} no se pudo leer ({e}), se salta.")
                continue
            for e in sb.get("events", []):
                comp = e["competitions"][0]
                if not comp.get("status", {}).get("type", {}).get("completed"):
                    continue
                h = next(x for x in comp["competitors"]
                         if x["homeAway"] == "home")
                a = next(x for x in comp["competitors"]
                         if x["homeAway"] == "away")
                res[(_norm(h["team"]["displayName"]),
                     _norm(a["team"]["displayName"]))] = (
                    int(float(h["score"])), int(float(a["score"])))
    return res


def leer_tabla_md(path):
    """Filas de la tabla Poisson del .md (solo para el cruce de control:
    el favorito 1X2 del .md debe coincidir con el de ev.json; si cambia,
    se avisa — las probabilidades se regeneran a diario y el .md puede
    ser de otra corrida). Devuelve {(norm_home, norm_away): fila}."""
    filas = {}
    if not path or not os.path.exists(path):
        return filas
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.startswith("|"):
            continue
        c = [x.strip() for x in line.split("|")]
        if len(c) < 13 or not any(c[1].startswith(d) for d in DIAS):
            continue
        filas[(_norm(c[4]), _norm(c[5]))] = {
            "fecha": c[1], "liga": c[3], "home": c[4], "away": c[5],
            "p1": float(c[8].rstrip("%")),
            "px": float(c[9].rstrip("%")),
            "p2": float(c[10].rstrip("%")),
            "p_over": float(c[11].rstrip("%")),
            "p_btts": float(c[12].rstrip("%")),
        }
    return filas


def mapa_ligas(semana):
    """Slug ESPN por liga: primero los configs de la semana, luego el
    respaldo LIGAS_ESPN (el descubrimiento agrega ligas al ev.json sin
    actualizar el mapa del config)."""
    mapa = dict(LIGAS_ESPN)
    for suf in ("", "-entresemana"):
        ruta = os.path.join(ROOT, "scripts", "config",
                            f"semana-{semana}{suf}.json")
        if os.path.exists(ruta):
            try:
                cfg = json.load(open(ruta, encoding="utf-8"))
                for slug, nombre in (cfg.get("ligas") or {}).items():
                    mapa[nombre] = slug
            except (OSError, ValueError):
                pass
    return mapa


def fetch_espn(liga_slug, fecha):
    """Scoreboard ESPN keyless de una liga y una fecha (YYYY-MM-DD).
    Devuelve {(norm_home, norm_away): (gh, ga)} solo de completed."""
    ymd = fecha.replace("-", "")
    url = ("https://site.api.espn.com/apis/site/v2/sports/soccer/"
           f"{liga_slug}/scoreboard?dates={ymd}")
    req = urllib.request.Request(url_segura(url), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        sb = json.load(r)
    res = {}
    for e in sb.get("events", []):
        comp = e["competitions"][0]
        if not comp.get("status", {}).get("type", {}).get("completed"):
            continue
        h = next(x for x in comp["competitors"] if x["homeAway"] == "home")
        a = next(x for x in comp["competitors"] if x["homeAway"] == "away")
        res[(_norm(h["team"]["displayName"]),
             _norm(a["team"]["displayName"]))] = (
            int(float(h["score"])), int(float(a["score"])))
    return res


def cargar_pre_match(tabla_paths, ev_paths):
    """Predicciones pre-partido.

    Devuelve (pre_probs, pre_mercados):
      pre_probs: {(norm_home, norm_away): (p1, px, p2, p_over, p_btts)}
      pre_mercados: {(norm_home, norm_away): mercados (dict)}
    Las tablas .md mandan sobre el ev.json pre-partido (la tabla es la
    que usaba el calculo manual); el ev.json pre-partido aporta los
    mercados con momios + EV para la recomendacion."""
    pre_probs = {}
    pre_mercados = {}
    for path in tabla_paths or []:
        for clave, f in leer_tabla_md(path).items():
            pre_probs[clave] = (f["p1"], f["px"], f["p2"],
                                f["p_over"], f["p_btts"])
        print(f"Pre-partido: {len(leer_tabla_md(path))} filas en {path}.")
    for path in ev_paths or []:
        try:
            ev = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError) as e:
            print(f"AVISO: {path} no se pudo leer ({e}), se salta.")
            continue
        n_p = n_m = 0
        for p in ev.get("partidos", []):
            clave = (_norm(p.get("home")), _norm(p.get("away")))
            pc = p.get("prob_cruda") or {}
            if pc and pc.get("1") is not None and clave not in pre_probs:
                pre_probs[clave] = (round(pc.get("1", 0), 1),
                                    round(pc.get("X", 0), 1),
                                    round(pc.get("2", 0), 1),
                                    round(pc.get("over25", 0), 1),
                                    round(pc.get("btts", 0), 1))
                n_p += 1
            if p.get("mercados"):
                pre_mercados[clave] = p["mercados"]
                n_m += 1
        print(f"Pre-partido: {n_p} probs + {n_m} mercados en {path}.")
    return pre_probs, pre_mercados


# ---------------------------------------------------------------------------
# Evaluacion
# ---------------------------------------------------------------------------

def evaluar(partidos, res_raw, verificados, mapa, hacer_fetch,
            pre_probs=None, pre_mercados=None):
    """Evalua todos los partidos. Devuelve (resumen, recomendacion,
    detalle, pendientes, fuentes)."""
    detalle = []
    fuentes = {"raw": 0, "ev_post": 0, "espn_vivo": 0, "verificado": 0,
               "sin_resultado": 0}
    fuentes_pred = {"pre-partido": 0, "congelado": 0, "sin_prediccion": 0}
    pre_probs = pre_probs or {}
    pre_mercados = pre_mercados or {}
    r = {"n": 0, "con_resultado": 0, "sin_resultado": 0,
         "n_sin_prediccion": 0,
         "aciertos_1x2": 0, "ok_mas25": 0, "n_mas25": 0,
         "ok_menos25": 0, "n_menos25": 0,
         "ok_btts": 0, "n_btts": 0, "ok_no_btts": 0, "n_no_btts": 0,
         "empates_reales": 0, "favoritos_empate": 0,
         "por_liga": {}}
    rec = {"n_con_recomendacion": 0, "aciertos": 0, "fallos": 0,
           "sin_evaluar": 0, "no_cumple_n": 0, "pct": 0.0,
           "por_mercado": {}}
    pendientes = []
    sin_prediccion = []
    cache_espn = {}

    for p in partidos:
        home, away = p.get("home"), p.get("away")
        liga = p.get("liga")
        fecha = p.get("fecha")
        clave = (_norm(home), _norm(away))
        # --- prediccion: pre-partido primero; el congelado solo como
        # respaldo y marcado como tal; sin ninguna, no se puntua nada
        # (nunca se puntua con ceros: el ev.json viejo no trae prob_cruda).
        if clave in pre_probs:
            p1, px, p2, p_over, p_btts = pre_probs[clave]
            fuente_pred = "pre-partido"
        else:
            pc = p.get("prob_cruda") or {}
            if pc and pc.get("1") is not None:
                p1, px, p2 = (round(pc.get("1", 0), 1),
                              round(pc.get("X", 0), 1),
                              round(pc.get("2", 0), 1))
                p_over = round(pc.get("over25", 0), 1)
                p_btts = round(pc.get("btts", 0), 1)
                fuente_pred = "congelado"
            else:
                p1 = px = p2 = p_over = p_btts = None
                fuente_pred = "sin_prediccion"
        fuentes_pred[fuente_pred] += 1
        f = {"fecha": fecha, "liga": liga, "home": home, "away": away,
             "p1": p1, "px": px, "p2": p2,
             "p_over": p_over, "p_btts": p_btts,
             "fuente_prediccion": fuente_pred}
        r["n"] += 1
        liga_r = r["por_liga"].setdefault(
            liga, {"n": 0, "aciertos_1x2": 0})
        liga_r["n"] += 1

        # --- resultado final, en orden: raw > ev.json (post) > ESPN > verif.
        gh = ga = None
        fuente = None
        if clave in res_raw:
            gh, ga = res_raw[clave]
            fuente = "raw"
        elif (p.get("estado_partido") == "post"
                and isinstance(p.get("marcador"), dict)
                and p["marcador"].get("local") is not None):
            gh = p["marcador"]["local"]
            ga = p["marcador"]["visita"]
            fuente = "ev.json (post)"
        else:
            slug = mapa.get(liga)
            if hacer_fetch and slug and fecha:
                ck = (slug, fecha)
                if ck not in cache_espn:
                    try:
                        cache_espn[ck] = fetch_espn(slug, fecha)
                        print(f"ESPN en vivo: {slug} {fecha} -> "
                              f"{len(cache_espn[ck])} finales.")
                    except Exception as e:
                        print(f"AVISO: ESPN {slug} {fecha} fallo ({e}); "
                              "el partido queda sin resultado.")
                        cache_espn[ck] = {}
                if clave in cache_espn[ck]:
                    gh, ga = cache_espn[ck][clave]
                    fuente = f"ESPN en vivo ({fecha})"
            if gh is None:
                for v in verificados:
                    if v["home"] == home and v["away"] == away:
                        gh, ga = v["goles_local"], v["goles_visita"]
                        fuente = "verificado: " + v["fuente"]
                        break

        # --- recomendacion: mercados pre-partido si los hay, si no los
        # del ev.json congelado (queda marcado en el detalle).
        if fuente_pred == "sin_prediccion":
            d = {**f, "favorito": None, "fuente_resultado": fuente,
                 "recomendacion": None}
            r["n_sin_prediccion"] += 1
            d["resultado"] = (f"{gh}-{ga}" if gh is not None
                              else "sin resultado")
            d["acierto_1x2"] = None
            d["acierto_recomendacion"] = None
            sin_prediccion.append({
                "fecha": fecha, "liga": liga, "home": home, "away": away,
                "motivo": "sin predicción publicada (ni pre-partido ni "
                          "prob_cruda en el ev.json congelado)"})
            detalle.append(d)
            continue
        fav = max(("1", f["p1"]), ("X", f["px"]), ("2", f["p2"]),
                  key=lambda kv: kv[1])[0]
        d = {**f, "favorito": fav, "fuente_resultado": fuente}
        if clave in pre_mercados:
            p_reco = dict(p)
            p_reco["mercados"] = pre_mercados[clave]
            d["fuente_recomendacion"] = "ev pre-partido"
        else:
            p_reco = p
            d["fuente_recomendacion"] = "ev congelado"
        reco = recomendacion(p_reco)
        d["recomendacion"] = reco
        if reco is not None:
            rec["n_con_recomendacion"] += 1
            if not reco["cumple_regla"]:
                rec["no_cumple_n"] += 1
            pm = rec["por_mercado"].setdefault(
                reco["mercado"], {"n": 0, "aciertos": 0, "fallos": 0,
                                  "sin_evaluar": 0})
            pm["n"] += 1

        if gh is None:
            r["sin_resultado"] += 1
            fuentes["sin_resultado"] += 1
            d["resultado"] = "sin resultado"
            d["acierto_1x2"] = None
            d["acierto_recomendacion"] = None
            pendientes.append({"fecha": fecha, "liga": liga,
                               "home": home, "away": away,
                               "motivo": "sin resultado final en raw, "
                                         "ev.json ni ESPN en vivo"})
            detalle.append(d)
            continue

        fuentes[{"raw": "raw", "ev.json (post)": "ev_post"}.get(
            fuente, "espn_vivo" if fuente and fuente.startswith("ESPN")
            else "verificado")] += 1
        r["con_resultado"] += 1
        real = "1" if gh > ga else ("X" if gh == ga else "2")
        d["resultado"] = f"{gh}-{ga} ({real})"
        d["acierto_1x2"] = fav == real
        r["aciertos_1x2"] += d["acierto_1x2"]
        liga_r["aciertos_1x2"] += d["acierto_1x2"]
        if real == "X":
            r["empates_reales"] += 1
        if fav == "X":
            r["favoritos_empate"] += 1
        total = gh + ga
        if f["p_over"] > 50:
            r["n_mas25"] += 1
            ok = total > 2.5
            r["ok_mas25"] += ok
            d["mas25"] = "acierto" if ok else "fallo"
        else:
            r["n_menos25"] += 1
            ok = total <= 2
            r["ok_menos25"] += ok
            d["menos25"] = "acierto" if ok else "fallo"
        if f["p_btts"] > 50:
            r["n_btts"] += 1
            ok = gh > 0 and ga > 0
            r["ok_btts"] += ok
            d["btts"] = "acierto" if ok else "fallo"
        else:
            r["n_no_btts"] += 1
            ok = not (gh > 0 and ga > 0)
            r["ok_no_btts"] += ok
            d["no_btts"] = "acierto" if ok else "fallo"

        if reco is not None:
            pm = rec["por_mercado"][reco["mercado"]]
            ac = _evaluar_pick(reco["pick"], gh, ga)
            d["acierto_recomendacion"] = ac
            if ac is True:
                rec["aciertos"] += 1
                pm["aciertos"] += 1
            elif ac is False:
                rec["fallos"] += 1
                pm["fallos"] += 1
            else:
                rec["sin_evaluar"] += 1
                pm["sin_evaluar"] += 1
                d["motivo_sin_evaluar"] = (
                    "Corners o DNB en empate: no se evalua con goles")
        else:
            d["acierto_recomendacion"] = None
        detalle.append(d)

    n = r["con_resultado"]
    r["pct_1x2"] = round(100 * r["aciertos_1x2"] / n, 1) if n else 0
    ev_n = rec["aciertos"] + rec["fallos"]
    rec["pct"] = round(100 * rec["aciertos"] / ev_n, 1) if ev_n else 0.0
    return r, rec, detalle, pendientes, fuentes, sin_prediccion, fuentes_pred


def resumen_pre_partido(detalle):
    """Resumen solo de los partidos con prediccion pre-partido: es la
    cifra valida del modelo. Los puntuados con el congelado van aparte
    (pueden llevar ventaja: en la semana 2 salen 13/20 en 1X2)."""
    sub = [d for d in detalle
           if d.get("fuente_prediccion") == "pre-partido"
           and d.get("resultado") != "sin resultado"]
    con = [d for d in sub if d.get("acierto_1x2") is not None]
    # La recomendacion pre-partido exige ADEMAS mercados pre-partido:
    # 5 partidos de entre semana no los traen y usan el congelado.
    reco = [d for d in sub
            if d.get("fuente_recomendacion") == "ev pre-partido"
            and d.get("acierto_recomendacion") is not None]
    return {
        "n": len(sub),
        "aciertos_1x2": sum(1 for d in con if d["acierto_1x2"]),
        "pct_1x2": (round(100 * sum(1 for d in con if d["acierto_1x2"])
                          / len(con), 1) if con else 0.0),
        "reco_aciertos": sum(1 for d in reco if d["acierto_recomendacion"]),
        "reco_n": len(reco),
        "reco_pct": (round(100 * sum(1 for d in reco
                                     if d["acierto_recomendacion"])
                           / len(reco), 1) if reco else 0.0),
    }


def lectura(r, rec, estado, pre=None):
    """Lectura honesta del historial, generada desde los numeros."""
    out = []
    if r["con_resultado"] == 0:
        out.append("Sin resultados todavía: la semana no se ha jugado.")
        return out
    out.append(
        f"Favorito 1X2: {r['aciertos_1x2']}/{r['con_resultado']} "
        f"({r['pct_1x2']}%). "
        + (f"Pre-partido: {pre['aciertos_1x2']}/{pre['n']} "
           f"({pre['pct_1x2']}%) — esa es la cifra válida; el resto se "
           f"puntúa con el ev.json congelado. "
           if pre and pre["n"] < r["n"] else "")
        + ("Bajo: el 1X2 es el mercado más flojo del modelo; su EV "
           "debe leerse con más cautela que el de totales."
           if r["pct_1x2"] < 50 else
           "Por encima de la mitad: el favorito 1X2 aguantó."))
    out.append(
        f"Empates: {r['empates_reales']} de {r['con_resultado']} "
        f"partidos terminaron en X y el modelo puso el empate como "
        f"favorito en {r['favoritos_empate']}. "
        + ("El modelo casi no caza el empate: nunca lo pone de "
           "favorito y los empates lo tumban."
           if r["empates_reales"] > 0 and r["favoritos_empate"] == 0
           else ""))
    out.append(
        f"Totales: Más 2.5 {r['ok_mas25']}/{r['n_mas25']} cuando el "
        f"modelo daba >50%; Menos 2.5 {r['ok_menos25']}/{r['n_menos25']} "
        f"cuando daba <=50%. BTTS {r['ok_btts']}/{r['n_btts']} y "
        f"No-BTTS {r['ok_no_btts']}/{r['n_no_btts']}.")
    out.append(
        f"Recomendación (mayor prob. entre EV ≥ +5%): "
        f"{rec['aciertos']}/{rec['aciertos'] + rec['fallos']} "
        f"({rec['pct']}%)"
        + (f"; {rec['sin_evaluar']} sin evaluar "
           f"(Córners o DNB en empate)" if rec["sin_evaluar"] else "")
        + (f"; {rec['no_cumple_n']} no cumplían la regla EV ≥ +5% "
           f"(mayor EV disponible)" if rec["no_cumple_n"] else "")
        + ".")
    if estado == "parcial":
        out.append("SEMANA PARCIAL: faltan resultados finales; los "
                   "denominadores solo cuentan los partidos cerrados.")
    if r.get("n_sin_prediccion"):
        out.append(f"{r['n_sin_prediccion']} partidos sin predicción "
                   "publicada: excluidos de los denominadores.")
    return [x for x in out if x]


def fragmento_html(semana, fecha_calculo, r, rec, detalle, estado,
                   pre=None, fuentes_pred=None):
    """Seccion 'Como le fue al modelo' lista para la pagina.

    La primera tabla es byte-compatible en estructura con la de
    calcular_historial.py (mismas columnas, mismos marcadores); se
    anade el resumen de la recomendacion y una segunda tabla con la
    recomendacion por partido. Si una parte se puntuo con el congelado,
    el resumen muestra tambien la cifra pre-partido (la valida)."""
    def pct(ok, n):
        return f"{ok}/{n}" if n else "—"
    filas = "\n".join(
        f"<tr><td>{d['fecha']}</td><td>{d['liga']}</td>"
        f"<td>{d['home']} vs {d['away']}</td>"
        f"<td>{d['resultado']}</td>"
        f"<td>{'✓' if d.get('acierto_1x2') else ('✗' if d.get('acierto_1x2') is False else '—')}</td>"
        f"<td>{d.get('mas25') or d.get('menos25') or '—'}</td>"
        f"<td>{d.get('btts') or d.get('no_btts') or '—'}</td></tr>"
        for d in detalle)
    filas_rec = "\n".join(
        f"<tr><td>{d['fecha']}</td><td>{d['liga']}</td>"
        f"<td>{d['home']} vs {d['away']}</td>"
        f"<td>{d['resultado']}</td>"
        f"<td>{(d.get('recomendacion') or {}).get('pick', '—')}"
        f" ({(d.get('recomendacion') or {}).get('mercado', '—')})</td>"
        f"<td>{'✓' if d.get('acierto_recomendacion') else ('✗' if d.get('acierto_recomendacion') is False else '—')}</td></tr>"
        for d in detalle)
    aviso = ("<p><strong>Semana parcial:</strong> faltan resultados "
             "finales; los denominadores solo cuentan los cerrados.</p>\n"
             if estado == "parcial" else "")
    split_pre = ""
    if pre and pre["n"] < r["n"]:
        split_pre = (f"\n· Pre-partido: <strong>{pre['aciertos_1x2']}/"
                     f"{pre['n']} ({pre['pct_1x2']}%)</strong> "
                     f"· Recomendación pre-partido: "
                     f"<strong>{pre['reco_aciertos']}/{pre['reco_n']} "
                     f"({pre['reco_pct']}%)</strong>")
        aviso += (f"<p>Nota: {r['n'] - pre['n']} partidos no tienen "
                  "registro pre-partido (descubiertos ya empezada la "
                  "semana) y se puntúan con el ev.json congelado; la "
                  "cifra válida del modelo es la pre-partido.</p>\n")
    return f"""<!-- HISTORIAL-INICIO:{semana} -->
<section class="historial">
<h2>Cómo le fue al modelo — {semana}</h2>
<p>Favorito 1X2: <strong>{r['aciertos_1x2']}/{r['con_resultado']} ({r['pct_1x2']}%)</strong>
· Más 2.5: {pct(r['ok_mas25'], r['n_mas25'])}
· Menos 2.5: {pct(r['ok_menos25'], r['n_menos25'])}
· BTTS: {pct(r['ok_btts'], r['n_btts'])}
· No-BTTS: {pct(r['ok_no_btts'], r['n_no_btts'])}
· Empates: {r['empates_reales']} de {r['con_resultado']}
· Recomendación: <strong>{rec['aciertos']}/{rec['aciertos'] + rec['fallos']} ({rec['pct']}%)</strong>{split_pre}</p>
{aviso}<p class="historial-fecha">Revisión del lunes, fecha de cálculo {fecha_calculo} (México).</p>
<table class="historial-tabla">
<tr><th>Fecha</th><th>Liga</th><th>Partido</th><th>Resultado</th><th>1X2</th><th>Total</th><th>BTTS</th></tr>
{filas}
</table>
<h3>Recomendación por partido</h3>
<table class="historial-tabla">
<tr><th>Fecha</th><th>Liga</th><th>Partido</th><th>Resultado</th><th>Recomendación</th><th>Acierto</th></tr>
{filas_rec}
</table>
</section>
<!-- HISTORIAL-FIN:{semana} -->
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semana", type=int, required=True,
                    help="semana cerrada, p. ej. 2")
    ap.add_argument("--fecha", default=None,
                    help="fecha de cálculo (por defecto hoy en México)")
    ap.add_argument("--root", default=ROOT,
                    help="raíz del repo (por defecto la del script)")
    ap.add_argument("--verificados", default=None)
    ap.add_argument("--tabla-pre", action="append", default=[],
                    help="tabla Poisson pre-partido (.md) — repetible")
    ap.add_argument("--ev-pre", action="append", default=[],
                    help="ev.json pre-partido — repetible")
    ap.add_argument("--salida", default=None)
    ap.add_argument("--html", default=None)
    ap.add_argument("--sin-fetch", action="store_true",
                    help="no consultar ESPN en vivo (solo raw + ev.json)")
    ap.add_argument("--permitir-parcial", action="store_true",
                    help="escribir aunque falten resultados finales")
    args = ap.parse_args()
    validar_rutas_args(args)

    semana = f"semana-{args.semana}"
    outdir = os.path.join(args.root, "data", semana)
    ev_fs = os.path.join(outdir, "ev.json")
    ev_mw = os.path.join(args.root, "data", f"{semana}-entresemana",
                         "ev.json")
    if not os.path.exists(ev_fs):
        print(f"ERROR: falta {ev_fs} (la semana {args.semana} no tiene "
              "ev.json congelado).")
        return 1
    partidos = json.load(open(ev_fs, encoding="utf-8"))["partidos"]
    configs = [semana]
    if os.path.exists(ev_mw):
        partidos += json.load(open(ev_mw, encoding="utf-8"))["partidos"]
        configs.append(f"{semana}-entresemana")
    else:
        print(f"AVISO: sin {ev_mw} (sin entre semana para esta semana).")

    raw_dirs = [os.path.join(outdir, "raw"),
                os.path.join(args.root, "data", f"{semana}-entresemana",
                             "raw")]
    res_raw = leer_resultados_raw(raw_dirs)
    print(f"Resultados en raw: {len(res_raw)} finales.")

    verificados = []
    verif_path = args.verificados or os.path.join(
        outdir, "resultados_verificados.json")
    if os.path.exists(verif_path):
        verificados = json.load(open(verif_path, encoding="utf-8"))
        print(f"Verificados: {len(verificados)} en {verif_path}.")

    # Cruce de control con las tablas .md (si existen): el favorito 1X2
    # debe coincidir con el de ev.json; si no, se avisa (las tablas se
    # regeneran a diario y pueden ser de otra corrida).
    for suf, ruta in (("", os.path.join(
            outdir, f"tabla-poisson-{semana}.md")),
            ("-entresemana", os.path.join(
                args.root, "data", f"{semana}-entresemana",
                f"tabla-poisson-{semana}-entresemana.md"))):
        filas_md = leer_tabla_md(ruta)
        if not filas_md:
            continue
        dif = 0
        for p in partidos:
            f = filas_md.get((_norm(p.get("home")), _norm(p.get("away"))))
            if not f:
                continue
            pc = p.get("prob_cruda") or {}
            fav_ev = max(("1", pc.get("1", 0)), ("X", pc.get("X", 0)),
                         ("2", pc.get("2", 0)), key=lambda kv: kv[1])[0]
            fav_md = max(("1", f["p1"]), ("X", f["px"]), ("2", f["p2"]),
                         key=lambda kv: kv[1])[0]
            if fav_ev != fav_md:
                dif += 1
        print(f"Cruce .md{suf}: {len(filas_md)} filas, favoritos "
              f"distintos de ev.json: {dif}.")

    mapa = mapa_ligas(args.semana)
    pre_probs, pre_mercados = cargar_pre_match(args.tabla_pre,
                                               args.ev_pre)
    advertencia_deriva = None
    if not args.tabla_pre and not args.ev_pre:
        advertencia_deriva = (
            "SIN FUENTES PRE-PARTIDO: las probabilidades y los EV se "
            "puntúan con el ev.json congelado, que el flujo diario "
            "regenera cada día. En la semana 2 eso infló el 1X2 de "
            "28/75 (pre-partido) a 44/95 (congelado): 9/38 favoritos "
            "cambiaron. Usa --tabla-pre/--ev-pre (o "
            "run_historial_auto.py, que los resuelve desde git).")
        print("AVISO: " + advertencia_deriva)
    r, rec, detalle, pendientes, fuentes, sin_pred, fuentes_pred = evaluar(
        partidos, res_raw, verificados, mapa, not args.sin_fetch,
        pre_probs, pre_mercados)
    estado = "cerrada" if not pendientes else "parcial"
    fecha_calculo = args.fecha or fecha_mexico()
    advertencias = []
    if advertencia_deriva:
        advertencias.append(advertencia_deriva)
    if fuentes_pred["congelado"]:
        advertencias.append(
            f"{fuentes_pred['congelado']} partidos sin registro "
            "pre-partido: puntuados con el ev.json congelado "
            "(descubiertos ya empezada la semana).")
    if sin_pred:
        advertencias.append(
            f"{len(sin_pred)} partidos sin predicción publicada: "
            "excluidos de los denominadores.")
    salida = {
        "semana": semana,
        "fecha_calculo": fecha_calculo,
        "estado": estado,
        "configs": configs,
        "resumen": r,
        "resumen_pre_partido": resumen_pre_partido(detalle),
        "recomendacion": rec,
        "lectura": lectura(r, rec, estado,
                           resumen_pre_partido(detalle)),
        "fuentes_resultado": fuentes,
        "fuentes_prediccion": fuentes_pred,
        "advertencias": advertencias,
        "pendientes": pendientes,
        "sin_prediccion": sin_pred,
        "detalle": detalle,
    }
    print(f"{semana}: 1X2 {r['aciertos_1x2']}/{r['con_resultado']} "
          f"({r['pct_1x2']}%), Más 2.5 {r['ok_mas25']}/{r['n_mas25']}, "
          f"BTTS {r['ok_btts']}/{r['n_btts']}, recomendación "
          f"{rec['aciertos']}/{rec['aciertos'] + rec['fallos']} "
          f"({rec['pct']}%), sin resultado: {r['sin_resultado']}, "
          f"sin predicción: {r['n_sin_prediccion']}, "
          f"predicción pre-partido: {fuentes_pred['pre-partido']}/"
          f"{r['n']} -> estado {estado}.")
    if pendientes:
        for p in pendientes:
            print(f"  PENDIENTE: {p['fecha']} {p['liga']} {p['home']} vs "
                  f"{p['away']} ({p['motivo']})")
    if estado == "parcial" and not args.permitir_parcial:
        print("SEMANA PARCIAL: no se escribe nada. Vuelve a correr el "
              "lunes cuando ESPN publique los finales, o usa "
              "--permitir-parcial para publicar el parcial.")
        return 2

    salida_path = args.salida or os.path.join(outdir, "historial.json")
    html_path = args.html or os.path.join(outdir, "historial.html")
    json.dump(salida, open(salida_path, "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print(f"Historial -> {salida_path}")
    open(html_path, "w", encoding="utf-8").write(
        fragmento_html(semana, fecha_calculo, r, rec, detalle, estado,
                       resumen_pre_partido(detalle), fuentes_pred))
    print(f"Fragmento -> {html_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
