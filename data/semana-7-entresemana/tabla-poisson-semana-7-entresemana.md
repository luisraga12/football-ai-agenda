# Tabla de probabilidades Poisson — Semana 7 entre semana (Football AI Agenda)

**Partidos:** 2026-12-28 al 2026-12-31, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-27. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-27.

## (a) Tabla de los 16 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | 12:00 | Portuguese Primeira Liga | Maritimo | Braga | 0.89 | 2.30 | 13.0% | 18.0% | 69.0% | 61.9% | 53.2% |
| 2026-12-28 | 12:45 | Portuguese Primeira Liga | Gil Vicente | Arouca | 0.94 | 0.64 | 40.9% | 35.0% | 24.1% | 21.2% | 28.9% |
| 2026-12-28 | 14:45 | Portuguese Primeira Liga | FC Porto | C.D. Nacional | 1.74 | 0.92 | 56.8% | 23.5% | 19.7% | 49.8% | 49.7% |
| 2026-12-29 | 12:45 | Portuguese Primeira Liga | Casa Pia | FC Famalicao | 1.23 | 1.24 | 36.1% | 27.2% | 36.8% | 44.9% | 50.3% |
| 2026-12-29 | 13:30 | Premier League | Hull City | Leeds United | 0.96 | 0.54 | 44.5% | 35.5% | 20.0% | 19.0% | 25.7% |
| 2026-12-29 | 13:30 | Premier League | Tottenham Hotspur | Brighton & Hove Albion | 0.11 | 1.61 | 2.3% | 21.1% | 76.6% | 24.9% | 8.3% |
| 2026-12-29 | 14:15 | Premier League | Everton | Manchester City | 0.82 | 2.69 | 8.9% | 14.3% | 76.8% | 68.2% | 52.2% |
| 2026-12-29 | 14:45 | Portuguese Primeira Liga | Benfica | Sporting CP | 2.12 | 1.52 | 51.6% | 20.9% | 27.6% | 70.5% | 68.8% |
| 2026-12-30 | 13:30 | Premier League | Coventry City | Brentford | 0.82 | 1.75 | 17.3% | 23.3% | 59.4% | 47.4% | 46.3% |
| 2026-12-30 | 13:30 | Premier League | Crystal Palace | AFC Bournemouth | 1.97 | 0.48 | 73.0% | 18.9% | 8.1% | 44.5% | 33.1% |
| 2026-12-30 | 13:30 | Premier League | Fulham | Arsenal | 0.49 | 3.23 | 3.0% | 8.1% | 88.9% | 71.8% | 37.4% |
| 2026-12-30 | 13:30 | Premier League | Manchester United | Sunderland | 1.48 | 1.72 | 33.2% | 23.2% | 43.5% | 62.0% | 63.4% |
| 2026-12-30 | 13:30 | Premier League | Newcastle United | Nottingham Forest | 1.64 | 0.67 | 60.8% | 24.2% | 15.0% | 40.8% | 39.5% |
| 2026-12-30 | 14:15 | Premier League | Aston Villa | Liverpool | 2.47 | 0.54 | 79.8% | 14.1% | 6.2% | 57.8% | 38.1% |
| 2026-12-30 | 14:15 | Premier League | Ipswich Town | Chelsea | 0.19 | 3.26 | 0.9% | 5.5% | 93.6% | 66.9% | 16.8% |
| 2026-12-30 | 14:15 | Portuguese Primeira Liga | Estoril | Alverca | 0.63 | 2.03 | 10.4% | 19.3% | 70.4% | 49.5% | 40.4% |

Promedios de la tabla: xG local 1.16, xG visitante 1.57; P(1) media 33.3%, P(X) media 20.7%, P(2) media 46.0%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Premier League | AFC Bournemouth | 2 | 8 | 0.40 | 1.60 | 0.272 | 1.086 | 12-26 A vs Tottenham Hotspur 0-1; 12-19 H vs Coventry City 1-1; 12-13 A vs Arsenal 1-4; 12-05 H vs Hull City 0-2; 12-02 H vs Brighton & Hove Albion 0-0 |
| Premier League | Arsenal | 10 | 6 | 2.00 | 1.20 | 1.358 | 0.815 | 12-27 A vs Crystal Palace 1-1; 12-20 H vs Manchester United 3-2; 12-13 H vs AFC Bournemouth 4-1; 12-06 A vs Tottenham Hotspur 1-1; 12-02 A vs Brentford 1-1 |
| Premier League | Aston Villa | 15 | 4 | 3.00 | 0.80 | 2.037 | 0.543 | 12-26 H vs Leeds United 2-0; 12-21 A vs Chelsea 2-0; 12-13 A vs Coventry City 6-0; 12-05 H vs Crystal Palace 3-3; 12-02 H vs Everton 2-1 |
| Premier League | Brentford | 5 | 6 | 1.00 | 1.20 | 0.679 | 0.815 | 12-26 A vs Ipswich Town 0-0; 12-19 H vs Newcastle United 1-4; 12-12 A vs Fulham 2-0; 12-05 H vs Manchester City 1-1; 12-02 H vs Arsenal 1-1 |
| Premier League | Brighton & Hove Albion | 10 | 1 | 2.00 | 0.20 | 1.358 | 0.136 | 12-26 A vs Fulham 4-0; 12-20 H vs Ipswich Town 4-0; 12-13 H vs Everton 2-1; 12-05 A vs Nottingham Forest 0-0; 12-02 A vs AFC Bournemouth 0-0 |
| Premier League | Chelsea | 11 | 7 | 2.20 | 1.40 | 1.494 | 0.950 | 12-27 A vs Coventry City 3-1; 12-21 H vs Aston Villa 0-2; 12-12 A vs Manchester City 3-3; 12-05 H vs Liverpool 3-0; 12-02 H vs Crystal Palace 2-1 |
| Premier League | Coventry City | 5 | 13 | 1.00 | 2.60 | 0.679 | 1.765 | 12-27 H vs Chelsea 1-3; 12-19 A vs AFC Bournemouth 1-1; 12-13 H vs Aston Villa 0-6; 12-05 A vs Manchester United 1-3; 12-01 H vs Ipswich Town 2-0 |
| Premier League | Crystal Palace | 9 | 9 | 1.80 | 1.80 | 1.222 | 1.222 | 12-27 H vs Arsenal 1-1; 12-20 A vs Sunderland 2-2; 12-13 H vs Manchester United 2-1; 12-05 A vs Aston Villa 3-3; 12-02 A vs Chelsea 1-2 |
| Premier League | Everton | 5 | 10 | 1.00 | 2.00 | 0.679 | 1.358 | 12-26 H vs Sunderland 0-2; 12-20 A vs Nottingham Forest 1-2; 12-13 A vs Brighton & Hove Albion 1-2; 12-06 H vs Fulham 2-2; 12-02 A vs Aston Villa 1-2 |
| Premier League | Fulham | 3 | 12 | 0.60 | 2.40 | 0.407 | 1.629 | 12-26 H vs Brighton & Hove Albion 0-4; 12-19 A vs Leeds United 0-3; 12-12 H vs Brentford 0-2; 12-06 A vs Everton 2-2; 12-03 A vs Tottenham Hotspur 1-1 |
| Premier League | Hull City | 7 | 4 | 1.40 | 0.80 | 0.950 | 0.543 | 12-26 H vs Liverpool 1-1; 12-19 A vs Manchester City 1-2; 12-14 H vs Tottenham Hotspur 2-0; 12-05 A vs AFC Bournemouth 2-0; 12-02 H vs Nottingham Forest 1-1 |
| Premier League | Ipswich Town | 1 | 11 | 0.20 | 2.20 | 0.136 | 1.494 | 12-26 H vs Brentford 0-0; 12-20 A vs Brighton & Hove Albion 0-4; 12-12 H vs Newcastle United 0-3; 12-05 A vs Leeds United 1-2; 12-01 A vs Coventry City 0-2 |
| Premier League | Leeds United | 5 | 5 | 1.00 | 1.00 | 0.679 | 0.679 | 12-26 A vs Aston Villa 0-2; 12-19 H vs Fulham 3-0; 12-12 A vs Liverpool 0-0; 12-05 H vs Ipswich Town 2-1; 12-02 A vs Manchester City 0-2 |
| Premier League | Liverpool | 5 | 6 | 1.00 | 1.20 | 0.679 | 0.815 | 12-26 A vs Hull City 1-1; 12-19 H vs Tottenham Hotspur 2-1; 12-12 H vs Leeds United 0-0; 12-05 A vs Chelsea 0-3; 12-02 H vs Sunderland 2-1 |
| Premier League | Manchester City | 10 | 6 | 2.00 | 1.20 | 1.358 | 0.815 | 12-26 A vs Newcastle United 2-1; 12-19 H vs Hull City 2-1; 12-12 H vs Chelsea 3-3; 12-05 A vs Brentford 1-1; 12-02 H vs Leeds United 2-0 |
| Premier League | Manchester United | 9 | 8 | 1.80 | 1.60 | 1.222 | 1.086 | 12-27 H vs Nottingham Forest 2-0; 12-20 A vs Arsenal 2-3; 12-13 A vs Crystal Palace 1-2; 12-05 H vs Coventry City 3-1; 12-02 A vs Newcastle United 1-2 |
| Premier League | Newcastle United | 10 | 5 | 2.00 | 1.00 | 1.358 | 0.679 | 12-26 H vs Manchester City 1-2; 12-19 A vs Brentford 4-1; 12-12 A vs Ipswich Town 3-0; 12-06 H vs Sunderland 0-1; 12-02 H vs Manchester United 2-1 |
| Premier League | Nottingham Forest | 5 | 6 | 1.00 | 1.20 | 0.679 | 0.815 | 12-27 A vs Manchester United 0-2; 12-20 H vs Everton 2-1; 12-13 A vs Sunderland 2-2; 12-05 H vs Brighton & Hove Albion 0-0; 12-02 A vs Hull City 1-1 |
| Premier League | Sunderland | 8 | 6 | 1.60 | 1.20 | 1.086 | 0.815 | 12-26 A vs Everton 2-0; 12-20 H vs Crystal Palace 2-2; 12-13 H vs Nottingham Forest 2-2; 12-06 A vs Newcastle United 1-0; 12-02 A vs Liverpool 1-2 |
| Premier League | Tottenham Hotspur | 4 | 6 | 0.80 | 1.20 | 0.543 | 0.815 | 12-26 H vs AFC Bournemouth 1-0; 12-19 A vs Liverpool 1-2; 12-14 A vs Hull City 0-2; 12-06 H vs Arsenal 1-1; 12-03 H vs Fulham 1-1 |
| Portuguese Primeira Liga | Alverca | 8 | 7 | 1.60 | 1.40 | 0.907 | 0.794 | 12-19 H vs Gil Vicente 0-1; 12-13 A vs Vitória de Guimaraes 1-2; 12-07 H vs Moreirense 4-2; 11-28 A vs Académico de Viseu 2-1; 11-07 H vs Casa Pia 1-1 |
| Portuguese Primeira Liga | Arouca | 4 | 6 | 0.80 | 1.20 | 0.454 | 0.681 | 12-19 H vs Casa Pia 1-1; 12-11 A vs Académico de Viseu 1-1; 12-05 A vs Braga 2-3; 11-28 H vs Rio Ave 0-0; 11-06 A vs FC Famalicao 0-1 |
| Portuguese Primeira Liga | Benfica | 19 | 6 | 3.80 | 1.20 | 2.155 | 0.681 | 12-21 A vs Rio Ave 5-2; 12-14 H vs Braga 3-2; 12-05 A vs C.D. Nacional 4-0; 11-30 H vs FC Famalicao 4-0; 11-08 A vs Estrela 3-2 |
| Portuguese Primeira Liga | Braga | 10 | 8 | 2.00 | 1.60 | 1.134 | 0.907 | 12-22 H vs Académico de Viseu 3-2; 12-14 A vs Benfica 2-3; 12-05 H vs Arouca 3-2; 11-30 A vs Casa Pia 1-1; 11-08 A vs Rio Ave 1-0 |
| Portuguese Primeira Liga | C.D. Nacional | 5 | 6 | 1.00 | 1.20 | 0.567 | 0.681 | 12-20 H vs Moreirense 1-1; 12-13 A vs Casa Pia 1-0; 12-05 H vs Benfica 0-4; 11-27 A vs Maritimo 2-1; 11-08 H vs Académico de Viseu 1-0 |
| Portuguese Primeira Liga | Casa Pia | 5 | 6 | 1.00 | 1.20 | 0.567 | 0.681 | 12-19 A vs Arouca 1-1; 12-13 H vs C.D. Nacional 0-1; 12-06 A vs Rio Ave 2-2; 11-30 H vs Braga 1-1; 11-07 A vs Alverca 1-1 |
| Portuguese Primeira Liga | Estoril | 4 | 11 | 0.80 | 2.20 | 0.454 | 1.248 | 12-22 A vs Sporting CP 1-3; 12-12 H vs Santa Clara 2-0; 12-06 H vs Vitória de Guimaraes 0-0; 11-29 A vs Gil Vicente 1-4; 10-31 A vs FC Porto 0-4 |
| Portuguese Primeira Liga | FC Famalicao | 9 | 11 | 1.80 | 2.20 | 1.021 | 1.248 | 12-21 H vs FC Porto 3-4; 12-13 A vs Moreirense 2-2; 12-06 H vs Académico de Viseu 3-1; 11-30 A vs Benfica 0-4; 11-06 H vs Arouca 1-0 |
| Portuguese Primeira Liga | FC Porto | 13 | 8 | 2.60 | 1.60 | 1.475 | 0.907 | 12-21 A vs FC Famalicao 4-3; 12-13 H vs Estrela 3-2; 12-05 A vs Santa Clara 2-2; 11-29 H vs Sporting CP 2-0; 11-08 A vs Vitória de Guimaraes 2-1 |
| Portuguese Primeira Liga | Gil Vicente | 7 | 7 | 1.40 | 1.40 | 0.794 | 0.794 | 12-19 A vs Alverca 1-0; 12-12 H vs Sporting CP 0-4; 12-06 A vs Estrela 0-1; 11-29 H vs Estoril 4-1; 11-08 A vs Santa Clara 2-1 |
| Portuguese Primeira Liga | Maritimo | 5 | 10 | 1.00 | 2.00 | 0.567 | 1.134 | 12-20 A vs Estrela 1-1; 12-12 H vs Rio Ave 1-2; 12-04 A vs Sporting CP 2-3; 11-27 H vs C.D. Nacional 1-2; 11-01 H vs Santa Clara 0-2 |
| Portuguese Primeira Liga | Sporting CP | 11 | 5 | 2.20 | 1.00 | 1.248 | 0.567 | 12-22 H vs Estoril 3-1; 12-12 A vs Gil Vicente 4-0; 12-04 H vs Maritimo 3-2; 11-29 A vs FC Porto 0-2; 11-07 H vs Moreirense 1-0 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206, 20261212 | 9 | 19 | 8 | 3.000 | 2.111 | 0.889 | 1.500 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261129, 20261201, 20261202, 20261205, 20261206, 20261208, 20261209, 20261213, 20261216 | 14 | 20 | 15 | 2.500 | 1.429 | 1.071 | 1.250 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261205, 20261206, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221, 20261226 | 37 | 55 | 54 | 2.946 | 1.486 | 1.459 | 1.473 |
| LaLiga | 20261207, 20261209, 20261211, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221 | 22 | 39 | 33 | 3.273 | 1.773 | 1.500 | 1.636 |
| Ligue 1 | 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213 | 27 | 39 | 37 | 2.815 | 1.444 | 1.370 | 1.407 |
| Bundesliga | 20261204, 20261205, 20261206, 20261211, 20261212, 20261213, 20261218, 20261219, 20261220 | 27 | 53 | 45 | 3.630 | 1.963 | 1.667 | 1.815 |
| Greek Super League | 20261206, 20261207, 20261212, 20261213, 20261214, 20261216, 20261219, 20261220, 20261223 | 22 | 38 | 26 | 2.909 | 1.727 | 1.182 | 1.455 |
| Serie A | 20261206, 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219, 20261220 | 26 | 42 | 43 | 3.269 | 1.615 | 1.654 | 1.635 |
| Liga MX | 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206, 20261210, 20261213 | 11 | 17 | 15 | 2.909 | 1.545 | 1.364 | 1.455 |
| Eredivisie | 20261129, 20261204, 20261205, 20261206, 20261212, 20261213, 20261218, 20261219, 20261220 | 30 | 44 | 39 | 2.767 | 1.467 | 1.300 | 1.383 |
| Portuguese Primeira Liga | 20261207, 20261211, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221, 20261222 | 19 | 33 | 34 | 3.526 | 1.737 | 1.789 | 1.763 |
| Turkish Super Lig | 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219, 20261220, 20261221 | 19 | 25 | 23 | 2.526 | 1.316 | 1.211 | 1.263 |
| Champions League |  | 0 | 0 | 0 | 2.985 | 1.633 | 1.352 | 1.492 |
| Europa League |  | 0 | 0 | 0 | 2.985 | 1.633 | 1.352 | 1.492 |
| MLS | 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206, 20261212, 20261218 | 19 | 37 | 16 | 2.789 | 1.947 | 0.842 | 1.395 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-28 al 2026-12-31: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 32 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 16 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
