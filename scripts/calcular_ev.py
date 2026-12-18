"""Calcula el valor esperado (EV) de una semana (Football AI Agenda).

Lee data/semana-N/raw/poisson_result.json (xG y probabilidades Poisson)
y data/semana-N/raw/momios.json (momios de ESPN, ver
recolectar_momios.py), y escribe:
  - data/semana-N/raw/ev_result.json (detalle por mercado)
  - data/semana-N/ev.json (compacto, para integrar en la pagina)
  - data/semana-N/tabla-momios-semana-N.md (tabla legible)

EV = probabilidad x momio decimal - 1, por mercado.

Reglas (orden del jefe, 22 nov 2026):
  - El P(over) se calcula para LA LINEA PUBLICADA (2.5 o 3.5) desde los
    xG con la distribucion completa (p_over en poisson_core.py). NO se
    usa el P(+2.5) con momios de linea 3.5.
  - El spread usa p_spread_cover (distribucion completa). P(visitante
    cubre) = 1 - P(local cubre).
  - Semaforo por mejor pick (base de Luis, regla v5, 28 nov 2026):
    verde prob >= 60% y momio >= 2.0; amarillo EV >= 0 y prob >= 25%
    y momio < 8.0 (conviene pero no llega a verde, como el BTTS No del
    Sunderland–Tottenham 60.8% @1.96); rojo todo lo demás: EV < 0
    (como la Visita de la Juve 25.4% @3.65 EV −7.2%), prob < 25% o
    momio >= 8.0. El color usa prob + momio + EV (EV = prob x momio − 1).
  - Mejor pick = el mercado con mayor EV de la tarjeta.
  - Si un partido no tiene momio ("pendiente"), NO se le inventa EV:
    queda pendiente, sin semaforo.
  - BTTS (orden del jefe, 24 nov 2026): probabilidad Poisson completa
    (match_probs en poisson_core.py, grid 0-20) para TODOS los partidos,
    con momio o sin el, en mercados['btts'] con p_btts y p_no_btts.
    ESPN/DraftKings no trae momio de BTTS en esta fuente (verificado en
    los scoreboards crudos: solo moneyline, total y pointSpread), asi
    que momios y EV quedan en None y el BTTS no entra al mejor pick.
  Con momio BSD (llave 'bsd' en momios.json con btts {yes, no} decimales,
  consenso BSD), los momios y el EV si se llenan: ev.si = p_btts x momio_si - 1
  y ev.no = p_no_btts x momio_no - 1; sin esa llave, quedan en None.
  Hándicap asiático BSD (E1, 28 nov 2026; ejemplo del jefe: Hamburg/empate):
  con la llave 'bsd' en momios.json con asian_handicap {line, home, away}
  (consenso BSD), se publica mercados['asian_handicap'] con la probabilidad
  de cubrir (p_spread_cover, la línea es del local; las líneas son .5, sin
  push) y el EV por lado; el AH sí entra al mejor pick.
  Calibración (E1, 28 nov 2026; diseño en
  ~/workspace/e1-calibracion/CALIBRACION-2026-11-28.md): el modelo Poisson
  es muy sobreconfiado — en 61 partidos terminados (semana 1 + 2) dice
  78.9% de probabilidad media en su recomendación y acierta 37.8%; Brier
  1X2 0.783. Las probabilidades se encogen hacia las tasas base reales
  (ALFA_CAL = 0.35 de modelo + 0.65 de tasa base) antes de calcular el EV:
  1X2 hacia (42.6, 31.1, 26.2), Más 2.5 hacia 58.3%, BTTS hacia 55.7%,
  spread local hacia 38.6% y AH local hacia 36.4%. El total solo se calibra
  con línea 2.5 (la base medida); otras líneas quedan crudas. La
  probabilidad cruda se guarda en prob_cruda para diagnóstico y reajuste.
  Brier con calibración (validación cruzada entre semanas): 1X2 0.657,
  binarios 0.24-0.27. Reajustar ALFA y las bases cada semana con los
  partidos nuevos; no fijarlas para siempre.

Mercados nuevos (E2, 1 dic 2026; Tarea 1 del jefe): doble oportunidad, draw no bet, totales 1.5/3.5 y total de córners, todos con momio BSD y todos candidatos al mejor pick (mismo patrón que el AH). Doble oportunidad: probabilidades derivadas EXACTAMENTE del 1X2 calibrado (1X = 100 - p2, 12 = 100 - pX, X2 = 100 - p1); nada de Poisson directo. Draw no bet: p1/(p1+p2) y p2/(p1+p2) desde el 1X2 calibrado. Totales 1.5 y 3.5: mismo Poisson de goles (p_over); crudos, porque solo la línea 2.5 se calibra. Total de córners: Poisson de córners con los córners de los últimos 5 partidos terminados de cada equipo (estadisticas.json de semanas anteriores) y la base medida; λ = (suma últimos 5 + 2·base) / (n + 2), y λ = base sin historial. La base es la media global de córners por equipo por partido (98 partidos con datos, 996 córners, 5.08 a 1 dic 2026) y se recalcula en cada corrida. λ_local, λ_visita, λ_total, n y base se publican en el mercado para auditoría. Los 4 mercados solo se publican en partidos no terminados con momio BSD; sin momio no hay EV.
  Derivación sin BSD (E1, 3 dic 2026, D3): la PROBABILIDAD de doble oportunidad y de DNB se publica para TODOS los partidos no terminados con Poisson, aunque no haya momio BSD (verificado en semana 3: las fórmulas reproducen EXACTAS las 83 doble y 57 DNB publicadas con BSD). Con momio BSD completo, prob + momios + EV como antes; sin él, solo la probabilidad, con 'momios': None y 'ev': None — el mismo patrón que el 1X2/total sin momio, y a propósito NO un dict de Nones (ver la trampa en el bloque de doble oportunidad: los candidatos comprueban isinstance(ev, dict) y un dict con None rompería max() y el '%g' de la línea de córners). Sin momio no hay EV ni semáforo para estos mercados y no entran al mejor pick. Córners sin línea BSD: no hay p_over ni EV — la línea la publica el proveedor y varía por partido (semana 3: 9.5 en 75, 8.5 en 3, 10.5 en 2; ESPN/DraftKings no trae momio de córners) — así que se publican solo las λ (local/visita/total, n y base) como dato informativo, con 'solo_lambda': True, para que la página pueda mostrar los córners esperados sin inventar línea ni momio. Nombres de pick idénticos en generar_resultados.py (_candidatos/_evaluar_pick) y en partido.html.

Uso:
    python3 scripts/calcular_ev.py --config scripts/config/semana-2.json
"""

import argparse
import glob
import json
import math
import os
import re
import sys
import unicodedata
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poisson_core import p_over, p_spread_cover  # noqa: E402
from rutas_seguras import validar_rutas_args, semana_valida  # noqa: E402


def semaforo(prob_pct, momio=None):
    """Color por la base de Luis (28 nov 2026, regla v5, ejemplo
    PSV/Excelsior + Más 3.5 del Roma 92% @1.83 + BTTS No del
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
    que _color_por_prob_ev en generar_resultados.py y evColor en
    partido.html; mantener las tres sincronizadas."""
    if not isinstance(prob_pct, (int, float)) \
            or not isinstance(momio, (int, float)):
        return None
    if prob_pct >= 60.0 and momio >= 2.0:
        return 'verde'
    ev = prob_pct / 100.0 * momio - 1.0
    if ev >= 0.0 and prob_pct >= 25.0 and momio < 8.0:
        return 'amarillo'
    return 'rojo'


def _dict(valor):
    """Dict o {}: un dato ausente/nulo nunca debe tumbar la corrida."""
    return valor if isinstance(valor, dict) else {}


def _decimal(valor):
    """Float o None si el momio falta o no es numérico."""
    if isinstance(valor, bool):
        return None
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def ev(prob_pct, decimal):
    prob_pct = _decimal(prob_pct)
    decimal = _decimal(decimal)
    if prob_pct is None or decimal is None:
        return None
    return prob_pct / 100.0 * decimal - 1


# ---- Calibración (E1, 28 nov 2026) ----
# El modelo Poisson es sobreconfiado: encoger cada probabilidad hacia su
# tasa base real antes de calcular el EV. ALFA_CAL = peso del modelo.
ALFA_CAL = 0.35
BASE_1X2 = (42.6, 31.1, 26.2)  # local, empate, visita (61 partidos)
BASE_OVER25 = 58.3
BASE_BTTS = 55.7
BASE_SPREAD = 38.6  # cubre el local, promedio global de líneas (n=44)
BASE_AH = 36.4  # cubre el local, promedio global de líneas (n=44)


def cal(prob_pct, base_pct):
    """Encoge una probabilidad (%) hacia su tasa base (%)."""
    if prob_pct is None:
        return None
    return ALFA_CAL * prob_pct + (1 - ALFA_CAL) * base_pct


def cal_1x2(p1, px, p2):
    """Encoge el triplete 1X2 hacia BASE_1X2 y renormaliza a 100."""
    q = [cal(p1, BASE_1X2[0]), cal(px, BASE_1X2[1]), cal(p2, BASE_1X2[2])]
    s = sum(q)
    return [x / s * 100 for x in q]



# ---- Valor de plantilla (regresión M1, 16 dic 2026, aprobado por Luis) ----
# Peso medido por regresión sobre 347 partidos terminados (semanas 1-4,
# predicción pre-partido): beta=0.28 sobre log(valor_local/valor_visita),
# IC95 bootstrap [0.16, 0.45]. Fuera de muestra (entrena S1-3, prueba S4):
# log-loss 1.0622 -> 1.0197, Brier 0.6392 -> 0.6090, acierto favorito
# 47.1% -> 50.4%. DELTA_CLARO no se cablea: con beta incluido no mejoró
# fuera de muestra (1.0236). Valores: data/valores-plantilla.json
# (Transfermarkt, pulls 29-30 nov 2026). Sin match de ambos equipos no
# se ajusta nada: nada inventado.
BETA_VALOR = 0.28
LIGA_VALOR = {"Premier League": "eng.1", "LaLiga": "esp.1",
              "Bundesliga": "ger.1", "Serie A": "ita.1", "Ligue 1": "fra.1",
              "Eredivisie": "ned.1", "Turkish Super Lig": "tur.1",
              "Liga MX": "mex.1", "MLS": "usa.1",
              "Champions League": "uefa.champions",
              "Europa League": "uefa.europa", "Brazilian Serie A": "bra.1",
              "Argentine Liga Profesional de Fútbol": "arg.1",
              "Colombian Primera A": "col.1",
              "Portuguese Primeira Liga": "por.1",
              "Danish Superliga": "den.1", "Greek Super League": "gre.1"}
_GENERIC_VALOR = {"fc", "cf", "cd", "ac", "as", "rc", "sc", "club",
                  "deportivo", "afc", "sv", "vfb", "borussia", "cfc", "ssc",
                  "ss", "ca", "ud", "acf", "us", "rsc", "sl", "sk", "scu",
                  "kv", "fsv", "tc", "de", "sco", "ogc", "aj", "estac",
                  "rcd", "bc", "gnk", "nk", "fk", "jk", "tsg", "calcio",
                  "saint"}
_ALIASES_VALOR = {"lafc": "los angeles fc", "pumas unam": "unam pumas",
                  "internazionale": "inter milan", "hamburg": "hamburger",
                  "cologne": "koln", "deportivo": "a coruna",
                  "ferencvaros": "ferencvarosi",
                  "rb salzburg": "red bull salzburg",
                  "erzurum bb": "erzurumspor",
                  "sparta prague": "sparta praha"}


def _norm_valor(s):
    s = (s or "").replace("ø", "o").replace("Ø", "o").replace("æ", "ae") \
        .replace("Æ", "ae").replace("đ", "d").replace("ł", "l").replace("'", "")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = s.replace("ß", "ss")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " ".join(t for t in s.split()
                    if t not in _GENERIC_VALOR and not t.isdigit())


def cargar_valores_plantilla(raiz_repo):
    """data/valores-plantilla.json -> {liga: {nombre_norm: valor_eur}}."""
    ruta = os.path.join(raiz_repo, "data", "valores-plantilla.json")
    if not os.path.exists(ruta):
        return {}
    v = _dict(json.load(open(ruta)))
    by_liga = defaultdict(dict)
    for c in _dict(v.get("clubes")).values():
        if not isinstance(c, dict):
            continue
        for lg in c.get("ligas") or []:
            if c.get("nombre") and c.get("valor_eur") is not None:
                by_liga[lg][_norm_valor(c["nombre"])] = c["valor_eur"]
    return by_liga


def _match_valor(team, liga, by_liga):
    cands = by_liga.get(liga, {})
    if not cands:
        return None
    key = _norm_valor(team)
    raw = re.sub(r"[^a-z0-9]+", " ", (team or "").lower()).strip()
    key = _ALIASES_VALOR.get(raw, _ALIASES_VALOR.get(key, key))
    if key in cands:
        return cands[key]
    kt = set(key.split())
    best = None
    for nk, val in cands.items():
        nt = set(nk.split())
        inter = len(kt & nt)
        if not inter:
            continue
        score = inter / min(len(kt), len(nt))
        cand = (score, inter, -len(nt), val)
        if best is None or cand[:3] > best[:3]:
            best = cand
    return best[3] if best and best[0] >= 0.8 else None


def ajuste_valor(p1c, pxc, p2c, home, away, liga_nombre, by_liga):
    """Aplica beta*log-ratio al 1X2 calibrado. Devuelve (p1,px,p2,logratio)
    con logratio None si falta algún valor (sin ajuste)."""
    liga = LIGA_VALOR.get(liga_nombre)
    vh = _match_valor(home, liga, by_liga) if liga else None
    va = _match_valor(away, liga, by_liga) if liga else None
    if not vh or not va:
        return p1c, pxc, p2c, None
    lr = math.log(vh / va)
    q = [p1c * math.exp(BETA_VALOR * lr), pxc,
         p2c * math.exp(-BETA_VALOR * lr)]
    s = sum(q)
    return q[0] / s * 100, q[1] / s * 100, q[2] / s * 100, lr


def fmt_pct(valor):
    if valor is None:
        return '—'
    return f"{valor * 100:+.1f}%"


def fmt_dec(valor):
    if valor is None:
        return '—'
    return f"{valor:.2f}"


def cargar_corners_por_equipo(raiz_repo, excluir_dir):
    """Córners por equipo desde estadisticas.json de semanas anteriores.

    Lee data/*/estadisticas.json (todas las semanas menos la actual,
    excluir_dir) en orden cronológico (fecha_calculo del archivo y
    orden dentro del archivo) y devuelve (por_equipo, base):
    por_equipo: {nombre: [córners a favor en cada partido terminado,
    en orden cronológico]}; base: media global de córners por equipo
    por partido. Un partido sin el dato de córners no aporta a ese
    equipo ni a la base: nada inventado.
    """
    archivos = []
    for ruta in sorted(glob.glob(os.path.join(
            raiz_repo, 'data', '*', 'estadisticas.json'))):
        if os.path.abspath(os.path.dirname(ruta)) == os.path.abspath(
                excluir_dir):
            continue
        try:
            datos = json.load(open(ruta))
        except (OSError, ValueError):
            continue
        datos = _dict(datos)
        archivos.append((str(datos.get('fecha_calculo') or ''), ruta, datos))
    archivos.sort(key=lambda t: (t[0], t[1]))
    por_equipo = {}
    total = 0
    n_partidos = 0
    for _fecha, _ruta, datos in archivos:
        partidos_est = datos.get('partidos')
        for partido in partidos_est if isinstance(partidos_est, list) else []:
            if not isinstance(partido, dict):
                continue
            corners = None
            estadisticas = partido.get('estadisticas')
            for est in estadisticas if isinstance(estadisticas, list) else []:
                if not isinstance(est, dict):
                    continue
                if est.get('clave') == 'corners':
                    corners = est
                    break
            if corners is None:
                continue
            loc = corners.get('local')
            vis = corners.get('visita')
            if not isinstance(loc, (int, float)):
                continue
            if not isinstance(vis, (int, float)):
                continue
            for lado, equipo in (('local', partido.get('local')),
                                 ('visita', partido.get('visita'))):
                if equipo:
                    por_equipo.setdefault(equipo, []).append(
                        float(corners[lado]))
            total += loc + vis
            n_partidos += 1
    base = total / (2 * n_partidos) if n_partidos else 5.0
    return por_equipo, base


def lambda_corners(historial, base, ultimos=5):
    """λ de córners de un equipo: media de sus últimos 5 partidos
    contraída hacia la base (2 partidos ficticios con la base).
    Sin historial, λ = base."""
    ult = historial[-ultimos:] if historial else []
    n = len(ult)
    return (sum(ult) + 2 * base) / (n + 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    validar_rutas_args(args)

    cfg = json.load(open(args.config))
    semana = semana_valida(cfg['semana'])
    outdir = args.out or f"data/semana-{semana}"
    rawdir = os.path.join(outdir, 'raw')

    res = _dict(json.load(open(os.path.join(rawdir, 'poisson_result.json'))))
    momios = _dict(json.load(open(os.path.join(rawdir, 'momios.json'))))
    matches_res = res.get('matches')
    xg_por_partido = {(r.get('home'), r.get('away')): r
                      for r in matches_res if isinstance(r, dict)} \
        if isinstance(matches_res, list) else {}
    # Córners: historial por equipo de semanas anteriores (E2, 1 dic
    # 2026; ver cargar_corners_por_equipo). Se carga una sola vez.
    raiz_repo = os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))
    corners_por_equipo, base_corners = cargar_corners_por_equipo(
        raiz_repo, os.path.join(raiz_repo, 'data', f'semana-{semana}'))
    valores_plantilla = cargar_valores_plantilla(raiz_repo)
    DIAS = {'2026-11-24': '11/24 nov', '2026-11-25': '11/25 nov',
            '2026-11-26': '11/26 nov', '2026-11-27': '11/27 nov',
            '2026-11-28': '11/28 nov',
            '2026-11-29': '11/29 nov', '2026-12-04': '12/04 dic',
            '2026-12-05': '12/05 dic', '2026-12-06': '12/06 dic'}

    filas = []
    partidos_momios = momios.get('partidos')
    for m in partidos_momios if isinstance(partidos_momios, list) else []:
        if not isinstance(m, dict) or not m.get('home') or not m.get('away'):
            print('AVISO: partido sin home/away en momios.json; se omite.')
            continue
        home, away = m['home'], m['away']
        if (home, away) not in xg_por_partido:
            # Partido excluido del Poisson (E2, 2 dic 2026; TBD sin
            # ultimos 5): sin probabilidades, sin EV; queda pendiente
            # sin inventar nada.
            fila = {'fecha': m.get('fecha'), 'fecha_txt': DIAS.get(m.get('fecha'), m.get('fecha')),
                'hora': (m.get('fecha_cst') or '')[11:], 'liga': m.get('liga_nombre'),
                'home': home, 'away': away, 'proveedor': m.get('proveedor'),
                'estado': m.get('estado'),
                'estado_partido': m.get('estado_partido', 'pre'),
                'marcador': m.get('marcador'),
                'prob_cruda': None,
                'mejor_pick': None, 'mejor_ev': None,
                'mejor_decimal': None, 'mejor_prob': None,
                'semaforo': None, 'mercados': {}}
            filas.append(fila)
            print(f"PENDIENTE {home} vs {away}: sin Poisson, sin EV.")
            continue
        r = xg_por_partido[(home, away)]
        if any(_decimal(r.get(k)) is None for k in
               ('p1', 'px', 'p2', 'btts', 'over25', 'xgh', 'xga')):
            # Poisson incompleto (dato nulo): pendiente, sin inventar.
            fila = {'fecha': m.get('fecha'),
                'fecha_txt': DIAS.get(m.get('fecha'), m.get('fecha')),
                'hora': (m.get('fecha_cst') or '')[11:],
                'liga': m.get('liga_nombre'),
                'home': home, 'away': away, 'proveedor': m.get('proveedor'),
                'estado': m.get('estado'),
                'estado_partido': m.get('estado_partido', 'pre'),
                'marcador': m.get('marcador'),
                'prob_cruda': None,
                'mejor_pick': None, 'mejor_ev': None,
                'mejor_decimal': None, 'mejor_prob': None,
                'semaforo': None, 'mercados': {}}
            filas.append(fila)
            print(f"PENDIENTE {home} vs {away}: Poisson sin datos, sin EV.")
            continue
        # Probabilidades CALIBRADAS (ver docstring): se usan en todos los
        # mercados y en el EV; la cruda queda en prob_cruda para diagnóstico.
        p1c, pxc, p2c = cal_1x2(r['p1'], r['px'], r['p2'])
        p1c, pxc, p2c, logratio_valor = ajuste_valor(
            p1c, pxc, p2c, home, away, m.get('liga_nombre'), valores_plantilla)
        bttsc = cal(r['btts'], BASE_BTTS)
        over25c = cal(r['over25'], BASE_OVER25)
        fila = {'fecha': m.get('fecha'), 'fecha_txt': DIAS.get(m.get('fecha'), m.get('fecha')),
                'hora': (m.get('fecha_cst') or '')[11:], 'liga': m.get('liga_nombre'),
                'home': home, 'away': away, 'proveedor': m.get('proveedor'),
                'estado': m.get('estado'),
                'prob_cruda': {'1': r['p1'], 'X': r['px'], '2': r['p2'],
                               'over25': r['over25'], 'btts': r['btts']},
                # Estado real del partido en ESPN y marcador final (si lo
                # hay): un partido terminado sin momio sigue siendo
                # 'pendiente' en momios/EV, pero ya no se muestra como
                # si no se hubiera jugado. El marcador viene solo de
                # ESPN (recolectar_momios.py); nunca se inventa.
                'estado_partido': m.get('estado_partido', 'pre'),
                'marcador': m.get('marcador'),
                'logratio_valor_plantilla': logratio_valor,
                'mercados': {}, 'mejor_pick': None,
                'mejor_ev': None, 'semaforo': None}
        # BTTS para TODOS los partidos (orden del jefe, 24 nov 2026):
        # la probabilidad ya la calcula el Poisson (r['btts'], distribucion
        # completa); va en mercados aunque el partido este pendiente, para
        # que la pagina la muestre en vez de "pendiente". Sin momio ni EV:
        # ESPN/DraftKings no trae ese momio en esta fuente (salvo momio BSD: ver bloque siguiente).
        fila['mercados']['btts'] = {
            'p_btts': bttsc, 'p_no_btts': 100 - bttsc,
            'momios': None, 'ev': {'si': None, 'no': None}}
        # BTTS con momio BSD (octava ronda, lado E1): si momios.json
        # trae la llave 'bsd' con btts {yes, no} decimales (consenso
        # BSD, scripts/recolectar_momios.py), se llenan los momios y
        # el EV con la formula del jefe: ev.si = p_btts x momio_si - 1
        # y ev.no = p_no_btts x momio_no - 1 (reusa ev(), que ya hace
        # prob_pct / 100 * decimal - 1). Sin llave bsd, sin btts en
        # ella, o sin los dos decimales, momios y EV quedan en None:
        # nada inventado. El BTTS sigue sin entrar al mejor pick.
        bsd = m.get('bsd') if isinstance(m, dict) else None
        btts_bsd = bsd.get('btts') if isinstance(bsd, dict) else None
        if isinstance(btts_bsd, dict):
            momio_si = btts_bsd.get('yes')
            momio_no = btts_bsd.get('no')
            if momio_si is not None and momio_no is not None:
                fila['mercados']['btts']['momios'] = {
                    'si': _decimal(momio_si), 'no': _decimal(momio_no)}
                fila['mercados']['btts']['ev'] = {
                    'si': ev(bttsc, _decimal(momio_si)),
                    'no': ev(100 - bttsc, _decimal(momio_no))}
        # Hándicap asiático con momio BSD (E1, 28 nov 2026; ejemplo del
        # jefe: Hamburg/empate, local +1.5 cubre ganar, empatar y perder
        # por 1): si momios.json trae la llave 'bsd' con asian_handicap
        # {line, home, away} (consenso BSD, scripts/recolectar_momios.py),
        # se publica en mercados con la probabilidad de cubrir
        # (p_spread_cover: la línea es del local; las líneas son .5, sin
        # push) y el EV por lado. Sin llave bsd, sin asian_handicap, sin
        # los dos momios, o con línea no .5, no se publica nada: nada
        # inventado. El AH sí entra al mejor pick (ver bloque con_momio).
        ah_bsd = bsd.get('asian_handicap') if isinstance(bsd, dict) else None
        if isinstance(ah_bsd, dict):
            linea_ah = ah_bsd.get('line')
            momio_ah_local = ah_bsd.get('home')
            momio_ah_visitante = ah_bsd.get('away')
            es_media = (isinstance(linea_ah, (int, float))
                        and abs(linea_ah * 2 - round(linea_ah * 2)) < 1e-9
                        and round(linea_ah * 2) % 2 != 0)
            if (es_media and momio_ah_local is not None
                    and momio_ah_visitante is not None):
                # CONSISTENCIA CON EL 1X2 (E1, 28 nov 2026, auditoría de
                # mercados pedida por Luis): la probabilidad de cubrir
                # DEBE coincidir con el 1X2 calibrado (p1c/pxc/p2c). Una
                # línea ±0.5 ES el 1X2: local +0.5 cubre con ganar o
                # empatar (100 − p2c), local −0.5 cubre solo ganando
                # (p1c). Antes se calibraba con BASE_AH = 36.4 (promedio
                # global de líneas) y quedaba 24.3 puntos por debajo del
                # 1X2 en TODOS los partidos (ej. Celta–Villarreal: el AH
                # visitante −0.5 decía 61.5% y el 1X2 37.2% para el mismo
                # evento). Para otras líneas .5 se acota al intervalo
                # válido: local +L cubre al menos con ganar/empatar
                # (≥ 100 − p2c) y local −L cubre a lo más ganando (≤ p1c).
                if abs(abs(linea_ah) - 0.5) < 1e-9:
                    p_cubre_ah = (100 - p2c) if linea_ah > 0 else p1c
                else:
                    p_cubre_ah = cal(p_spread_cover(r['xgh'], r['xga'],
                                                    linea_ah),
                                     BASE_AH)
                    if linea_ah > 0:
                        p_cubre_ah = max(p_cubre_ah, 100 - p2c)
                    else:
                        p_cubre_ah = min(p_cubre_ah, p1c)
                    p_cubre_ah = min(max(p_cubre_ah, 0.0), 100.0)
                fila['mercados']['asian_handicap'] = {
                    'linea': linea_ah,
                    'momios': {'local': _decimal(momio_ah_local),
                               'visitante': _decimal(momio_ah_visitante)},
                    'p_cubre_local': p_cubre_ah,
                    'ev': {'local': ev(p_cubre_ah, _decimal(momio_ah_local)),
                           'visitante': ev(100 - p_cubre_ah,
                                           _decimal(momio_ah_visitante))}}
            else:
                print(f"AVISO {home} vs {away}: AH BSD sin línea .5 o sin "
                      "momios; no se publica.")
        if m.get('estado_partido') != 'post':
            # Doble oportunidad (E2, 1 dic 2026; Tarea 1 del jefe;
            # D3, 3 dic 2026): las probabilidades se derivan EXACTAMENTE
            # del 1X2 calibrado (1X = 100 - p2, 12 = 100 - pX,
            # X2 = 100 - p1); nada de Poisson directo: el mismo evento
            # no puede tener dos probabilidades distintas. D3: la
            # probabilidad se publica para TODOS los partidos no
            # terminados, aunque no haya momio BSD; con los tres momios
            # BSD, prob + momios + EV como antes; sin ellos, solo la
            # probabilidad (momios None, EV None, mismo patrón que el
            # BTTS/1X2 sin momio). TRAMPA: el EV es None y NO un dict
            # de Nones: el bloque de candidatos de abajo comprueba
            # isinstance(ev, dict) sin comprobar los valores, y un dict
            # {'1X': None, ...} metería None en candidatos y rompería
            # max(). Sin momio no hay EV: no entra al mejor pick.
            p_dob = {'1X': 100 - p2c, '12': 100 - pxc, 'X2': 100 - p1c}
            dob_bsd = bsd.get('double_chance') if isinstance(bsd, dict) else None
            if isinstance(dob_bsd, dict):
                m_1x = dob_bsd.get('1X')
                m_12 = dob_bsd.get('12')
                m_x2 = dob_bsd.get('X2')
                if (m_1x is not None and m_12 is not None
                        and m_x2 is not None):
                    fila['mercados']['double_chance'] = {
                        'prob': p_dob,
                        'momios': {'1X': _decimal(m_1x), '12': _decimal(m_12),
                                   'X2': _decimal(m_x2)},
                        'ev': {'1X': ev(p_dob['1X'], _decimal(m_1x)),
                               '12': ev(p_dob['12'], _decimal(m_12)),
                               'X2': ev(p_dob['X2'], _decimal(m_x2))}}
            if 'double_chance' not in fila['mercados']:
                fila['mercados']['double_chance'] = {
                    'prob': p_dob, 'momios': None, 'ev': None}
            # Draw no bet (E2, 1 dic 2026; D3, 3 dic 2026): p1/(p1+p2)
            # y p2/(p1+p2) desde el 1X2 calibrado (el empate devuelve la
            # apuesta, así que no entra en el denominador). D3: igual que
            # la doble oportunidad — probabilidad para TODOS los partidos
            # no terminados; con los dos momios BSD, prob + momios + EV;
            # sin ellos, solo la probabilidad (momios None, EV None; ver
            # la trampa del EV en el bloque anterior: nunca un dict de
            # Nones). Sin momio no hay EV: no entra al mejor pick.
            suma_dnb = p1c + p2c
            p_dnb = ({'local': p1c / suma_dnb * 100,
                      'visitante': p2c / suma_dnb * 100}
                     if suma_dnb > 0 else None)
            dnb_bsd = bsd.get('draw_no_bet') if isinstance(bsd, dict) else None
            if isinstance(dnb_bsd, dict) and p_dnb is not None:
                m_dnb_l = dnb_bsd.get('home')
                m_dnb_v = dnb_bsd.get('away')
                if m_dnb_l is not None and m_dnb_v is not None:
                    fila['mercados']['draw_no_bet'] = {
                        'prob': p_dnb,
                        'momios': {'local': _decimal(m_dnb_l),
                                   'visitante': _decimal(m_dnb_v)},
                        'ev': {'local': ev(p_dnb['local'], _decimal(m_dnb_l)),
                               'visitante': ev(p_dnb['visitante'],
                                              _decimal(m_dnb_v))}}
            if ('draw_no_bet' not in fila['mercados']
                    and p_dnb is not None):
                fila['mercados']['draw_no_bet'] = {
                    'prob': p_dnb, 'momios': None, 'ev': None}
            # Totales 1.5 y 3.5 con momio BSD (E2, 1 dic 2026): mismo
            # Poisson de goles (p_over); crudos, porque solo la línea 2.5
            # se calibra (ver docstring). La línea BSD debe ser la exacta.
            for clave_ou, linea_ou in (('over_under_15', 1.5),
                                        ('over_under_35', 3.5)):
                ou_bsd = bsd.get(clave_ou) if isinstance(bsd, dict) else None
                if not isinstance(ou_bsd, dict):
                    continue
                linea_ou_bsd = ou_bsd.get('line')
                m_ou_over = ou_bsd.get('over')
                m_ou_under = ou_bsd.get('under')
                if (linea_ou_bsd != linea_ou or m_ou_over is None
                        or m_ou_under is None):
                    continue
                p_over_ou = p_over(r['xgh'], r['xga'], linea_ou)
                fila['mercados'][clave_ou] = {
                    'linea': linea_ou,
                    'p_over': p_over_ou,
                    'momios': {'over': _decimal(m_ou_over),
                               'under': _decimal(m_ou_under)},
                    'ev': {'mas': ev(p_over_ou, _decimal(m_ou_over)),
                           'menos': ev(100 - p_over_ou, _decimal(m_ou_under))}}
            # Total de córners con momio BSD (E2, 1 dic 2026): Poisson de
            # córners con λ de los últimos 5 partidos de cada equipo
            # (ver cargar_corners_por_equipo / lambda_corners).
            # D3, 3 dic 2026: sin línea BSD NO se puede publicar p_over
            # ni EV — la línea la publica el proveedor y varía por
            # partido (semana 3: 9.5 en 75, 8.5 en 3, 10.5 en 2), y
            # ESPN/DraftKings no trae momio de córners (solo moneyline,
            # total y spread). Lo que SÍ existe sin BSD es la λ: el
            # historial de córners ya está en estadisticas.json de
            # semanas anteriores (mismo cargar_corners_por_equipo), así
            # que sin BSD se publican solo las λ (local/visita/total,
            # n y base) con 'solo_lambda': True, 'linea': None,
            # 'p_over': None, 'momios': None y 'ev': None — dato
            # informativo ("córners esperados"), sin línea inventada,
            # sin EV, y sin entrar al mejor pick (el EV None no pasa
            # la guarda isinstance(ev, dict) de candidatos; un dict de
            # Nones rompería además el '%g' de la línea). Con línea BSD
            # completa, el mercado se publica como antes, sin cambios.
            cor_publicado = False
            cor_bsd = bsd.get('corners') if isinstance(bsd, dict) else None
            if isinstance(cor_bsd, dict):
                linea_cor = cor_bsd.get('line')
                m_cor_over = cor_bsd.get('over')
                m_cor_under = cor_bsd.get('under')
                if (isinstance(linea_cor, (int, float))
                        and m_cor_over is not None
                        and m_cor_under is not None):
                    hist_l = corners_por_equipo.get(home, [])
                    hist_v = corners_por_equipo.get(away, [])
                    lam_l = lambda_corners(hist_l, base_corners)
                    lam_v = lambda_corners(hist_v, base_corners)
                    p_over_cor = p_over(lam_l, lam_v, float(linea_cor))
                    fila['mercados']['total_corners'] = {
                        'linea': float(linea_cor),
                        'p_over': p_over_cor,
                        'momios': {'over': _decimal(m_cor_over),
                                   'under': _decimal(m_cor_under)},
                        'ev': {'mas': ev(p_over_cor, _decimal(m_cor_over)),
                               'menos': ev(100 - p_over_cor,
                                           _decimal(m_cor_under))},
                        'lambda_local': lam_l,
                        'lambda_visita': lam_v,
                        'lambda_total': lam_l + lam_v,
                        'n_local': min(5, len(hist_l)),
                        'n_visita': min(5, len(hist_v)),
                        'base': base_corners}
                    cor_publicado = True
            if not cor_publicado:
                hist_l = corners_por_equipo.get(home, [])
                hist_v = corners_por_equipo.get(away, [])
                lam_l = lambda_corners(hist_l, base_corners)
                lam_v = lambda_corners(hist_v, base_corners)
                fila['mercados']['total_corners'] = {
                    'linea': None,
                    'p_over': None,
                    'momios': None,
                    'ev': None,
                    'lambda_local': lam_l,
                    'lambda_visita': lam_v,
                    'lambda_total': lam_l + lam_v,
                    'n_local': min(5, len(hist_l)),
                    'n_visita': min(5, len(hist_v)),
                    'base': base_corners,
                    'solo_lambda': True}
        if m['estado'] != 'con_momio':
            # 1X2 y total del MODELO solo para los partidos sin momio
            # (orden del jefe, 25 nov 2026; mismo precedente que
            # BTTS): las probabilidades ya las calcula el Poisson
            # (r['p1'/'px'/'p2'] y r['over25'] para la linea 2.5) y
            # van en mercados aunque no haya momio, para que la
            # pagina muestre las probabilidades del modelo en vez
            # de "1X2: pendiente" / "Total: pendiente". Sin momio
            # ni EV: no hay con que calcularlos y no se inventan.
            # Un partido terminado sin momio sigue sin EV ni
            # semaforo; solo deja de verse como si no se hubiera
            # jugado. (Solo aqui: con momio, los mercados 1X2/total
            # los escribe el bloque de abajo con momios y EV, y la
            # tabla .md supone momios dict; no se toca ese camino.)
            fila['mercados']['1X2'] = {
                'prob': {'1': p1c, 'X': pxc, '2': p2c},
                'momios': None, 'ev': None}
            fila['mercados']['total'] = {
                'linea': 2.5, 'p_over': over25c,
                'momios': None, 'ev': None}
            filas.append(fila)
            print(f"PENDIENTE {home} vs {away}: sin momio, sin EV.")
            continue
        mm = _dict(m.get('momios'))
        candidatos = []  # (nombre, ev)
        # 1X2 (blindaje, jefe 22 nov: un partido puede traer total/spread
        # pero no moneyline; en ese caso no se calcula 1X2, no se rompe).
        ml = _dict(mm.get('moneyline'))
        if ml and all(_decimal(ml.get(k)) is not None
                      for k in ('home', 'draw', 'away')):
            evs_1x2 = {'1': ev(p1c, ml['home']),
                       'X': ev(pxc, ml['draw']),
                       '2': ev(p2c, ml['away'])}
            # D3, 3 dic 2026: se añade 'prob' (1X2 calibrado) también
            # en el camino con momio — el camino pendiente ya lo trae —
            # para que ev.json sea la única fuente de la probabilidad
            # (la página hoy la reconstruye invirtiendo EV/momio) y
            # para que la derivación de doble/DNB se pueda auditar
            # directamente desde ev.json sin recalcular la calibración.
            fila['mercados']['1X2'] = {
                'prob': {'1': p1c, 'X': pxc, '2': p2c},
                'momios': ml, 'ev': evs_1x2}
            candidatos += [('Local', evs_1x2['1']), ('Empate', evs_1x2['X']),
                           ('Visita', evs_1x2['2'])]
        else:
            print(f"AVISO {home} vs {away}: trae total/spread pero no "
                  "moneyline; el 1X2 no lleva EV.")
        # Total: P(over) para la linea publicada
        tot = _dict(mm.get('total'))
        if tot and all(_decimal(tot.get(k)) is not None
                       for k in ('linea', 'over', 'under')):
            # Calibración solo con línea 2.5 (la base medida, 58.3%);
            # otras líneas quedan crudas (sin base medida para ellas).
            p_over_raw = p_over(r['xgh'], r['xga'], tot['linea'])
            p_over_linea = (cal(p_over_raw, BASE_OVER25)
                            if math.isclose(tot['linea'], 2.5) else p_over_raw)
            ev_mas = ev(p_over_linea, tot['over'])
            ev_menos = ev(100 - p_over_linea, tot['under'])
            fila['mercados']['total'] = {
                'linea': tot['linea'], 'momios': tot,
                'p_over': p_over_linea,
                'ev': {'mas': ev_mas, 'menos': ev_menos}}
            linea_txt = ('%.1f' % tot['linea']).rstrip('0').rstrip('.')
            candidatos += [(f"Más {linea_txt}", ev_mas),
                           (f"Menos {linea_txt}", ev_menos)]
        # Spread
        spr = _dict(mm.get('spread'))
        if spr and all(_decimal(spr.get(k)) is not None
                       for k in ('home_linea', 'away_linea', 'home', 'away')):
            # CONSISTENCIA CON EL 1X2 (igual que el AH, auditoría 28 nov
            # 2026): la línea ±0.5 ES el 1X2 (local +0.5 cubre con ganar
            # o empatar, local −0.5 solo ganando); antes se calibraba con
            # BASE_SPREAD = 38.6 y quedaba 22.9 puntos por debajo del 1X2
            # en TODOS los partidos. Otras líneas .5 se acotan al
            # intervalo válido (ver bloque del AH).
            linea_spr = spr['home_linea']
            if abs(abs(linea_spr) - 0.5) < 1e-9:
                p_cubre_local = (100 - p2c) if linea_spr > 0 else p1c
            else:
                p_cubre_local = cal(p_spread_cover(r['xgh'], r['xga'],
                                                   linea_spr),
                                    BASE_SPREAD)
                if linea_spr > 0:
                    p_cubre_local = max(p_cubre_local, 100 - p2c)
                else:
                    p_cubre_local = min(p_cubre_local, p1c)
                p_cubre_local = min(max(p_cubre_local, 0.0), 100.0)
            ev_spr_local = ev(p_cubre_local, spr['home'])
            ev_spr_away = ev(100 - p_cubre_local, spr['away'])
            fila['mercados']['spread'] = {
                'home_linea': spr['home_linea'], 'momios': spr,
                'p_cubre_local': p_cubre_local,
                'ev': {'local': ev_spr_local, 'visitante': ev_spr_away}}
            candidatos += [(f"Spread local {spr['home_linea']:+.1f}",
                            ev_spr_local),
                           (f"Spread visitante {spr['away_linea']:+.1f}",
                            ev_spr_away)]
        # Hándicap asiático BSD: el pick "Hamburg/empate" (local +1.5)
        # cubre ganar, empatar y perder por 1. Entra a candidatos con
        # los mismos nombres que _candidatos/_evaluar_pick esperan
        # (generar_resultados.py).
        ah = fila['mercados'].get('asian_handicap')
        if isinstance(ah, dict) and isinstance(ah.get('ev'), dict):
            la = _decimal(ah.get('linea'))
            pc_ah = _decimal(ah.get('p_cubre_local'))
            if la is not None and pc_ah is not None:
                candidatos += [(f"AH local {la:+.1f}",
                            ah['ev'].get('local')),
                           (f"AH visitante {-la:+.1f}",
                            ah['ev'].get('visitante'))]
        # Doble oportunidad, DNB, totales 1.5/3.5 y córners (E2, 1 dic
        # 2026): entran al mejor pick con los mismos nombres que
        # _candidatos/_evaluar_pick esperan (generar_resultados.py).
        dob = fila['mercados'].get('double_chance')
        if isinstance(dob, dict) and isinstance(dob.get('ev'), dict):
            candidatos += [('Doble 1X', dob['ev'].get('1X')),
                           ('Doble 12', dob['ev'].get('12')),
                           ('Doble X2', dob['ev'].get('X2'))]
        dnb = fila['mercados'].get('draw_no_bet')
        if isinstance(dnb, dict) and isinstance(dnb.get('ev'), dict):
            candidatos += [('DNB local', dnb['ev'].get('local')),
                           ('DNB visitante', dnb['ev'].get('visitante'))]
        for clave_ou in ('over_under_15', 'over_under_35'):
            ou = fila['mercados'].get(clave_ou)
            if (isinstance(ou, dict) and isinstance(ou.get('ev'), dict)
                    and _decimal(ou.get('linea')) is not None):
                lt = '%g' % ou['linea']
                candidatos += [(f"Total {lt} más", ou['ev'].get('mas')),
                               (f"Total {lt} menos", ou['ev'].get('menos'))]
        cor = fila['mercados'].get('total_corners')
        if (isinstance(cor, dict) and isinstance(cor.get('ev'), dict)
                and _decimal(cor.get('linea')) is not None):
            lc = '%g' % cor['linea']
            candidatos += [(f"Córners más {lc}", cor['ev'].get('mas')),
                           (f"Córners menos {lc}", cor['ev'].get('menos'))]
        candidatos = [(n, e) for n, e in candidatos
                      if isinstance(e, (int, float))]
        if not candidatos:
            # No hay ningun mercado con EV (no deberia pasar: el momio
            # solo es "con_momio" si trae al menos un mercado). Se deja
            # sin mejor pick ni semaforo para que la validacion lo marque,
            # en vez de inventar un EV.
            print(f"AVISO {home} vs {away}: con momio pero sin ningun "
                  "mercado con EV; queda sin semaforo.")
            filas.append(fila)
            continue
        mejor_nombre, mejor_ev = max(candidatos, key=lambda c: c[1])
        fila['mejor_pick'] = mejor_nombre
        fila['mejor_ev'] = mejor_ev
        # Decimal y probabilidad del mejor pick (para el boton de parlay
        # del fragmento: data-odds / data-prob). Se resuelven desde los
        # mercados ya calculados, no se inventan.
        if mejor_nombre == 'Local':
            fila['mejor_decimal'] = ml.get('home') if ml else None
            fila['mejor_prob'] = p1c
        elif mejor_nombre == 'Empate':
            fila['mejor_decimal'] = ml.get('draw') if ml else None
            fila['mejor_prob'] = pxc
        elif mejor_nombre == 'Visita':
            fila['mejor_decimal'] = ml.get('away') if ml else None
            fila['mejor_prob'] = p2c
        elif mejor_nombre.startswith('Doble '):
            lado = mejor_nombre.split()[-1]
            _dob = _dict(fila['mercados'].get('double_chance'))
            fila['mejor_decimal'] = _dict(_dob.get('momios')).get(lado)
            fila['mejor_prob'] = _dict(_dob.get('prob')).get(lado)
        elif mejor_nombre.startswith('DNB '):
            lado = 'local' if mejor_nombre == 'DNB local' else 'visitante'
            _dnb = _dict(fila['mercados'].get('draw_no_bet'))
            fila['mejor_decimal'] = _dict(_dnb.get('momios')).get(lado)
            fila['mejor_prob'] = _dict(_dnb.get('prob')).get(lado)
        elif mejor_nombre.startswith('Total '):
            linea_txt = mejor_nombre.split()[1]
            clave_ou = ('over_under_15' if linea_txt == '1.5'
                        else 'over_under_35')
            mercado_ou = _dict(fila['mercados'].get(clave_ou))
            _p_ou = _decimal(mercado_ou.get('p_over'))
            if mejor_nombre.endswith('más'):
                fila['mejor_decimal'] = _dict(mercado_ou.get('momios')).get('over')
                fila['mejor_prob'] = _p_ou
            else:
                fila['mejor_decimal'] = _dict(mercado_ou.get('momios')).get('under')
                fila['mejor_prob'] = 100 - _p_ou if _p_ou is not None else None
        elif mejor_nombre.startswith('Córners '):
            mercado_cor = _dict(fila['mercados'].get('total_corners'))
            _p_cor = _decimal(mercado_cor.get('p_over'))
            if mejor_nombre.startswith('Córners más'):
                fila['mejor_decimal'] = _dict(mercado_cor.get('momios')).get('over')
                fila['mejor_prob'] = _p_cor
            else:
                fila['mejor_decimal'] = _dict(mercado_cor.get('momios')).get('under')
                fila['mejor_prob'] = 100 - _p_cor if _p_cor is not None else None
        elif mejor_nombre.startswith('Más '):
            # Aqui tot es el total crudo {linea, over, under}, sin 'momios'.
            fila['mejor_decimal'] = tot.get('over') if tot else None
            fila['mejor_prob'] = (_dict(fila['mercados'].get('total')).get('p_over')
                                    if tot else None)
        elif mejor_nombre.startswith('Menos '):
            _p_tot = _decimal(_dict(fila['mercados'].get('total')).get('p_over'))
            fila['mejor_decimal'] = tot.get('under') if tot else None
            fila['mejor_prob'] = (100 - _p_tot
                                    if tot and _p_tot is not None else None)
        elif mejor_nombre.startswith('Spread local '):
            # Aqui spr es el spread crudo {home_linea, home, ...}.
            fila['mejor_decimal'] = spr.get('home') if spr else None
            fila['mejor_prob'] = (_dict(fila['mercados'].get('spread')).get('p_cubre_local')
                                    if spr else None)
        elif mejor_nombre.startswith('Spread visitante '):
            _pc_spr = _decimal(_dict(fila['mercados'].get('spread')).get('p_cubre_local'))
            fila['mejor_decimal'] = spr.get('away') if spr else None
            fila['mejor_prob'] = (100 - _pc_spr
                                    if spr and _pc_spr is not None else None)
        elif mejor_nombre.startswith('AH local '):
            _ah = _dict(fila['mercados'].get('asian_handicap'))
            fila['mejor_decimal'] = _dict(_ah.get('momios')).get('local')
            fila['mejor_prob'] = _ah.get('p_cubre_local')
        elif mejor_nombre.startswith('AH visitante '):
            _ah = _dict(fila['mercados'].get('asian_handicap'))
            _pc_ah = _decimal(_ah.get('p_cubre_local'))
            fila['mejor_decimal'] = _dict(_ah.get('momios')).get('visitante')
            fila['mejor_prob'] = 100 - _pc_ah if _pc_ah is not None else None
        else:
            fila['mejor_decimal'] = None
            fila['mejor_prob'] = None
        fila['semaforo'] = semaforo(fila['mejor_prob'],
                                    fila['mejor_decimal'])
        icono = {'verde': '🟢', 'amarillo': '🟡', 'rojo': '🔴'}.get(fila['semaforo'], '⚪')
        print(f"{icono} {home} vs {away}: mejor pick {mejor_nombre} "
              f"{mejor_ev * 100:+.1f}% ({fila['semaforo']})")
        filas.append(fila)

    json.dump({'semana': semana, 'partidos': filas},
              open(os.path.join(rawdir, 'ev_result.json'), 'w'),
              indent=1, ensure_ascii=False)
    # ev.json compacto para la pagina (ver integrar_pagina.py). Desde la
    # revision del lunes 23 nov incluye 'mercados' (EV por mercado) y el
    # decimal/probabilidad del mejor pick, para que el fragmento de
    # integracion no tenga que leer raw/ev_result.json.
    _momios_crudos = {(m.get('home'), m.get('away')): m.get('momios')
                      for m in (partidos_momios
                                if isinstance(partidos_momios, list) else [])
                      if isinstance(m, dict)}
    compacto = {'semana': semana, 'partidos': [
        {'home': f['home'], 'away': f['away'], 'fecha': f['fecha'],
         'hora': f['hora'], 'liga': f['liga'],
         'proveedor': f['proveedor'], 'estado': f['estado'],
         'estado_partido': f['estado_partido'],
         'marcador': f['marcador'],
         'mejor_pick': f['mejor_pick'], 'mejor_ev': f['mejor_ev'],
         'mejor_decimal': f.get('mejor_decimal'),
         'mejor_prob': f.get('mejor_prob'),
         'prob_cruda': f.get('prob_cruda'),
         'semaforo': f['semaforo'], 'mercados': f['mercados'],
         'momios': (_momios_crudos.get((f['home'], f['away']))
                    if f['estado'] == 'con_momio' else None)}
        for f in filas]}
    json.dump(compacto, open(os.path.join(outdir, 'ev.json'), 'w'),
              indent=1, ensure_ascii=False)

    # ---- tabla .md ----
    L = []
    L.append(f"# Tabla de momios y valor esperado — {cfg['nombre']} "
             "(Football AI Agenda)")
    L.append("")
    L.append(f"**Partidos:** {(cfg.get('fechas') or ['?'])[0]} al {(cfg.get('fechas') or ['?'])[-1]}, "
             "horas de Monterrey (CST). **Fuente de momios:** ESPN (API "
             "pública sin clave), DraftKings salvo que se indique otro "
             "proveedor. **Fecha de consulta:** "
             f"{momios.get('fecha_consulta')}.")
    L.append("")
    L.append("**Método:** EV = probabilidad Poisson "
             f"(tabla-poisson-semana-{semana}.md) × momio decimal − 1. "
             "Probabilidades calibradas (28 nov 2026): se encogen hacia las "
             "tasas base reales (α=0.35) antes de calcular el EV; la "
             "probabilidad cruda queda en prob_cruda de ev.json. "
             "Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio "
             "≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo "
             "lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea "
             "del total varía por partido (la publicada por DraftKings: "
             "2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los "
             "xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se "
             "calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa "
             "llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.")
    L.append("")
    L.append("| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | "
             "EV Más / Menos | Spread (línea local) | EV Spread local / "
             "visitante | P(BTTS) | Mejor pick | EV | Semáforo |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for f in filas:
        if f['estado'] != 'con_momio':
            btts_p = _dict(_dict(f.get('mercados')).get('btts')).get('p_btts')
            btts_txt = f"{btts_p:.1f}%" if btts_p is not None else '—'
            if f.get('estado_partido') == 'post' and isinstance(f.get('marcador'), dict):
                marc = f['marcador']
                partido_txt = (f"{f['home']} vs {f['away']} "
                               f"(Final {marc.get('local')}–{marc.get('visita')})")
                estado_txt = '🏁 Terminado sin momio'
            else:
                partido_txt = f"{f['home']} vs {f['away']}"
                estado_txt = '⏳ Pendiente'
            L.append(f"| {f['fecha_txt']} | {partido_txt} | "
                     "pendiente | — | — | — | — | — | "
                     f"{btts_txt} | — | — | {estado_txt} |")
            continue
        m1x2 = _dict(_dict(f.get('mercados')).get('1X2'))
        if isinstance(m1x2.get('momios'), dict) and isinstance(m1x2.get('ev'), dict):
            ml = m1x2['momios']
            evs = m1x2['ev']
            ml_txt = (f"{fmt_dec(ml.get('home'))} / {fmt_dec(ml.get('draw'))} / "
                      f"{fmt_dec(ml.get('away'))}")
            ml_ev = (f"{fmt_pct(evs.get('1'))} / {fmt_pct(evs.get('X'))} / "
                     f"{fmt_pct(evs.get('2'))}")
        else:
            ml_txt = '—'
            ml_ev = '—'
        tot = _dict(_dict(f.get('mercados')).get('total'))
        if not (isinstance(tot.get('momios'), dict)
                and isinstance(tot.get('ev'), dict)
                and _decimal(tot.get('linea')) is not None):
            tot = None
        spr = _dict(_dict(f.get('mercados')).get('spread'))
        if not (isinstance(spr.get('momios'), dict)
                and isinstance(spr.get('ev'), dict)
                and _decimal(spr.get('home_linea')) is not None):
            spr = None
        prov = f" ({f['proveedor']})" if f['proveedor'] != 'DraftKings' \
            else ''
        tot_txt = (f"{tot['linea']:.1f} ({fmt_dec(tot['momios'].get('over'))} / "
                   f"{fmt_dec(tot['momios'].get('under'))})") if tot else '—'
        tot_ev = (f"{fmt_pct(tot['ev'].get('mas'))} / "
                  f"{fmt_pct(tot['ev'].get('menos'))}") if tot else '—'
        spr_txt = (f"{spr['home_linea']:+.1f} "
                   f"({fmt_dec(spr['momios'].get('home'))} / "
                   f"{fmt_dec(spr['momios'].get('away'))})") if spr else '—'
        spr_ev = (f"{fmt_pct(spr['ev'].get('local'))} / "
                  f"{fmt_pct(spr['ev'].get('visitante'))}") if spr else '—'
        icono = {'verde': '🟢 Verde', 'amarillo': '🟡 Amarillo',
                 'rojo': '🔴 Rojo'}.get(f.get('semaforo'), '—')
        _btts_p = _decimal(_dict(_dict(f.get('mercados')).get('btts')).get('p_btts'))
        btts_txt = f"{_btts_p:.1f}%" if _btts_p is not None else '—'
        L.append(f"| {f['fecha_txt']} | {f['home']} vs {f['away']}{prov} | "
                 f"{ml_txt} | {ml_ev} | {tot_txt} | "
                 f"{tot_ev} | {spr_txt} | {spr_ev} | {btts_txt} | "
                 f"{f['mejor_pick']} | "
                 f"{fmt_pct(f['mejor_ev'])} | {icono} |")
    n_verde = sum(1 for f in filas if f['semaforo'] == 'verde')
    n_amar = sum(1 for f in filas if f['semaforo'] == 'amarillo')
    n_rojo = sum(1 for f in filas if f['semaforo'] == 'rojo')
    n_pend = sum(1 for f in filas if f['estado'] != 'con_momio'
                 and f.get('estado_partido') != 'post')
    n_post_sin_momio = sum(1 for f in filas
                           if f['estado'] != 'con_momio'
                           and f.get('estado_partido') == 'post')
    n_dob = sum(1 for f in filas if 'double_chance' in _dict(f.get('mercados')))
    n_dnb = sum(1 for f in filas if 'draw_no_bet' in _dict(f.get('mercados')))
    n_ou = sum(1 for f in filas
               if 'over_under_15' in _dict(f.get('mercados'))
               or 'over_under_35' in _dict(f.get('mercados')))
    n_cor = sum(1 for f in filas
                if 'total_corners' in _dict(f.get('mercados'))
                and not _dict(_dict(f.get('mercados')).get('total_corners')).get('solo_lambda'))
    n_cor_lambda = sum(1 for f in filas
                       if _dict(_dict(f.get('mercados')).get('total_corners')).get(
                           'solo_lambda'))
    L.append("")
    L.append(f"**Resumen:** {n_verde} verdes, {n_amar} amarillos, "
             f"{n_rojo} rojos, {n_pend} pendientes, "
             f"{n_post_sin_momio} terminados sin momio.")
    peores = [f for f in filas if f['semaforo'] == 'rojo']
    if peores:
        L.append("Único(s) sin valor: " + ", ".join(
            f"{f['home']}–{f['away']} (mejor EV "
            f"{fmt_pct(f['mejor_ev'])}, {f['mejor_pick']})" for f in peores)
            + ".")
    L.append("")
    L.append("**Advertencia:** el modelo Poisson usa solo los últimos "
             "partidos por equipo y puede exagerar rachas; los EV extremos "
             "reflejan desacuerdo fuerte entre el modelo y el mercado, "
             "no una certeza.")
    L.append("")
    out = os.path.join(outdir, f"tabla-momios-semana-{semana}.md")
    open(out, 'w').write("\n".join(L))
    print(f"\nOK - {n_verde} verdes, {n_amar} amarillos, {n_rojo} rojos, "
          f"{n_pend} pendientes, {n_post_sin_momio} terminados sin momio. "
          f"Escrito {out} y {outdir}/ev.json")
    print(f"Mercados nuevos (E2, 1 dic; D3, 3 dic): {n_dob} doble "
          f"oportunidad, {n_dnb} DNB, {n_ou} OU 1.5/3.5, {n_cor} córners "
          f"(+{n_cor_lambda} solo λ, sin línea BSD) "
          f"(base {base_corners:.2f} por equipo).")


if __name__ == '__main__':
    main()
