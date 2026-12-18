#!/usr/bin/env python3
"""Genera data/resultados.json: recomendación pre-partido + acertó/falló
y Marcador (pre-partido vs en vivo) para las nuevas funcionalidades
(orden Luis 28 nov 00:19, JEFE.md f51ccc0 + caee893).

Lee los dos ev.json (semana-2 y entresemana) + vivo.json + el log en vivo
(data/live-log/*.jsonl, si existe). NO inventa nada:
- REGLA DE RECOMENDACIÓN (Luis, 28 nov 11:16, corregida 11:21): el pick
  con MÁS PROBABILIDAD entre los que tienen VALOR (EV ≥ +5%), buscando
  en TODOS los mercados (1X2, Más/Menos X.5, Spread, BTTS, AH, Doble,
  DNB, Total 1.5/3.5, Córners). Color del
  semáforo (base de Luis, regla v5, 28 nov 16:37 + 17:17 + 17:21 + 17:24,
  ejemplo PSV/Excelsior, Más 3.5 del Roma 92% @1.83, BTTS No del
  Sunderland–Tottenham 60.8% @1.96 y Visita de la Juve 25.4% @3.65
  EV −7.2%):
  VERDE = muy muy seguras y que pagan bien (prob ≥ 60% y momio ≥ 2.0);
  AMARILLO = conviene pero no llega a verde (EV ≥ 0 y prob ≥ 25% y
  momio < 8.0); ROJO = todo lo demás: EV < 0 (no conviene), prob < 25%
  o momio ≥ 8.0 (muy difíciles que pagan muy bien, como la Visita del
  Genoa @11.0). El color usa prob + momio + EV (EV = prob x momio − 1).
  Si ningún pick llega a EV +5%, la recomendación NO desaparece: es el
  pick de mayor EV disponible en ROJO marcado "No cumple la regla", y
  Luis decide si apuesta. El mejor valor (EV+ máximo) queda como señal
  aparte, con su color por riesgo/ganancia. ALTERNATIVA AMARILLA
  (Luis 11:33, corregida 11:35; regla v5 28 nov 16:37 + 17:17 + 17:21 +
  17:24): además se
  publica el pick arriesgado que vale la pena por lo que se gana: mayor
  EV entre los picks AMARILLOS (color amarillo según la regla v5),
  distinto de la recomendación y con EV ≥ +50% (el premio debe
  justificar el riesgo). En el Inter–Genoa la amarilla es el EMPATE
  (30.7% @5.5, EV +68.8%), no la Visita @9.0 (22.6%: rojo); la doble
  oportunidad a favor del Genoa sería otra amarilla, y desde el 1 dic
  2026 BSD ya trae su momio (doble oportunidad, DNB, totales 1.5/3.5
  y córners), así que ya entra en los picks.
- Sin resultado final publicado el acierto es null ("Pendiente").
- Sin snapshots en el log en vivo, la columna en vivo es "sin datos".

La predicción en vivo se deriva del ÚLTIMO snapshot del partido con el
mismo cálculo que partido.html (liveInvertirXG + liveCalc, gamma 0.25,
0.301 goles/TDA). Usa las probabilidades PUBLICADAS para invertir el xG
(no las ajustadas por XI oficial; la diferencia está topada por el ±12
del cap de Fuerza). Si no hay snapshot, no hay predicción en vivo.
"""

import json
import math
import os
import re
import sys
import unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MX = ZoneInfo("America/Mexico_City")

def _configs():
    """Rutas de los ev.json de la semana en curso (Luis, 29 nov 2026:
    el cambio de semana es automático; la semana ya no se hornea en
    el código). Lee scripts/config/semana-actual.json y deriva
    data/semana-N/ev.json + data/semana-N-entresemana/ev.json."""
    with open(os.path.join(ROOT, "scripts", "config",
                           "semana-actual.json"),
              encoding="utf-8") as f:
        semana = json.load(f)["semana"]
    return [
        (f"semana-{semana}", f"data/semana-{semana}/ev.json"),
        ("entresemana",
         f"data/semana-{semana}-entresemana/ev.json"),
    ]


CONFIGS = _configs()

# --- live math: port fiel de partido.html (livePois/liveP1x2/
# liveInvertirXG/liveCalc). Solo TDA predice goles (corr 0.632);
# la posesión NO se usa en ningún ajuste. ---
_FACT = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800,
         39916800, 479001600]
_GAMMA = 0.25
_GOL_TDA = 0.301


def _pois(k, lam):
    if lam <= 0:
        return 1.0 if k == 0 else 0.0
    return math.exp(-lam) * (lam ** k) / _FACT[k]


def _p1x2(xg_h, xg_a, gh, ga):
    p1 = px = p2 = 0.0
    for i in range(13):
        for j in range(13):
            p = _pois(i, xg_h) * _pois(j, xg_a)
            th, ta = gh + i, ga + j
            if th > ta:
                p1 += p
            elif th == ta:
                px += p
            else:
                p2 += p
    s = p1 + px + p2
    return {"p1": p1 / s * 100, "px": px / s * 100, "p2": p2 / s * 100}


def _p_over(xg_h, xg_a, gh, ga, linea):
    t = 0.0
    for i in range(13):
        for j in range(13):
            if gh + i + ga + j > linea:
                t += _pois(i, xg_h) * _pois(j, xg_a)
    return t * 100


def _invertir_xg(p1, px, p2):
    def err(lh, la):
        q = _p1x2(lh, la, 0, 0)
        return (q["p1"] - p1) ** 2 + (q["px"] - px) ** 2 + (q["p2"] - p2) ** 2

    best = [1.5, 1.5]
    be = 1e9
    lh = 0.1
    while lh <= 4.6 + 1e-9:
        la = 0.1
        while la <= 4.6 + 1e-9:
            e = err(lh, la)
            if e < be:
                be = e
                best = [lh, la]
            la += 0.1
        lh += 0.1
    st = 0.05
    while st >= 0.005 - 1e-12:
        improved = True
        while improved:
            improved = False
            for dh in (-1, 0, 1):
                for da in (-1, 0, 1):
                    if not dh and not da:
                        continue
                    nh, na = best[0] + dh * st, best[1] + da * st
                    if nh < 0.05 or na < 0.05:
                        continue
                    e2 = err(nh, na)
                    if e2 < be:
                        be = e2
                        best = [nh, na]
                        improved = True
        st /= 2
    return {"lh": best[0], "la": best[1]}


def _live_calc(xg, p_pre, minuto, gh, ga, tda_h, tda_a):
    """Devuelve {p1, px, p2} en vivo. xg = {lh, la} invertido de las
    probabilidades publicadas; p_pre = {p1, px, p2} publicadas."""
    if not xg or not p_pre:
        return None
    rem = max(0.0, (90 - minuto) / 90)
    eff = _GAMMA * _GOL_TDA * ((tda_h or 0) - (tda_a or 0)) * rem
    xg_h = max(0.0, xg["lh"] * rem + eff)
    xg_a = max(0.0, xg["la"] * rem - eff)
    base = _p1x2(xg["lh"], xg["la"], 0, 0)
    now = _p1x2(xg_h, xg_a, gh, ga)

    def rel(nw, bs, pub):
        if not (bs > 0.05):
            return pub
        return pub * (nw / bs)

    p1 = rel(now["p1"], base["p1"], p_pre["p1"])
    px = rel(now["px"], base["px"], p_pre["px"])
    p2 = rel(now["p2"], base["p2"], p_pre["p2"])
    s = p1 + px + p2
    if not (s > 0):
        return None
    return {"p1": p1 / s * 100, "px": px / s * 100, "p2": p2 / s * 100}


def _norm(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s.lower())


def _dict(valor):
    """Dict o {}: un dato ausente/nulo nunca debe tumbar la corrida
    (18 dic 2026: mercados.1X2.momios null rompió _prob_1x2)."""
    return valor if isinstance(valor, dict) else {}


def _num(valor):
    """Float o None si el dato falta o no es numérico."""
    if isinstance(valor, bool):
        return None
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def _prob_1x2(m):
    """Probabilidades 1X2 publicadas, como derivar1X2 en partido.html:
    prob = (ev + 1) / momio * 100. Sin mercados, sin 1X2 o con
    momios/ev nulos (partido sin momio) devuelve None: sin datos,
    nunca error."""
    x = _dict(_dict(m).get("1X2"))
    momios = _dict(x.get("momios"))
    evs = _dict(x.get("ev"))
    out = {}
    for clave, momio_clave, ev_clave in (("p1", "home", "1"),
                                         ("px", "draw", "X"),
                                         ("p2", "away", "2")):
        momio = _num(momios.get(momio_clave))
        ev = _num(evs.get(ev_clave))
        if momio and ev is not None:
            out[clave] = (ev + 1) / momio * 100
    return out if len(out) == 3 else None


def _linea_txt(linea):
    return ("%.1f" % float(linea)).rstrip("0").rstrip(".")


def _color_por_prob_ev(prob, momio=None):
    """Color del semáforo por la base de Luis (28 nov 2026, regla v5,
    ejemplo PSV/Excelsior + Más 3.5 del Roma 92% @1.83 + BTTS No del
    Sunderland–Tottenham 60.8% @1.96 + Visita de la Juve 25.4% @3.65
    EV −7.2%):
    - VERDE: muy muy seguras y que pagan bien: prob >= 60% Y momio >= 2.0.
    - AMARILLO: conviene pero no llega a verde: EV >= 0 Y prob >= 25% Y
      momio < 8.0 (y no es verde).
    - ROJO: todo lo demás: EV < 0 (no conviene, como la Visita de la
      Juve 25.4% @3.65 EV −7.2% o el PSV 80% @1.20 EV −4%), o
      prob < 25%, o momio >= 8.0 (muy difíciles que pagan muy bien,
      como la Visita del Genoa @11.0).
    El color usa prob + momio + EV (el EV se calcula de prob y momio:
    EV = prob/100 x momio − 1). El verde se evalúa primero. Misma regla
    que semaforo() en calcular_ev.py y evColor en partido.html;
    mantener las tres sincronizadas. prob en %, momio decimal. Sin prob
    o sin momio no hay color (None), como en semaforo()."""
    prob = _num(prob)
    momio = _num(momio)
    if momio is None or prob is None:
        return None
    if prob >= 60 and momio >= 2.0:
        return "verde"
    ev = prob / 100.0 * momio - 1.0
    if ev >= 0.0 and prob >= 25 and momio < 8.0:
        return "amarillo"
    return "rojo"


def _candidatos(p):
    """Todos los picks de todos los mercados con momio, EV y probabilidad
    del modelo. Nombres idénticos a calcular_ev.py (y a _evaluar_pick):
    1X2 Local/Empate/Visita; Total Más/Menos X.5; Spread local/visitante
    ±X.5; BTTS Sí/No (solo cuando BSD trae sus momios; si no, momios y
    EV son None y el pick no entra); AH local/visitante ±X.5 (solo cuando
    BSD trae su hándicap asiático; líneas .5, sin push). Doble 1X/12/X2
    y DNB local/visitante (derivados del 1X2 calibrado, momios BSD);
    Total 1.5/3.5 más/menos (Poisson de goles, momios BSD); Córners
    más/menos X.5 (Poisson de córners, momios BSD; su acierto no se
    evalúa con goles). Sin momio no hay EV: el pick no entra (nada
    inventado)."""
    mercados = _dict(_dict(p).get("mercados"))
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

    x12 = _dict(mercados.get("1X2"))
    if isinstance(x12.get("momios"), dict) and isinstance(x12.get("ev"), dict):
        for nombre, mk, ek in (("Local", "home", "1"),
                               ("Empate", "draw", "X"),
                               ("Visita", "away", "2")):
            momio = _num(x12["momios"].get(mk))
            evv = _num(x12["ev"].get(ek))
            prob = ((evv + 1) / momio * 100
                    if momio and evv is not None else None)
            agregar("1X2", nombre, momio, evv, prob)
    tot = _dict(mercados.get("total"))
    if isinstance(tot.get("momios"), dict) and isinstance(tot.get("ev"), dict):
        linea = _num(tot.get("linea"))
        p_over = _num(tot.get("p_over"))
        if linea is not None and p_over is not None:
            lt = _linea_txt(linea)
            agregar("Total", f"Más {lt}", tot["momios"].get("over"),
                    tot["ev"].get("mas"), p_over)
            agregar("Total", f"Menos {lt}", tot["momios"].get("under"),
                    tot["ev"].get("menos"), 100 - p_over)
    spr = _dict(mercados.get("spread"))
    if isinstance(spr.get("momios"), dict) and isinstance(spr.get("ev"), dict):
        pc = _num(spr.get("p_cubre_local"))
        hl = _num(spr["momios"].get("home_linea"))
        al = _num(spr["momios"].get("away_linea"))
        if pc is not None and hl is not None and al is not None:
            agregar("Spread", f"Spread local {hl:+.1f}",
                    spr["momios"].get("home"), spr["ev"].get("local"), pc)
            agregar("Spread", f"Spread visitante {al:+.1f}",
                    spr["momios"].get("away"), spr["ev"].get("visitante"),
                    100 - pc)
    btts = _dict(mercados.get("btts"))
    if isinstance(btts.get("momios"), dict) and isinstance(btts.get("ev"), dict):
        agregar("BTTS", "BTTS Sí", btts["momios"].get("si"),
                btts["ev"].get("si"), btts.get("p_btts"))
        agregar("BTTS", "BTTS No", btts["momios"].get("no"),
                btts["ev"].get("no"), btts.get("p_no_btts"))
    ah = _dict(mercados.get("asian_handicap"))
    if isinstance(ah.get("momios"), dict) and isinstance(ah.get("ev"), dict):
        la = _num(ah.get("linea"))
        pc_ah = _num(ah.get("p_cubre_local"))
        if la is not None and pc_ah is not None:
            agregar("AH", f"AH local {la:+.1f}",
                    ah["momios"].get("local"), ah["ev"].get("local"), pc_ah)
            agregar("AH", f"AH visitante {(-la):+.1f}",
                    ah["momios"].get("visitante"),
                    ah["ev"].get("visitante"), 100 - pc_ah)
    dob = _dict(mercados.get("double_chance"))
    if (isinstance(dob.get("momios"), dict)
            and isinstance(dob.get("ev"), dict)
            and isinstance(dob.get("prob"), dict)):
        for nombre, clave in (("Doble 1X", "1X"), ("Doble 12", "12"),
                              ("Doble X2", "X2")):
            agregar("Doble", nombre, dob["momios"].get(clave),
                    dob["ev"].get(clave), dob["prob"].get(clave))
    dnb = _dict(mercados.get("draw_no_bet"))
    if (isinstance(dnb.get("momios"), dict)
            and isinstance(dnb.get("ev"), dict)
            and isinstance(dnb.get("prob"), dict)):
        agregar("DNB", "DNB local", dnb["momios"].get("local"),
                dnb["ev"].get("local"), dnb["prob"].get("local"))
        agregar("DNB", "DNB visitante", dnb["momios"].get("visitante"),
                dnb["ev"].get("visitante"), dnb["prob"].get("visitante"))
    for clave_ou in ("over_under_15", "over_under_35"):
        ou = _dict(mercados.get(clave_ou))
        if isinstance(ou.get("momios"), dict) and isinstance(ou.get("ev"), dict):
            linea_ou = _num(ou.get("linea"))
            p_over_ou = _num(ou.get("p_over"))
            if linea_ou is not None and p_over_ou is not None:
                lt_ou = _linea_txt(linea_ou)
                nombre_ou = f"Total {lt_ou}"
                agregar(nombre_ou, f"{nombre_ou} más",
                        ou["momios"].get("over"), ou["ev"].get("mas"),
                        p_over_ou)
                agregar(nombre_ou, f"{nombre_ou} menos",
                        ou["momios"].get("under"), ou["ev"].get("menos"),
                        100 - p_over_ou)
    cor = _dict(mercados.get("total_corners"))
    if isinstance(cor.get("momios"), dict) and isinstance(cor.get("ev"), dict):
        linea_cor = _num(cor.get("linea"))
        p_over_cor = _num(cor.get("p_over"))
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
    """True si el pick acertó con el marcador final, False si falló,
    None si el formato no se reconoce (nunca se inventa un acierto)."""
    if gl is None or ga is None:
        return None
    if pick in ("Local", "Visita", "Empate"):
        real = "Local" if gl > ga else ("Visita" if ga > gl else "Empate")
        return pick == real
    m = re.match(r"^(Más|Menos)\s+(\d+[.,]\d+)$", pick or "")
    if m:
        linea = float(m.group(2).replace(",", "."))
        total = gl + ga
        return total > linea if m.group(1) == "Más" else total < linea
    m = re.match(r"^Spread\s+(local|visita|visitante)\s+([+-]?\d+[.,]\d+)$", pick or "")
    if m:
        linea = float(m.group(2).replace(",", "."))
        margen = (gl - ga) if m.group(1) == "local" else (ga - gl)
        return margen + linea > 0
    m = re.match(r"^AH\s+(local|visita|visitante)\s+([+-]?\d+[.,]\d+)$", pick or "")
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
    # Córners: no se evalúa con el marcador de goles (no hay córners
    # en los datos de resultado); nunca se inventa un acierto.
    if (pick or "").startswith("Córners "):
        return None
    return None


def _parse_minuto(txt):
    m = re.match(r"^\s*(\d+)", str(txt or ""))
    return int(m.group(1)) if m else None


def _leer_log_vivo(log_dir):
    """Último snapshot EN JUEGO por partido (clave: nombres normalizados).
    El log es append-only JSONL por fecha; si no existe, {}.

    M3 (3 dic 2026): el log ahora trae dos clases de snapshot que NO
    deben usarse para la columna en vivo mostrada:
      - cierre=true: snapshot final (FT). Una "prediccion" calculada
        en el 90' con el marcador final ya conocido no es una
        prediccion: inflaria el acierto en vivo a ~100%. Los cierres
        son para calibrar (punto final), no para mostrar.
      - stats_de != "summary": snapshot sin stats frescas (minuto +
        marcador con nulls, o stats heredadas de una corrida anterior
        porque el summary fallo). Si el ultimo snapshot no trae TDA
        fresco, se usa el ultimo anterior que si lo traiga; solo si
        no hay ninguno con stats se usa el ultimo tal cual.
    Sin este parche, los 28 partidos rescatados por backfill_cierre.py
    y todos los cierres futuros aparecerian con prediccion en vivo
    calculada a posteriori."""
    ultimo = {}
    ultimo_con_stats = {}
    if not os.path.isdir(log_dir):
        return ultimo
    for nombre in sorted(os.listdir(log_dir)):
        if not nombre.endswith(".jsonl"):
            continue
        try:
            with open(os.path.join(log_dir, nombre), encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    try:
                        s = json.loads(linea)
                    except json.JSONDecodeError:
                        continue
                    if not isinstance(s, dict):
                        continue
                    if s.get("cierre"):
                        continue
                    clave = (_norm(s.get("home")), _norm(s.get("away")))
                    if not all(clave):
                        continue
                    cuando = s.get("cuando") or ""
                    if not isinstance(cuando, str):
                        cuando = str(cuando)
                    if clave not in ultimo or cuando >= ultimo[clave].get("cuando", ""):
                        ultimo[clave] = s
                    # Snapshot usable para la prediccion: con TDA de
                    # ambos lados. Los v1 (sin stats_completas) se
                    # aceptan si traen tda no nulo en ambos lados.
                    tda = s.get("tda")
                    if not isinstance(tda, list) or len(tda) < 2:
                        tda = [None, None]
                    con_stats = (s.get("stats_completas") is True or
                                 (tda[0] is not None and tda[1] is not None))
                    if con_stats and (clave not in ultimo_con_stats or
                                      cuando >= ultimo_con_stats[clave].get("cuando", "")):
                        ultimo_con_stats[clave] = s
        except OSError:
            continue
    for clave, s in ultimo_con_stats.items():
        ultimo[clave] = s
    return ultimo


def main():
    vivo_path = os.path.join(ROOT, "data", "vivo.json")
    with open(vivo_path, encoding="utf-8") as f:
        vivo = _dict(json.load(f))
    por_nombre = {}
    partidos_vivo = vivo.get("partidos")
    for p in partidos_vivo if isinstance(partidos_vivo, list) else []:
        if not isinstance(p, dict):
            continue
        por_nombre[(_norm(p.get("home")), _norm(p.get("away")))] = p

    log = _leer_log_vivo(os.path.join(ROOT, "data", "live-log"))

    partidos = []
    for config, rel in CONFIGS:
        # 29 nov 2026: el ev entre semana puede no existir todavía en
        # la primera corrida de la semana nueva (el workflow corre el
        # fin de semana antes que el entre semana): se salta, no se
        # rompe la corrida. Sin el ev de fin de semana no hay nada
        # que publicar: falla fuerte.
        try:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                ev = _dict(json.load(f))
        except (OSError, ValueError):
            if config == "entresemana":
                print(f"Sin {rel} (todavía no generado): se sigue "
                      "solo con el fin de semana.")
                continue
            raise
        partidos_ev = ev.get("partidos")
        for p in partidos_ev if isinstance(partidos_ev, list) else []:
            if not isinstance(p, dict):
                continue
            home, away = p.get("home"), p.get("away")
            clave = (_norm(home), _norm(away))
            v = por_nombre.get(clave, {})
            estado = v.get("estado") or p.get("estado_partido") or "pre"
            gl = v.get("marcador_local")
            ga = v.get("marcador_visita")
            if gl is None and isinstance(p.get("marcador"), dict):
                gl = p["marcador"].get("local")
                ga = p["marcador"].get("visita")
            final = estado == "post" and gl is not None and ga is not None

            # REGLA FINAL (Luis 11:16 + 11:20 + 11:21; color por la base
            # de Luis, regla v5 28 nov 16:37 + 17:17 + 17:21 + 17:24,
            # ejemplo PSV/Excelsior, Más 3.5 del Roma 92% @1.83, BTTS No
            # del Sunderland–Tottenham 60.8% @1.96 y Visita de la Juve
            # 25.4% @3.65 EV −7.2%): la recomendación es el pick con MÁS
            # PROBABILIDAD entre los que tienen VALOR (EV ≥ +5%), en TODOS
            # los mercados. Color: VERDE muy muy seguras y que pagan bien
            # (prob ≥ 60% y momio ≥ 2.0); AMARILLO conviene pero no llega
            # a verde (EV ≥ 0 y prob ≥ 25% y momio < 8.0); ROJO todo lo
            # demás (EV < 0, prob < 25% o momio ≥ 8.0). El color usa prob
            # + momio + EV. Si ningún pick llega a +5%, la recomendación
            # NO desaparece: es el pick de mayor EV disponible, con su
            # color según la regla v5 y marcado "No cumple la regla". El
            # mejor valor (EV+ máximo) queda como señal aparte, con su
            # color.
            picks = _candidatos(p)
            if not picks and p.get("mejor_pick") and p.get("mejor_ev") is not None \
                    and p.get("mejor_decimal") is not None \
                    and p.get("mejor_prob") is not None:
                # Respaldo: ev.json viejo sin mercados (no debería pasar).
                picks = [{"mercado": "1X2", "pick": p["mejor_pick"],
                          "momio": p["mejor_decimal"],
                          "ev": p["mejor_ev"], "prob": p["mejor_prob"]}]
            con_valor = [c for c in picks if c["ev"] >= 0.05]
            mejor_valor = (max(picks, key=lambda c: c["ev"])
                           if picks else None)
            if con_valor:
                elegido = max(con_valor, key=lambda c: c["prob"])
                color = _color_por_prob_ev(elegido["prob"],
                                           elegido["momio"])
                cumple = True
            elif picks:
                elegido = max(picks, key=lambda c: c["ev"])
                # Sin pick con EV >= +5%: el de mayor EV, con su color
                # según la regla v5 (amarillo si EV >= 0, rojo si EV < 0)
                # y marcado "No cumple la regla" (cumple = False).
                color = _color_por_prob_ev(elegido["prob"],
                                           elegido["momio"])
                cumple = False
            else:
                elegido = None
            if elegido is not None:
                # ALTERNATIVA AMARILLA (Luis 11:33, corregida 11:35 y
                # 11:37; regla v5 28 nov 16:37 + 17:17 + 17:21 + 17:24):
                # el pick arriesgado que vale la pena por lo que se gana:
                # mayor EV entre los picks AMARILLOS (color amarillo según
                # la regla v5),
                # distinto de la recomendación y con EV >= +50%.
                alternativa = None
                amarillos = [c for c in picks
                             if _color_por_prob_ev(c["prob"],
                                                   c["momio"]) == "amarillo"]
                if amarillos:
                    alt = max(amarillos, key=lambda c: c["ev"])
                    if alt["pick"] != elegido["pick"] and alt["ev"] >= 0.50:
                        alternativa = {
                            "pick": alt["pick"],
                            "mercado": alt["mercado"],
                            "momio": alt["momio"],
                            "prob": round(alt["prob"], 1),
                            "ev": alt["ev"],
                        }
                # MEJOR VERDE (E1, 28 nov 2026; ejemplo del jefe:
                # Hamburg/empate): de los picks verdes (prob >= 60% y
                # momio >= 2.0, regla v5), el de mayor EV. Es la pierna
                # que usa el parlay del día: el combinado quiere el mayor
                # EV entre picks equilibrados, no el EV máximo sin más
                # (que era un rojo como el Local @8.00 del Hamburg).
                verdes = [c for c in picks
                          if _color_por_prob_ev(c["prob"],
                                                c["momio"]) == "verde"]
                mejor_verde = (max(verdes, key=lambda c: c["ev"])
                               if verdes else None)
                recomendacion = {
                    "pick": elegido["pick"],
                    "mercado": elegido["mercado"],
                    "momio": elegido["momio"],
                    "prob": round(elegido["prob"], 1),
                    "ev": elegido["ev"],
                    "color": color,
                    "semaforo": color,
                    "cumple_regla": cumple,
                    "alternativa_amarilla": alternativa,
                    "mejor_valor": ({
                        "pick": mejor_valor["pick"],
                        "mercado": mejor_valor["mercado"],
                        "momio": mejor_valor["momio"],
                        "prob": round(mejor_valor["prob"], 1),
                        "ev": mejor_valor["ev"],
                        "color": _color_por_prob_ev(mejor_valor["prob"],
                                                     mejor_valor["momio"]),
                    } if mejor_valor is not None else None),
                    "mejor_verde": ({
                        "pick": mejor_verde["pick"],
                        "mercado": mejor_verde["mercado"],
                        "momio": mejor_verde["momio"],
                        "prob": round(mejor_verde["prob"], 1),
                        "ev": mejor_verde["ev"],
                        "color": "verde",
                    } if mejor_verde is not None else None),
                }
            else:
                recomendacion = None

            acierto = None
            if recomendacion is not None and final:
                acierto = _evaluar_pick(recomendacion["pick"], gl, ga)

            # Columna en vivo: último snapshot del log, si existe.
            snap = log.get(clave)
            vivo_info = {"tiene_datos": False, "motivo": "sin snapshots en data/live-log",
                         "ultimo_snapshot": None, "prediccion": None,
                         "acierto": None}
            if snap is not None:
                minuto = _parse_minuto(snap.get("minuto"))
                tda = snap.get("tda")
                if not isinstance(tda, list) or len(tda) < 2:
                    tda = [None, None]
                marc = snap.get("marcador")
                if not isinstance(marc, list) or len(marc) < 2:
                    marc = [None, None]
                probs = _prob_1x2(p.get("mercados"))
                pred = None
                if minuto is not None and marc[0] is not None and probs:
                    xg = _invertir_xg(probs["p1"], probs["px"], probs["p2"])
                    live = _live_calc(xg, probs, minuto, marc[0], marc[1],
                                      tda[0], tda[1])
                    if live:
                        fav = max(live, key=live.get)
                        pred = {
                            "favorito": {"p1": "Local", "px": "Empate",
                                        "p2": "Visita"}[fav],
                            "p1": round(live["p1"], 1),
                            "px": round(live["px"], 1),
                            "p2": round(live["p2"], 1),
                        }
                vivo_info = {
                    "tiene_datos": True,
                    "motivo": None,
                    "ultimo_snapshot": {
                        "cuando": snap.get("cuando"),
                        "minuto": snap.get("minuto"),
                        "marcador": marc,
                        "tda": tda,
                        "rojas": snap.get("rojas", []),
                    },
                    "prediccion": pred,
                    "acierto": None,
                }
                if pred is not None and final:
                    real = ("Local" if gl > ga else
                            "Visita" if ga > gl else "Empate")
                    vivo_info["acierto"] = pred["favorito"] == real

            partidos.append({
                "config": config,
                "fecha": p.get("fecha"),
                "liga": p.get("liga"),
                "home": home,
                "away": away,
                "estado": estado,
                "marcador": ({"local": gl, "visita": ga}
                             if gl is not None and ga is not None else None),
                "recomendacion": recomendacion,
                "acierto": acierto,
                "acierto_texto": ("Acertó" if acierto is True else
                                  "Falló" if acierto is False else
                                  "Sin recomendación"
                                  if recomendacion is None else
                                  "Pendiente"),
                "vivo": vivo_info,
            })

    def resumen(columna):
        con = [p for p in partidos
               if (p["acierto"] if columna == "pre" else p["vivo"]["acierto"])
               is not None]
        ac = sum(1 for p in con
                 if (p["acierto"] if columna == "pre"
                     else p["vivo"]["acierto"]))
        sin_datos = (0 if columna == "pre" else
                     sum(1 for p in partidos
                         if p["estado"] == "post"
                         and not p["vivo"]["tiene_datos"]))
        return {
            "con_resultado": len(con),
            "aciertos": ac,
            "fallos": len(con) - ac,
            "pct_acierto": (round(ac / len(con) * 100, 1)
                            if con else None),
            "sin_datos": sin_datos,
        }

    salida = {
        "fecha_calculo": datetime.now(MX).strftime("%Y-%m-%d"),
        "generado_en_mx": datetime.now(MX).isoformat(timespec="seconds"),
        "nota": ("Recomendación: el pick con más probabilidad entre los "
                 "de EV ≥ +5% en todos los mercados; color por la base de "
                 "Luis (regla v5): verde (prob ≥ 60% y momio ≥ 2.0), "
                 "amarillo (EV ≥ 0 y prob ≥ 25% y momio < 8.0) o "
                 "rojo (todo lo demás: EV < 0, prob < 25% o momio ≥ 8.0). "
                 "Alternativa amarilla: mayor EV entre los picks "
                 "amarillos, distinto de la recomendación y con EV ≥ "
                 "+50%. La columna en vivo usa el último snapshot del log "
                 "(data/live-log); sin snapshots es 'sin datos', nunca "
                 "inventada. La predicción en vivo invierte el xG de las "
                 "probabilidades publicadas (no las ajustadas por XI)."),
        "partidos": partidos,
        "resumen": {
            "pre_partido": resumen("pre"),
            "en_vivo": resumen("vivo"),
        },
    }
    out_path = os.path.join(ROOT, "data", "resultados.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
    r = salida["resumen"]
    print(f"resultados.json: {len(partidos)} partidos | "
          f"pre-partido {r['pre_partido']['aciertos']}/"
          f"{r['pre_partido']['con_resultado']} "
          f"({r['pre_partido']['pct_acierto']}%) | "
          f"en vivo {r['en_vivo']['aciertos']}/"
          f"{r['en_vivo']['con_resultado']} "
          f"({r['en_vivo']['pct_acierto']}%), "
          f"sin datos: {r['en_vivo']['sin_datos']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
