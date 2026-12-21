# Tabla de probabilidades Poisson — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-24. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-24.

## (a) Tabla de los 11 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | 06:30 | Premier League | Aston Villa | Leeds United | 1.06 | 1.12 | 33.7% | 29.3% | 37.0% | 37.2% | 44.1% |
| 2026-12-26 | 09:00 | Premier League | Everton | Sunderland | 1.30 | 1.26 | 37.6% | 26.6% | 35.8% | 47.3% | 52.2% |
| 2026-12-26 | 09:00 | Premier League | Fulham | Brighton & Hove Albion | 0.22 | 1.40 | 5.5% | 26.3% | 68.2% | 22.2% | 14.7% |
| 2026-12-26 | 09:00 | Premier League | Ipswich Town | Brentford | 0.49 | 2.74 | 4.4% | 11.3% | 84.3% | 62.6% | 36.1% |
| 2026-12-26 | 09:00 | Premier League | Tottenham Hotspur | AFC Bournemouth | 1.08 | 0.56 | 48.1% | 32.9% | 18.9% | 22.9% | 28.5% |
| 2026-12-26 | 11:30 | Premier League | Hull City | Liverpool | 1.46 | 0.59 | 58.7% | 26.5% | 14.8% | 33.7% | 34.1% |
| 2026-12-26 | 14:00 | Premier League | Newcastle United | Manchester City | 1.90 | 0.70 | 65.8% | 21.1% | 13.0% | 48.2% | 42.9% |
| 2026-12-27 | 08:00 | Premier League | Coventry City | Chelsea | 1.19 | 3.35 | 9.6% | 12.0% | 78.3% | 83.1% | 67.2% |
| 2026-12-27 | 09:30 | Portuguese Primeira Liga | Santa Clara | Estrela | 1.13 | 1.30 | 32.3% | 27.3% | 40.4% | 44.0% | 49.4% |
| 2026-12-27 | 10:30 | Premier League | Manchester United | Nottingham Forest | 1.14 | 2.25 | 18.2% | 19.4% | 62.3% | 65.8% | 60.8% |
| 2026-12-27 | 13:00 | Premier League | Crystal Palace | Arsenal | 1.90 | 2.83 | 25.1% | 17.4% | 57.5% | 85.1% | 80.0% |

Promedios de la tabla: xG local 1.17, xG visitante 1.65; P(1) media 30.8%, P(X) media 22.7%, P(2) media 46.4%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Premier League | AFC Bournemouth | 4 | 8 | 0.80 | 1.60 | 0.505 | 1.011 | 12-19 H vs Coventry City 1-1; 12-13 A vs Arsenal 1-4; 12-05 H vs Hull City 0-2; 12-02 H vs Brighton & Hove Albion 0-0; 11-29 A vs Fulham 2-1 |
| Premier League | Arsenal | 11 | 7 | 2.20 | 1.40 | 1.389 | 0.884 | 12-20 H vs Manchester United 3-2; 12-13 H vs AFC Bournemouth 4-1; 12-06 A vs Tottenham Hotspur 1-1; 12-02 A vs Brentford 1-1; 11-29 H vs Manchester City 2-2 |
| Premier League | Aston Villa | 13 | 6 | 2.60 | 1.20 | 1.642 | 0.758 | 12-13 A vs Coventry City 6-0; 12-05 H vs Crystal Palace 3-3; 12-02 H vs Everton 2-1; 11-28 A vs Ipswich Town 2-2; 11-21 H vs Sunderland 0-0 |
| Premier League | Brentford | 9 | 6 | 1.80 | 1.20 | 1.137 | 0.758 | 12-19 H vs Newcastle United 1-4; 12-12 A vs Fulham 2-0; 12-05 H vs Manchester City 1-1; 12-02 H vs Arsenal 1-1; 11-28 A vs Manchester United 4-0 |
| Premier League | Brighton & Hove Albion | 6 | 2 | 1.20 | 0.40 | 0.758 | 0.253 | 12-20 H vs Ipswich Town 4-0; 12-13 H vs Everton 2-1; 12-05 A vs Nottingham Forest 0-0; 12-02 A vs AFC Bournemouth 0-0; 11-29 H vs Newcastle United 0-1 |
| Premier League | Chelsea | 11 | 11 | 2.20 | 2.20 | 1.389 | 1.389 | 12-12 A vs Manchester City 3-3; 12-05 H vs Liverpool 3-0; 12-02 H vs Crystal Palace 2-1; 11-27 A vs Nottingham Forest 2-3; 11-21 H vs Leeds United 1-4 |
| Premier League | Coventry City | 4 | 13 | 0.80 | 2.60 | 0.505 | 1.642 | 12-19 A vs AFC Bournemouth 1-1; 12-13 H vs Aston Villa 0-6; 12-05 A vs Manchester United 1-3; 12-01 H vs Ipswich Town 2-0; 11-28 A vs Leeds United 0-3 |
| Premier League | Crystal Palace | 10 | 11 | 2.00 | 2.20 | 1.263 | 1.389 | 12-20 A vs Sunderland 2-2; 12-13 H vs Manchester United 2-1; 12-05 A vs Aston Villa 3-3; 12-02 A vs Chelsea 1-2; 11-29 H vs Hull City 2-3 |
| Premier League | Everton | 6 | 9 | 1.20 | 1.80 | 0.758 | 1.137 | 12-20 A vs Nottingham Forest 1-2; 12-13 A vs Brighton & Hove Albion 1-2; 12-06 H vs Fulham 2-2; 12-02 A vs Aston Villa 1-2; 11-29 H vs Liverpool 1-1 |
| Premier League | Fulham | 4 | 10 | 0.80 | 2.00 | 0.505 | 1.263 | 12-19 A vs Leeds United 0-3; 12-12 H vs Brentford 0-2; 12-06 A vs Everton 2-2; 12-03 A vs Tottenham Hotspur 1-1; 11-29 H vs AFC Bournemouth 1-2 |
| Premier League | Hull City | 9 | 5 | 1.80 | 1.00 | 1.137 | 0.632 | 12-19 A vs Manchester City 1-2; 12-14 H vs Tottenham Hotspur 2-0; 12-05 A vs AFC Bournemouth 2-0; 12-02 H vs Nottingham Forest 1-1; 11-29 A vs Crystal Palace 3-2 |
| Premier League | Ipswich Town | 3 | 13 | 0.60 | 2.60 | 0.379 | 1.642 | 12-20 A vs Brighton & Hove Albion 0-4; 12-12 H vs Newcastle United 0-3; 12-05 A vs Leeds United 1-2; 12-01 A vs Coventry City 0-2; 11-28 H vs Aston Villa 2-2 |
| Premier League | Leeds United | 8 | 3 | 1.60 | 0.60 | 1.011 | 0.379 | 12-19 H vs Fulham 3-0; 12-12 A vs Liverpool 0-0; 12-05 H vs Ipswich Town 2-1; 12-02 A vs Manchester City 0-2; 11-28 H vs Coventry City 3-0 |
| Premier League | Liverpool | 5 | 6 | 1.00 | 1.20 | 0.632 | 0.758 | 12-19 H vs Tottenham Hotspur 2-1; 12-12 H vs Leeds United 0-0; 12-05 A vs Chelsea 0-3; 12-02 H vs Sunderland 2-1; 11-29 A vs Everton 1-1 |
| Premier League | Manchester City | 10 | 7 | 2.00 | 1.40 | 1.263 | 0.884 | 12-19 H vs Hull City 2-1; 12-12 H vs Chelsea 3-3; 12-05 A vs Brentford 1-1; 12-02 H vs Leeds United 2-0; 11-29 A vs Arsenal 2-2 |
| Premier League | Manchester United | 7 | 12 | 1.40 | 2.40 | 0.884 | 1.516 | 12-20 A vs Arsenal 2-3; 12-13 A vs Crystal Palace 1-2; 12-05 H vs Coventry City 3-1; 12-02 A vs Newcastle United 1-2; 11-28 H vs Brentford 0-4 |
| Premier League | Newcastle United | 10 | 3 | 2.00 | 0.60 | 1.263 | 0.379 | 12-19 A vs Brentford 4-1; 12-12 A vs Ipswich Town 3-0; 12-06 H vs Sunderland 0-1; 12-02 H vs Manchester United 2-1; 11-29 A vs Brighton & Hove Albion 1-0 |
| Premier League | Nottingham Forest | 8 | 6 | 1.60 | 1.20 | 1.011 | 0.758 | 12-20 H vs Everton 2-1; 12-13 A vs Sunderland 2-2; 12-05 H vs Brighton & Hove Albion 0-0; 12-02 A vs Hull City 1-1; 11-27 H vs Chelsea 3-2 |
| Premier League | Sunderland | 6 | 8 | 1.20 | 1.60 | 0.758 | 1.011 | 12-20 H vs Crystal Palace 2-2; 12-13 H vs Nottingham Forest 2-2; 12-06 A vs Newcastle United 1-0; 12-02 A vs Liverpool 1-2; 11-29 H vs Tottenham Hotspur 0-2 |
| Premier League | Tottenham Hotspur | 5 | 6 | 1.00 | 1.20 | 0.632 | 0.758 | 12-19 A vs Liverpool 1-2; 12-14 A vs Hull City 0-2; 12-06 H vs Arsenal 1-1; 12-03 H vs Fulham 1-1; 11-29 A vs Sunderland 2-0 |
| Portuguese Primeira Liga | Estrela | 7 | 8 | 1.40 | 1.60 | 0.878 | 1.004 | 12-20 H vs Maritimo 1-1; 12-13 A vs FC Porto 2-3; 12-06 H vs Gil Vicente 1-0; 11-28 A vs Vitória de Guimaraes 1-1; 11-08 H vs Benfica 2-3 |
| Portuguese Primeira Liga | Santa Clara | 6 | 7 | 1.20 | 1.40 | 0.753 | 0.878 | 12-20 H vs Vitória de Guimaraes 1-1; 12-12 A vs Estoril 0-2; 12-05 H vs FC Porto 2-2; 11-28 A vs Moreirense 2-0; 11-08 H vs Gil Vicente 1-2 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206, 20261212 | 9 | 19 | 8 | 3.000 | 2.111 | 0.889 | 1.500 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261129, 20261201, 20261202, 20261205, 20261206, 20261208, 20261209, 20261213, 20261216 | 14 | 20 | 15 | 2.500 | 1.429 | 1.071 | 1.250 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261203, 20261205, 20261206, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221 | 30 | 51 | 44 | 3.167 | 1.700 | 1.467 | 1.583 |
| LaLiga | 20261207, 20261209, 20261211, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221 | 21 | 37 | 32 | 3.286 | 1.762 | 1.524 | 1.643 |
| Ligue 1 | 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213 | 27 | 39 | 37 | 2.815 | 1.444 | 1.370 | 1.407 |
| Bundesliga | 20261204, 20261205, 20261206, 20261211, 20261212, 20261213, 20261218, 20261219, 20261220 | 27 | 53 | 45 | 3.630 | 1.963 | 1.667 | 1.815 |
| Greek Super League | 20261206, 20261207, 20261212, 20261213, 20261214, 20261216, 20261219, 20261220, 20261223 | 21 | 37 | 25 | 2.952 | 1.762 | 1.190 | 1.476 |
| Serie A | 20261206, 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219, 20261220 | 26 | 42 | 43 | 3.269 | 1.615 | 1.654 | 1.635 |
| Liga MX | 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206, 20261210, 20261213 | 11 | 17 | 15 | 2.909 | 1.545 | 1.364 | 1.455 |
| Eredivisie | 20261129, 20261204, 20261205, 20261206, 20261212, 20261213, 20261218, 20261219, 20261220 | 30 | 44 | 39 | 2.767 | 1.467 | 1.300 | 1.383 |
| Portuguese Primeira Liga | 20261207, 20261211, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221, 20261222 | 16 | 24 | 27 | 3.188 | 1.500 | 1.688 | 1.594 |
| Turkish Super Lig | 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219, 20261220, 20261221 | 19 | 25 | 23 | 2.526 | 1.316 | 1.211 | 1.263 |
| MLS | 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206, 20261212, 20261218 | 19 | 37 | 16 | 2.789 | 1.947 | 0.842 | 1.395 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-25 al 2026-12-27: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 22 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 11 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
