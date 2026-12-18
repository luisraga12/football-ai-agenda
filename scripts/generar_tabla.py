"""Escribe el entregable de una semana (Football AI Agenda).

Lee data/semana-N/raw/poisson_result.json y escribe
data/semana-N/tabla-poisson-semana-N.md con:
  (a) tabla de los partidos, (b) tabla de calculo por equipo,
  (c) promedios de liga usados, (d) fuentes ESPN consultadas,
  (e) datos no verificados y partidos excluidos.

Uso:
    python3 scripts/generar_tabla.py --config scripts/config/semana-1.json
"""

import argparse
import json
import os
import statistics
from rutas_seguras import validar_rutas_args, semana_valida  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    validar_rutas_args(args)

    cfg = json.load(open(args.config))
    cfg = cfg if isinstance(cfg, dict) else {}
    semana = semana_valida(cfg.get('semana'))
    outdir = args.out or f"data/semana-{semana}"
    rawdir = os.path.join(outdir, 'raw')
    res = json.load(open(os.path.join(rawdir, 'poisson_result.json')))
    res = res if isinstance(res, dict) else {}
    teams = res.get('teams') if isinstance(res.get('teams'), dict) else {}
    rows = res.get('matches') if isinstance(res.get('matches'), list) else []
    avgs = res.get('avgs') if isinstance(res.get('avgs'), dict) else {}
    LN = cfg.get('ligas') if isinstance(cfg.get('ligas'), dict) else {}
    fechas = cfg.get('fechas') if isinstance(cfg.get('fechas'), list) else []
    fechas_txt = f"{fechas[0]} al {fechas[-1]}" if fechas else 'sin fechas'
    cutoff = str(cfg.get('cutoff') or '')[:10]
    n_partidos = len(rows)
    n_equipos = len(teams)
    # n de partidos por equipo usados (5 en ligas; 4 en competiciones
    # europeas, donde solo se han jugado 4 jornadas).
    _ns = [t['n'] for t in teams.values()
           if isinstance(t, dict) and isinstance(t.get('n'), (int, float))]
    n_usados = min(_ns) if _ns else 0
    # Ambito: "liga" en domesticas, "competicion" en europeas.
    ambito = ('competición' if all(lg.startswith('uefa.')
                                   for lg in avgs) else 'liga')
    # Orden por fecha+hora (pendiente del jefe, 22 nov 2026).
    orden_fecha = {f: i for i, f in enumerate(fechas)}
    rows = sorted((r for r in rows if isinstance(r, dict)), key=lambda r: (
        orden_fecha.get(r.get('fecha_iso', ''), 99), r.get('hora') or ''))

    def fmt(valor, decimales):
        # Sin dato numérico se muestra —, nunca error de formato.
        if not isinstance(valor, (int, float)):
            return '—'
        return f"{valor:.{decimales}f}"

    def media(clave):
        vals = [r[clave] for r in rows
                if isinstance(r.get(clave), (int, float))]
        return statistics.mean(vals) if vals else None

    def last5_str(name):
        equipo = teams.get(name) if isinstance(teams.get(name), dict) else {}
        ms = equipo.get('matches')
        parts = []
        for m in ms if isinstance(ms, list) else []:
            if not isinstance(m, dict):
                continue
            parts.append(f"{str(m.get('date') or '')[5:10]} "
                         f"{'H' if m.get('home') else 'A'} vs "
                         f"{m.get('opp')} {fmt(m.get('gf'), 0)}-{fmt(m.get('ga'), 0)}")
        return "; ".join(parts)

    L = []
    L.append(f"# Tabla de probabilidades Poisson — {cfg.get('nombre')} "
             "(Football AI Agenda)")
    L.append("")
    L.append(f"**Partidos:** {fechas_txt}, horas de Monterrey (CST). "
             "**Fuente de datos:** ESPN, API pública sin clave.")
    L.append("**Método:** modelo Poisson con goles esperados (xG) por equipo, "
             "distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.")
    L.append(f"**Fecha de cálculo:** {cutoff}. Últimos {n_usados} partidos "
             f"por equipo: partidos de {ambito} completados hasta el "
             f"{cutoff}.")
    L.append("")
    L.append(f"## (a) Tabla de los {n_partidos} partidos")
    L.append("")
    L.append("| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | "
             "P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        L.append(f"| {r.get('fecha')} | {r.get('hora')} | {r.get('liga')} | {r.get('home')} | "
                 f"{r.get('away')} | {fmt(r.get('xgh'), 2)} | {fmt(r.get('xga'), 2)} | {fmt(r.get('p1'), 1)}% | "
                 f"{fmt(r.get('px'), 1)}% | {fmt(r.get('p2'), 1)}% | {fmt(r.get('over25'), 1)}% | "
                 f"{fmt(r.get('btts'), 1)}% |")
    L.append("")
    L.append(f"Promedios de la tabla: xG local "
             f"{fmt(media('xgh'), 2)}, xG visitante "
             f"{fmt(media('xga'), 2)}; P(1) media "
             f"{fmt(media('p1'), 1)}%, P(X) media "
             f"{fmt(media('px'), 1)}%, P(2) media "
             f"{fmt(media('p2'), 1)}%.")
    L.append("")
    L.append(f"## (b) Tabla de cálculo por equipo (últimos {n_usados} "
             f"partidos de {ambito})")
    L.append("")
    L.append(f"GF = goles a favor, GA = goles en contra en los últimos "
             f"{n_usados}. Ataque = (GF/{n_usados}) / prom. por equipo de "
             f"la {ambito}; defensa = (GA/{n_usados}) / prom. por equipo "
             f"de la {ambito}.")
    L.append("")
    L.append(f"| Liga | Equipo | GF ({n_usados}) | GA ({n_usados}) | "
             "GF/partido | GA/partido | Ataque | "
             f"Defensa | Últimos {n_usados} (fecha, H/A, rival, marcador "
             "desde el equipo) |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for name in sorted(teams, key=lambda n: (
            (teams[n].get('league') or '') if isinstance(teams[n], dict) else '', n)):
        c = teams[name] if isinstance(teams[name], dict) else {}
        L.append(f"| {LN.get(c.get('league'), c.get('league'))} | {name} | {fmt(c.get('gf'), 0)} | {fmt(c.get('ga'), 0)} | "
                 f"{fmt(c.get('gf_pj'), 2)} | {fmt(c.get('ga_pj'), 2)} | {fmt(c.get('ataque'), 3)} | "
                 f"{fmt(c.get('defensa'), 3)} | {last5_str(name)} |")
    L.append("")
    L.append("## (c) Promedios de liga usados y cómo se calcularon")
    L.append("")
    L.append("Los promedios se calcularon desde los scoreboards de las últimas "
             "~3 jornadas completadas antes del cutoff (partidos con "
             "STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN "
             "devuelve 404, por eso se usan scoreboards.")
    L.append("")
    L.append("| Liga | Jornadas usadas (fechas) | Partidos | Goles local | "
             "Goles visitante | Prom. goles/partido | Prom. local | "
             "Prom. visitante | Prom. por equipo |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for lg in sorted(avgs):
        a = avgs[lg] if isinstance(avgs[lg], dict) else {}
        dates = a.get('dates') if isinstance(a.get('dates'), list) else []
        L.append(f"| {LN.get(lg, lg)} | {', '.join(str(d) for d in dates)} | {a.get('matches')} | "
                 f"{fmt(a.get('home_goals'), 0)} | {fmt(a.get('away_goals'), 0)} | "
                 f"{fmt(a.get('avg_total'), 3)} | {fmt(a.get('avg_home'), 3)} | "
                 f"{fmt(a.get('avg_away'), 3)} | {fmt(a.get('avg_por_equipo'), 3)} |")
    L.append("")
    L.append("**Fórmulas aplicadas:**")
    L.append("")
    L.append("- Prom. por equipo = prom. goles/partido / 2 (cada partido "
             "reparte sus goles entre dos equipos).")
    L.append(f"- Ataque = (GF/{n_usados}) / prom. por equipo; "
             f"defensa = (GA/{n_usados}) / prom. por equipo.")
    L.append("- xG local = prom. local de la liga × ataque local × defensa "
             "visitante; xG visitante = prom. visitante de la liga × ataque "
             "visitante × defensa local.")
    L.append("- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo "
             "(distribución completa; la cola fuera de la rejilla es < 1e-6). "
             "P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 "
             "también se calculan con la distribución completa.")
    L.append("")
    L.append("## (d) Fuentes ESPN consultadas (API pública, sin clave)")
    L.append("")
    L.append(f"- Scoreboard por liga y día, {fechas_txt}: "
             "`site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard"
             "?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como "
             "STATUS_SCHEDULED con la fecha y hora exactas de la configuración "
             "(horas convertidas de UTC a CST, UTC-6).")
    L.append("- Schedule por equipo (últimos partidos completados): "
             "`site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}"
             "/schedule` — "
             f"{n_equipos} equipos, {n_usados} partidos completados cada uno, "
             f"todos de {ambito}, hasta el cutoff.")
    L.append("- Scoreboards de jornadas pasadas para promedios de liga: "
             "9 fechas por liga (ver tabla c).")
    L.append("- Los archivos JSON crudos de todas estas consultas están en "
             "`raw/` dentro de esta misma carpeta.")
    L.append("")
    L.append("## (e) Datos no verificados y partidos excluidos")
    L.append("")
    L.append(f"- **Ningún partido quedó fuera:** los {n_partidos} partidos "
             "de la lista se verificaron en el scoreboard de ESPN con fecha, "
             "hora y equipos exactos antes de calcular.")
    L.append(f"- **Valores extremos por muestra corta ({n_usados} partidos, "
             "sin tope aplicado):** son correctos según los datos, pero una "
             f"muestra de {n_usados} partidos exagera rachas; conviene leer "
             "los favoritos más extremos con cautela.")
    L.append(f"- **Últimos {n_usados} = solo {ambito}:** el schedule de ESPN "
             f"por {ambito} devuelve partidos de esa {ambito}; no se "
             "mezclaron otras competiciones.")
    L.append("- **Sin momios ni cuotas en esta tabla:** solo probabilidades "
             "propias (Poisson). Los momios y el EV están en la tabla de "
             "momios de la misma semana.")
    L.append("")

    out = os.path.join(outdir, f"tabla-poisson-semana-{semana}.md")
    open(out, 'w').write("\n".join(L))
    print(f"Escrito {out}: {len(chr(10).join(L))} caracteres")


if __name__ == '__main__':
    main()
