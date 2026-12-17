"""Descarga los datos de ESPN para una semana (Football AI Agenda).

Lee la configuracion de la semana (scripts/config/semana-N.json) y:
  1. Descarga los scoreboards de cada liga y fecha, y VALIDA que los
     partidos de la configuracion existan en ESPN (por ID de equipo).
     Si falta alguno, el script FALLA y no se calcula nada: no se inventa
     ningun dato (condicion 2 del jefe, 19 nov 2026).
  2. Descarga el schedule de cada equipo y toma sus ultimos 5 partidos de
     liga o competicion completados hasta el cutoff de la configuracion
     (en competiciones europeas solo hay 4 jornadas jugadas: se usan los
     4 disponibles, con promedios por partido).
  3. Calcula los promedios de cada liga desde los scoreboards de las
     ultimas ~3 jornadas completadas antes del cutoff.

Todo desde la API publica de ESPN, sin clave ni credenciales.
Los JSON crudos quedan en data/semana-N/raw/ como cache de la corrida
(no se commitea, salvo teams_last5.json y momios.json, que la pagina
lee en vivo).

Uso:
    python3 scripts/recolectar_datos.py --config scripts/config/semana-1.json
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone, timedelta

# Modulo hermano (scripts/): los scripts siempre se corren como
# `python3 scripts/*.py` desde la raiz del repo, asi que resuelve.
from http_resiliente import descargar_json
from rutas_seguras import ruta_segura, validar_rutas_args, semana_valida  # noqa: E402

CST = timezone(timedelta(hours=-6))
BASE = "https://site.api.espn.com/apis/site/v2/sports/soccer"


def fetch(url):
    """GET con reintentos (ver http_resiliente.py): la corrida #30
    cayo por un error SSL transitorio en el schedule de un equipo."""
    return descargar_json(url)


def score_of(comp):
    out = {}
    for c in comp['competitors']:
        s = c.get('score')
        val = None
        if isinstance(s, dict):
            val = s.get('value')
        elif isinstance(s, (int, float)):
            val = s
        elif isinstance(s, str):
            try:
                val = float(s)
            except ValueError:
                val = None
        out[c['homeAway']] = val
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True, help='JSON de la semana')
    ap.add_argument('--out', default=None,
                    help='carpeta de salida (por defecto data/semana-N)')
    args = ap.parse_args()
    validar_rutas_args(args)

    cfg = json.load(open(args.config))
    semana = semana_valida(cfg['semana'])
    ligas = cfg['ligas']
    fechas = cfg['fechas']
    partidos = cfg['partidos']
    cutoff = datetime.fromisoformat(cfg['cutoff'].replace('Z', '+00:00'))

    outdir = args.out or f"data/semana-{semana}"
    rawdir = os.path.join(outdir, 'raw')
    os.makedirs(rawdir, exist_ok=True)

    # ---- 1. Scoreboards: validar que los partidos existan en ESPN ----
    found = {}
    for lg in ligas:
        for d in fechas:
            dstr = d.replace('-', '')
            data = fetch(f"{BASE}/{lg}/scoreboard?dates={dstr}")
            with open(ruta_segura(os.path.join(
                        rawdir, f"scoreboard_{lg}_{dstr}.json")), 'w') as f:
                json.dump(data, f)
            for e in data.get('events', []):
                comp = e['competitions'][0]
                home = next(c for c in comp['competitors'] if c['homeAway'] == 'home')
                away = next(c for c in comp['competitors'] if c['homeAway'] == 'away')
                dt = datetime.fromisoformat(e['date'].replace('Z', '+00:00')).astimezone(CST)
                found[(str(home['team']['id']), str(away['team']['id']), dt.strftime('%Y-%m-%d'))] = {
                    'league': lg,
                    'date_cst': dt.strftime('%Y-%m-%d %H:%M'),
                    'home': home['team']['displayName'],
                    'home_id': home['team']['id'],
                    'away': away['team']['displayName'],
                    'away_id': away['team']['id'],
                    'status': comp.get('status', {}).get('type', {}).get('name'),
                    'espn_id': e['id'],
                }
            time.sleep(0.3)

    faltantes = []
    verificados = []
    for p in partidos:
        key = (str(p['home_id']), str(p['away_id']), p['fecha'])
        if key in found:
            verificados.append({**p, **found[key]})
            v = found[key]
            print(f"OK   {v['date_cst']} CST | {v['home']} vs {v['away']} | "
                  f"{ligas[v['league']]} | {v['status']}")
        else:
            faltantes.append(p)
            print(f"NO ENCONTRADO: {p['fecha']} {p['home']} vs {p['away']} "
                  f"| {ligas[p['liga']]}")
    if faltantes:
        print(f"\nERROR: {len(faltantes)} partido(s) no existen en ESPN. "
              "No se calcula nada para no inventar datos.")
        sys.exit(1)
    with open(os.path.join(rawdir, 'verified_events.json'), 'w') as f:
        json.dump(verificados, f, indent=1, ensure_ascii=False)
    print(f"\n{len(verificados)}/{len(partidos)} partidos verificados "
          "en ESPN.")

    # ---- 2. Ultimos 5 partidos de liga por equipo ----
    equipos = {}
    for p in partidos:
        for lado in ('home', 'away'):
            equipos[p[f'{lado}_id']] = (p['liga'], p[lado])

    teams_last5 = {}
    for tid, (lg, name) in sorted(equipos.items(), key=lambda kv: kv[1][1]):
        d = fetch(f"{BASE}/{lg}/teams/{tid}/schedule")
        with open(ruta_segura(os.path.join(
                        rawdir, f"schedule_{lg}_{tid}.json")), 'w') as f:
            json.dump(d, f)
        completed = []
        for e in d.get('events', []):
            comp = e['competitions'][0]
            st = comp.get('status', {}).get('type', {}).get('name')
            dt = datetime.fromisoformat(e['date'].replace('Z', '+00:00'))
            if st == 'STATUS_FULL_TIME' and dt <= cutoff:
                sc = score_of(comp)
                if sc.get('home') is None or sc.get('away') is None:
                    continue
                home = next(c for c in comp['competitors'] if c['homeAway'] == 'home')
                away = next(c for c in comp['competitors'] if c['homeAway'] == 'away')
                is_home = str(home['team']['id']) == str(tid)
                gf = sc['home'] if is_home else sc['away']
                ga = sc['away'] if is_home else sc['home']
                completed.append({
                    'date': e['date'],
                    'opp': away['team']['displayName'] if is_home else home['team']['displayName'],
                    'home': is_home, 'gf': gf, 'ga': ga})
        completed.sort(key=lambda x: x['date'], reverse=True)
        last5 = completed[:5]
        teams_last5[name] = {'league': lg, 'id': tid, 'matches': last5,
                             'gf': sum(m['gf'] for m in last5),
                             'ga': sum(m['ga'] for m in last5),
                             'n': len(last5)}
        if len(last5) < 5:
            print(f"AVISO: {name} solo tiene {len(last5)} partidos "
                  "completados antes del cutoff (se esperaban 5).")
        print(f"{name:28s} n={len(last5)} GF={teams_last5[name]['gf']:.0f} "
              f"GA={teams_last5[name]['ga']:.0f}")
        time.sleep(0.3)
    with open(os.path.join(rawdir, 'teams_last5.json'), 'w') as f:
        json.dump(teams_last5, f, indent=1, ensure_ascii=False)

    # ---- 3. Promedios de liga desde scoreboards de jornadas pasadas ----
    league_avgs = {}
    cutoff_date = cfg['cutoff'][:10]
    for lg in ligas:
        cal = json.load(open(os.path.join(
            rawdir, f"scoreboard_{lg}_{fechas[0].replace('-', '')}.json"))
        )['leagues'][0]['calendar']
        # En ligas domesticas el calendario es una lista de fechas
        # ("2026-11-08"); en competiciones UEFA es una lista de fases
        # (dicts con startDate/endDate). En ese caso las jornadas pasadas
        # se sacan de los schedules ya descargados: las fechas distintas
        # de partidos completados antes del cutoff (ultimas 6 fechas =
        # ~3 jornadas, cada jornada abarca 2 dias).
        if cal and isinstance(cal[0], str):
            past = sorted([c for c in cal if c[:10] < cutoff_date])
            use_dates = past[-9:]  # ultimas ~3 jornadas
        else:
            fechas_pasadas = set()
            for tid, (tlg, _name) in equipos.items():
                if tlg != lg:
                    continue
                sched = json.load(open(os.path.join(
                    rawdir, f"schedule_{tlg}_{tid}.json")))
                for e in sched.get('events', []):
                    comp = e['competitions'][0]
                    st = comp.get('status', {}).get('type', {}).get('name')
                    dt = datetime.fromisoformat(
                        e['date'].replace('Z', '+00:00'))
                    if st == 'STATUS_FULL_TIME' and dt <= cutoff:
                        fechas_pasadas.add(dt.strftime('%Y-%m-%d'))
            use_dates = sorted(fechas_pasadas)[-6:]
        tot_m = tot_h = tot_a = 0
        per_date = []
        for c in use_dates:
            dstr = c[:10].replace('-', '')
            try:
                d = fetch(f"{BASE}/{lg}/scoreboard?dates={dstr}")
            except Exception as ex:
                print(f"  !! no se pudo {lg} {dstr}: {ex}")
                continue
            with open(ruta_segura(os.path.join(
                        rawdir, f"avg_{lg}_{dstr}.json")), 'w') as f:
                json.dump(d, f)
            m = h = a = 0
            for e in d.get('events', []):
                comp = e['competitions'][0]
                if comp.get('status', {}).get('type', {}).get('name') != 'STATUS_FULL_TIME':
                    continue
                sc = score_of(comp)
                if sc.get('home') is None or sc.get('away') is None:
                    continue
                m += 1
                h += sc['home']
                a += sc['away']
            per_date.append((dstr, m, h, a))
            tot_m += m
            tot_h += h
            tot_a += a
            time.sleep(0.3)
        league_avgs[lg] = {
            'dates': [p[0] for p in per_date], 'matches': tot_m,
            'home_goals': tot_h, 'away_goals': tot_a,
            'avg_total': (tot_h + tot_a) / tot_m if tot_m else None,
            'avg_home': tot_h / tot_m if tot_m else None,
            'avg_away': tot_a / tot_m if tot_m else None}
        # Formato seguro: una liga sin partidos completados en la
        # ventana (p. ej. Champions/Europa sin jornada esta semana)
        # deja los promedios en None y el formateo con :.3f rompia
        # todo el script (corrida #61, 30 nov 2026). El fallback se
        # aplica abajo, despues de conocer todas las ligas.
        def _fmt(v):
            return f"{v:.3f}" if v is not None else "n/d"
        print(f"{ligas[lg]}: fechas {league_avgs[lg]['dates']} | partidos={tot_m} "
              f"GH={tot_h:.0f} GA={tot_a:.0f} | prom total="
              f"{_fmt(league_avgs[lg]['avg_total'])} local="
              f"{_fmt(league_avgs[lg]['avg_home'])} visitante="
              f"{_fmt(league_avgs[lg]['avg_away'])}")
    # Ligas sin partidos completados en la ventana: sin promedio propio.
    # Se usa el promedio global ponderado por partidos de las ligas que
    # si tienen datos en esta misma corrida (dato real, no inventado),
    # marcado como fallback, para que el Poisson no reciba None.
    # Sin el, una semana sin Champions/Europa entre semana (o sin
    # jornada de una liga) tumbaba toda la actualizacion.
    con_datos = [a for a in league_avgs.values() if a['matches'] > 0]
    if not con_datos:
        print("ERROR: ninguna liga tiene partidos completados antes del "
              "cutoff; no se puede calcular ningun promedio.")
        sys.exit(1)
    tot_m_g = sum(a['matches'] for a in con_datos)
    prom_global = {
        'avg_total': sum(a['home_goals'] + a['away_goals']
                         for a in con_datos) / tot_m_g,
        'avg_home': sum(a['home_goals'] for a in con_datos) / tot_m_g,
        'avg_away': sum(a['away_goals'] for a in con_datos) / tot_m_g}
    for lg, a in league_avgs.items():
        if a['matches'] == 0:
            a.update(prom_global)
            a['fallback_promedio_global'] = True
            print(f"AVISO: {ligas[lg]} sin partidos completados en la "
                  "ventana; se usa el promedio global de esta corrida "
                  f"(total={prom_global['avg_total']:.3f} local="
                  f"{prom_global['avg_home']:.3f} visitante="
                  f"{prom_global['avg_away']:.3f}).")
    with open(os.path.join(rawdir, 'league_avgs.json'), 'w') as f:
        json.dump(league_avgs, f, indent=1, ensure_ascii=False)
    print("OK - datos en", outdir)


if __name__ == '__main__':
    main()
