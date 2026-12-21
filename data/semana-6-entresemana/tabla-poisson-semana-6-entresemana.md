# Tabla de probabilidades Poisson — Semana 6 entre semana (Football AI Agenda)

**Partidos:** 2026-12-21 al 2026-12-24, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-20. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-20.

## (a) Tabla de los 8 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | 11:00 | Turkish Super Lig | Trabzonspor | Kocaelispor | 1.28 | 0.67 | 51.3% | 29.3% | 19.4% | 31.0% | 35.2% |
| 2026-12-21 | 12:45 | Portuguese Primeira Liga | Rio Ave | Benfica | 0.50 | 2.18 | 7.1% | 16.6% | 76.3% | 50.2% | 34.9% |
| 2026-12-21 | 14:00 | Premier League | Chelsea | Aston Villa | 2.04 | 3.68 | 18.0% | 13.8% | 68.2% | 92.4% | 84.7% |
| 2026-12-21 | 14:00 | LaLiga | Athletic Club | Real Betis | 2.09 | 1.16 | 58.7% | 20.8% | 20.6% | 63.1% | 60.3% |
| 2026-12-21 | 14:45 | Portuguese Primeira Liga | FC Famalicao | FC Porto | 0.75 | 3.15 | 5.6% | 10.5% | 83.9% | 74.7% | 50.5% |
| 2026-12-22 | 12:45 | Portuguese Primeira Liga | Braga | Académico de Viseu | 2.00 | 0.73 | 67.3% | 20.1% | 12.6% | 51.3% | 44.7% |
| 2026-12-22 | 14:45 | Portuguese Primeira Liga | Sporting CP | Estoril | 2.75 | 0.39 | 86.4% | 10.4% | 3.3% | 60.7% | 30.1% |
| 2026-12-23 | 12:00 | Greek Super League | Olympiacos | AEK Athens | 0.84 | 1.11 | 27.6% | 30.9% | 41.5% | 31.0% | 38.2% |

Promedios de la tabla: xG local 1.53, xG visitante 1.63; P(1) media 40.2%, P(X) media 19.0%, P(2) media 40.7%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Premier League | Aston Villa | 13 | 6 | 2.60 | 1.20 | 1.838 | 0.848 | 12-13 A vs Coventry City 6-0; 12-05 H vs Crystal Palace 3-3; 12-02 H vs Everton 2-1; 11-28 A vs Ipswich Town 2-2; 11-21 H vs Sunderland 0-0 |
| Premier League | Chelsea | 11 | 11 | 2.20 | 2.20 | 1.556 | 1.556 | 12-12 A vs Manchester City 3-3; 12-05 H vs Liverpool 3-0; 12-02 H vs Crystal Palace 2-1; 11-27 A vs Nottingham Forest 2-3; 11-21 H vs Leeds United 1-4 |
| LaLiga | Athletic Club | 11 | 6 | 2.20 | 1.20 | 1.187 | 0.647 | 12-13 A vs Deportivo 1-1; 12-09 A vs Rayo Vallecano 5-0; 12-06 H vs Real Madrid 1-1; 11-28 A vs Málaga 4-3; 11-20 H vs Espanyol 0-1 |
| LaLiga | Real Betis | 10 | 8 | 2.00 | 1.60 | 1.079 | 0.863 | 12-12 H vs Racing Santander 1-1; 12-06 A vs Atlético Madrid 6-5; 11-28 H vs Rayo Vallecano 0-1; 11-21 A vs Sevilla 1-1; 11-08 A vs Elche 2-0 |
| Greek Super League | AEK Athens | 11 | 2 | 2.20 | 0.40 | 1.467 | 0.267 | 12-20 A vs Aris 0-0; 12-16 A vs Atromitos 3-0; 12-13 H vs Volos NFC 4-0; 11-29 H vs PAOK 3-2; 11-21 A vs Kalamata 1-0 |
| Greek Super League | Olympiacos | 15 | 4 | 3.00 | 0.80 | 2.000 | 0.533 | 12-20 H vs Panetolikos 4-0; 12-13 A vs Atromitos 2-1; 11-29 A vs Aris 2-0; 11-22 H vs Iraklis 6-2; 11-08 H vs PAOK 1-1 |
| Portuguese Primeira Liga | Académico de Viseu | 5 | 8 | 1.00 | 1.60 | 0.615 | 0.985 | 12-11 H vs Arouca 1-1; 12-06 A vs FC Famalicao 1-3; 11-28 H vs Alverca 1-2; 11-08 A vs C.D. Nacional 0-1; 11-01 H vs Rio Ave 2-1 |
| Portuguese Primeira Liga | Benfica | 15 | 4 | 3.00 | 0.80 | 1.846 | 0.492 | 12-14 H vs Braga 3-2; 12-05 A vs C.D. Nacional 4-0; 11-30 H vs FC Famalicao 4-0; 11-08 A vs Estrela 3-2; 11-02 H vs Alverca 1-0 |
| Portuguese Primeira Liga | Braga | 10 | 6 | 2.00 | 1.20 | 1.231 | 0.738 | 12-14 A vs Benfica 2-3; 12-05 H vs Arouca 3-2; 11-30 A vs Casa Pia 1-1; 11-08 A vs Rio Ave 1-0; 11-01 H vs FC Famalicao 3-0 |
| Portuguese Primeira Liga | Estoril | 4 | 11 | 0.80 | 2.20 | 0.492 | 1.354 | 12-12 H vs Santa Clara 2-0; 12-06 H vs Vitória de Guimaraes 0-0; 11-29 A vs Gil Vicente 1-4; 10-31 A vs FC Porto 0-4; 10-25 H vs Moreirense 1-3 |
| Portuguese Primeira Liga | FC Famalicao | 6 | 10 | 1.20 | 2.00 | 0.738 | 1.231 | 12-13 A vs Moreirense 2-2; 12-06 H vs Académico de Viseu 3-1; 11-30 A vs Benfica 0-4; 11-06 H vs Arouca 1-0; 11-01 A vs Braga 0-3 |
| Portuguese Primeira Liga | FC Porto | 13 | 5 | 2.60 | 1.00 | 1.600 | 0.615 | 12-13 H vs Estrela 3-2; 12-05 A vs Santa Clara 2-2; 11-29 H vs Sporting CP 2-0; 11-08 A vs Vitória de Guimaraes 2-1; 10-31 H vs Estoril 4-0 |
| Portuguese Primeira Liga | Rio Ave | 5 | 6 | 1.00 | 1.20 | 0.615 | 0.738 | 12-12 A vs Maritimo 2-1; 12-06 H vs Casa Pia 2-2; 11-28 A vs Arouca 0-0; 11-08 H vs Braga 0-1; 11-01 A vs Académico de Viseu 1-2 |
| Portuguese Primeira Liga | Sporting CP | 10 | 4 | 2.00 | 0.80 | 1.231 | 0.492 | 12-12 A vs Gil Vicente 4-0; 12-04 H vs Maritimo 3-2; 11-29 A vs FC Porto 0-2; 11-07 H vs Moreirense 1-0; 10-30 A vs Casa Pia 2-0 |
| Turkish Super Lig | Kocaelispor | 9 | 5 | 1.80 | 1.00 | 1.277 | 0.710 | 12-13 H vs Genclerbirligi 2-1; 12-06 A vs Erzurum BB 2-2; 11-29 A vs Çorum FK 1-0; 11-21 H vs Fenerbahce 2-2; 11-07 A vs Eyupspor 2-0 |
| Turkish Super Lig | Trabzonspor | 8 | 3 | 1.60 | 0.60 | 1.135 | 0.426 | 12-13 A vs Fenerbahce 1-3; 12-06 H vs Çorum FK 3-0; 11-30 A vs Goztepe 1-0; 11-22 H vs Eyupspor 1-0; 11-08 A vs Alanyaspor 2-0 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206, 20261212 | 9 | 19 | 8 | 3.000 | 2.111 | 0.889 | 1.500 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261129, 20261201, 20261202, 20261205, 20261206, 20261208, 20261209, 20261213, 20261216 | 14 | 20 | 15 | 2.500 | 1.429 | 1.071 | 1.250 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261201, 20261202, 20261203, 20261205, 20261206, 20261212, 20261213, 20261214, 20261219 | 35 | 54 | 45 | 2.829 | 1.543 | 1.286 | 1.414 |
| LaLiga | 20261205, 20261206, 20261207, 20261209, 20261211, 20261212, 20261213, 20261214, 20261219 | 24 | 49 | 40 | 3.708 | 2.042 | 1.667 | 1.854 |
| Ligue 1 | 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213 | 27 | 39 | 37 | 2.815 | 1.444 | 1.370 | 1.407 |
| Bundesliga | 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213, 20261218, 20261219 | 27 | 51 | 46 | 3.593 | 1.889 | 1.704 | 1.796 |
| Greek Super League | 20261128, 20261129, 20261206, 20261207, 20261212, 20261213, 20261214, 20261216, 20261219 | 24 | 38 | 34 | 3.000 | 1.583 | 1.417 | 1.500 |
| Serie A | 20261205, 20261206, 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219 | 24 | 43 | 39 | 3.417 | 1.792 | 1.625 | 1.708 |
| Liga MX | 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206, 20261210, 20261213 | 11 | 17 | 15 | 2.909 | 1.545 | 1.364 | 1.455 |
| Eredivisie | 20261128, 20261129, 20261204, 20261205, 20261206, 20261212, 20261213, 20261218, 20261219 | 28 | 45 | 35 | 2.857 | 1.607 | 1.250 | 1.429 |
| Portuguese Primeira Liga | 20261204, 20261205, 20261206, 20261207, 20261211, 20261212, 20261213, 20261214, 20261219 | 20 | 33 | 32 | 3.250 | 1.650 | 1.600 | 1.625 |
| Turkish Super Lig | 20261205, 20261206, 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219 | 22 | 35 | 27 | 2.818 | 1.591 | 1.227 | 1.409 |
| Champions League |  | 0 | 0 | 0 | 3.027 | 1.681 | 1.347 | 1.514 |
| Europa League |  | 0 | 0 | 0 | 3.027 | 1.681 | 1.347 | 1.514 |
| MLS | 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206, 20261212, 20261218 | 19 | 37 | 16 | 2.789 | 1.947 | 0.842 | 1.395 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-21 al 2026-12-24: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 16 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 8 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
