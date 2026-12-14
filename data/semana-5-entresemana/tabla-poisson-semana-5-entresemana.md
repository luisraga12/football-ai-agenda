# Tabla de probabilidades Poisson — Semana 5 entre semana (Football AI Agenda)

**Partidos:** 2026-12-14 al 2026-12-17, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-13. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-13.

## (a) Tabla de los 9 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | 11:00 | Greek Super League | Kifisia | OFI Crete | 0.79 | 1.08 | 26.5% | 31.6% | 41.9% | 28.9% | 36.1% |
| 2026-12-14 | 11:00 | Turkish Super Lig | Gaziantep FK | Besiktas | 0.17 | 3.84 | 0.5% | 3.2% | 96.3% | 76.3% | 15.7% |
| 2026-12-14 | 11:30 | Serie A | Atalanta | Genoa | 3.15 | 1.36 | 72.8% | 14.0% | 13.2% | 82.8% | 71.2% |
| 2026-12-14 | 13:45 | Serie A | Juventus | Monza | 3.27 | 0.58 | 87.8% | 8.6% | 3.6% | 74.0% | 42.6% |
| 2026-12-14 | 14:00 | Premier League | Hull City | Tottenham Hotspur | 0.71 | 0.69 | 31.3% | 38.2% | 30.4% | 16.7% | 25.4% |
| 2026-12-14 | 14:00 | LaLiga | Espanyol | Celta Vigo | 0.88 | 0.13 | 53.7% | 40.8% | 5.5% | 8.2% | 7.3% |
| 2026-12-14 | 14:15 | Portuguese Primeira Liga | Benfica | Braga | 1.61 | 0.57 | 62.7% | 24.4% | 12.9% | 37.2% | 34.8% |
| 2026-12-16 | 11:00 | Greek Super League | Atromitos | AEK Athens | 0.54 | 2.21 | 7.6% | 16.6% | 75.8% | 51.8% | 37.1% |
| 2026-12-16 | 18:30 | Colombian Primera A | Atlético Bucaramanga | Independiente Santa Fe | 1.65 | 0.42 | 67.9% | 23.1% | 9.0% | 34.1% | 27.7% |

Promedios de la tabla: xG local 1.42, xG visitante 1.21; P(1) media 45.6%, P(X) media 22.3%, P(2) media 32.1%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Colombian Primera A | Atlético Bucaramanga | 10 | 3 | 2.00 | 0.60 | 1.730 | 0.519 | 12-13 A vs Independiente Santa Fe 2-0; 12-09 A vs América de Cali 2-1; 12-06 H vs Millonarios 1-0; 12-01 H vs Deportivo Cali 4-1; 11-27 A vs Deportivo Cali 1-1 |
| Colombian Primera A | Independiente Santa Fe | 5 | 4 | 1.00 | 0.80 | 0.865 | 0.692 | 12-13 H vs Atlético Bucaramanga 0-2; 12-10 H vs Independiente Medellín 2-0; 12-07 A vs Once Caldas 1-0; 12-03 A vs Atlético Nacional 1-1; 11-29 H vs Atlético Nacional 1-1 |
| Premier League | Hull City | 8 | 4 | 1.60 | 0.80 | 1.170 | 0.585 | 12-05 A vs AFC Bournemouth 2-0; 12-02 H vs Nottingham Forest 1-1; 11-29 A vs Crystal Palace 3-2; 11-22 H vs Brighton & Hove Albion 2-0; 11-07 A vs Arsenal 0-1 |
| Premier League | Tottenham Hotspur | 6 | 3 | 1.20 | 0.60 | 0.877 | 0.439 | 12-06 H vs Arsenal 1-1; 12-03 H vs Fulham 1-1; 11-29 A vs Sunderland 2-0; 11-21 H vs Ipswich Town 2-0; 11-07 A vs Leeds United 0-1 |
| LaLiga | Celta Vigo | 3 | 11 | 0.60 | 2.20 | 0.317 | 1.161 | 12-05 A vs Barcelona 1-4; 11-29 H vs Villarreal 1-2; 11-21 A vs Real Madrid 1-2; 11-08 H vs Levante 0-0; 10-31 A vs Rayo Vallecano 0-3 |
| LaLiga | Espanyol | 4 | 2 | 0.80 | 0.40 | 0.422 | 0.211 | 12-04 A vs Alavés 2-2; 11-30 H vs Getafe 0-0; 11-20 A vs Athletic Club 1-0; 11-07 H vs Deportivo 0-0; 10-30 A vs Villarreal 1-0 |
| Greek Super League | AEK Athens | 10 | 5 | 2.00 | 1.00 | 1.514 | 0.757 | 12-13 H vs Volos NFC 4-0; 11-29 H vs PAOK 3-2; 11-21 A vs Kalamata 1-0; 11-08 H vs Levadiakos 2-1; 11-01 A vs Panathinaikos 0-2 |
| Greek Super League | Atromitos | 3 | 9 | 0.60 | 1.80 | 0.454 | 1.362 | 12-13 H vs Olympiacos 1-2; 12-07 A vs Panetolikos 1-2; 11-29 H vs Panathinaikos 0-4; 11-22 A vs Levadiakos 1-1; 11-08 A vs OFI Crete 0-0 |
| Greek Super League | Kifisia | 11 | 11 | 2.20 | 2.20 | 1.665 | 1.665 | 12-06 A vs Asteras Tripoli 4-1; 11-28 H vs Kalamata 2-2; 11-22 A vs PAOK 0-4; 11-07 A vs Volos NFC 3-1; 10-31 H vs Olympiacos 2-3 |
| Greek Super League | OFI Crete | 4 | 2 | 0.80 | 0.40 | 0.605 | 0.303 | 12-06 H vs Iraklis 2-0; 11-29 H vs Levadiakos 1-0; 11-22 A vs Panathinaikos 0-2; 11-08 H vs Atromitos 0-0; 11-01 A vs Panetolikos 1-0 |
| Serie A | Atalanta | 9 | 10 | 1.80 | 2.00 | 1.314 | 1.460 | 12-06 A vs Lazio 2-2; 11-30 A vs Lecce 2-1; 11-22 H vs Internazionale 4-4; 11-08 A vs Monza 1-0; 11-02 H vs Parma 0-3 |
| Serie A | Genoa | 7 | 9 | 1.40 | 1.80 | 1.022 | 1.314 | 12-06 H vs Torino 2-2; 11-28 A vs Internazionale 0-4; 11-22 A vs Sassuolo 2-0; 11-08 H vs AC Milan 1-2; 11-01 A vs Lecce 2-1 |
| Serie A | Juventus | 12 | 5 | 2.40 | 1.00 | 1.752 | 0.730 | 12-06 H vs Udinese 4-0; 11-29 A vs Como 0-3; 11-22 H vs Venezia 4-0; 11-08 A vs Fiorentina 2-2; 11-01 H vs Napoli 2-0 |
| Serie A | Monza | 6 | 7 | 1.20 | 1.40 | 0.876 | 1.022 | 12-05 H vs Como 2-0; 11-29 A vs AS Roma 0-4; 11-23 H vs Fiorentina 3-0; 11-08 H vs Atalanta 0-1; 10-31 A vs Bologna 1-2 |
| Portuguese Primeira Liga | Benfica | 14 | 3 | 2.80 | 0.60 | 1.837 | 0.394 | 12-05 A vs C.D. Nacional 4-0; 11-30 H vs FC Famalicao 4-0; 11-08 A vs Estrela 3-2; 11-02 H vs Alverca 1-0; 10-26 A vs Santa Clara 2-1 |
| Portuguese Primeira Liga | Braga | 8 | 4 | 1.60 | 0.80 | 1.050 | 0.525 | 12-05 H vs Arouca 3-2; 11-30 A vs Casa Pia 1-1; 11-08 A vs Rio Ave 1-0; 11-01 H vs FC Famalicao 3-0; 10-25 A vs C.D. Nacional 0-1 |
| Turkish Super Lig | Besiktas | 16 | 7 | 3.20 | 1.40 | 2.065 | 0.903 | 12-06 H vs Samsunspor 6-2; 11-30 H vs Galatasaray 1-1; 11-22 A vs Konyaspor 4-2; 11-08 H vs Genclerbirligi 3-0; 11-01 A vs Kasimpasa 2-2 |
| Turkish Super Lig | Gaziantep FK | 1 | 9 | 0.20 | 1.80 | 0.129 | 1.161 | 12-05 A vs Konyaspor 0-2; 11-28 H vs Amed SFK 1-2; 11-21 A vs Genclerbirligi 0-1; 11-06 H vs Kasimpasa 0-2; 11-01 A vs Trabzonspor 0-2 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206, 20261212 | 9 | 19 | 8 | 3.000 | 2.111 | 0.889 | 1.500 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261127, 20261128, 20261129, 20261201, 20261202, 20261205, 20261206, 20261208, 20261209 | 16 | 22 | 15 | 2.312 | 1.375 | 0.938 | 1.156 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261127, 20261128, 20261129, 20261201, 20261202, 20261203, 20261205, 20261206, 20261212 | 34 | 47 | 46 | 2.735 | 1.382 | 1.353 | 1.368 |
| LaLiga | 20261130, 20261202, 20261204, 20261205, 20261206, 20261207, 20261209, 20261211, 20261212 | 19 | 34 | 38 | 3.789 | 1.789 | 2.000 | 1.895 |
| Ligue 1 | 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212 | 27 | 39 | 37 | 2.815 | 1.444 | 1.370 | 1.407 |
| Bundesliga | 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212 | 26 | 60 | 40 | 3.846 | 2.308 | 1.538 | 1.923 |
| Greek Super League | 20261108, 20261121, 20261122, 20261123, 20261128, 20261129, 20261206, 20261207, 20261212 | 28 | 44 | 30 | 2.643 | 1.571 | 1.071 | 1.321 |
| Serie A | 20261128, 20261129, 20261130, 20261204, 20261205, 20261206, 20261207, 20261211, 20261212 | 23 | 42 | 21 | 2.739 | 1.826 | 0.913 | 1.370 |
| Liga MX | 20261125, 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206, 20261210 | 13 | 19 | 15 | 2.615 | 1.462 | 1.154 | 1.308 |
| Eredivisie | 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261212 | 29 | 43 | 46 | 3.069 | 1.483 | 1.586 | 1.534 |
| Portuguese Primeira Liga | 20261128, 20261129, 20261130, 20261204, 20261205, 20261206, 20261207, 20261211, 20261212 | 21 | 35 | 29 | 3.048 | 1.667 | 1.381 | 1.524 |
| Turkish Super Lig | 20261128, 20261129, 20261130, 20261204, 20261205, 20261206, 20261207, 20261211, 20261212 | 20 | 30 | 32 | 3.100 | 1.500 | 1.600 | 1.550 |
| Champions League |  | 0 | 0 | 0 | 2.949 | 1.650 | 1.299 | 1.474 |
| Europa League |  | 0 | 0 | 0 | 2.949 | 1.650 | 1.299 | 1.474 |
| MLS | 20261122, 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206, 20261212 | 21 | 39 | 19 | 2.762 | 1.857 | 0.905 | 1.381 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-14 al 2026-12-17: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 18 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 9 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
