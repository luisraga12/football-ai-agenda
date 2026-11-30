# Tabla de probabilidades Poisson — Semana 3 entre semana (Football AI Agenda)

**Partidos:** 2026-11-30 al 2026-12-03, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-11-29. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-11-29.

## (a) Tabla de los 19 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | 12:00 | Danish Superliga | Odense Boldklub | FC Nordsjælland | 2.47 | 2.50 | 40.3% | 18.4% | 41.3% | 87.3% | 84.0% |
| 2026-11-30 | 14:15 | Portuguese Primeira Liga | Benfica | FC Famalicao | 2.52 | 2.20 | 46.3% | 18.8% | 34.9% | 84.9% | 81.7% |
| 2026-11-30 | 14:15 | Portuguese Primeira Liga | Casa Pia | Braga | 1.20 | 1.10 | 38.3% | 28.4% | 33.4% | 40.3% | 46.5% |
| 2026-12-01 | 17:20 | Colombian Primera A | Atlético Bucaramanga | Deportivo Cali | 2.25 | 0.90 | 68.0% | 18.5% | 13.6% | 60.8% | 52.9% |
| 2026-12-01 | 19:30 | Colombian Primera A | América de Cali | Millonarios | 0.90 | 0.67 | 38.9% | 35.4% | 25.8% | 20.9% | 29.0% |
| 2026-12-02 | 14:00 | Liga MX | Monterrey | Guadalajara | 0.68 | 1.00 | 24.4% | 33.6% | 42.0% | 23.9% | 31.4% |
| 2026-12-02 | 14:00 | Liga MX | Toluca | Cruz Azul | 1.37 | 2.25 | 22.7% | 19.9% | 57.4% | 70.1% | 66.7% |
| 2026-12-02 | 17:20 | Colombian Primera A | Once Caldas | Independiente Medellín | 0.30 | 1.12 | 9.9% | 33.0% | 57.1% | 17.1% | 17.4% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Athletico-PR | São Paulo | 1.11 | 2.13 | 19.1% | 20.3% | 60.6% | 62.8% | 59.1% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Bahia | Atlético-MG | 1.08 | 0.21 | 58.9% | 34.1% | 7.0% | 14.0% | 12.3% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Cruzeiro | Internacional | 2.50 | 0.71 | 76.5% | 15.1% | 8.5% | 62.3% | 46.6% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Flamengo | Chapecoense | 2.97 | 0.89 | 79.2% | 12.6% | 8.1% | 73.9% | 55.8% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Grêmio | Mirassol | 0.74 | 0.89 | 28.5% | 34.8% | 36.7% | 22.4% | 30.8% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Palmeiras | Coritiba | 0.99 | 1.03 | 33.5% | 30.6% | 35.9% | 33.0% | 40.5% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Red Bull Bragantino | Fluminense | 0.43 | 0.83 | 18.1% | 39.5% | 42.5% | 13.4% | 19.8% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Remo | Corinthians | 0.49 | 4.14 | 1.4% | 4.2% | 94.3% | 84.1% | 38.4% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Santos | Botafogo | 1.39 | 0.71 | 53.3% | 27.7% | 19.1% | 35.0% | 38.1% |
| 2026-12-02 | 18:30 | Brazilian Serie A | Vasco da Gama | Vitória | 3.06 | 0.80 | 82.0% | 11.4% | 6.6% | 74.0% | 52.4% |
| 2026-12-02 | 19:30 | Colombian Primera A | Atlético Nacional | Independiente Santa Fe | 0.90 | 2.11 | 15.0% | 19.8% | 65.2% | 57.9% | 52.1% |

Promedios de la tabla: xG local 1.44, xG visitante 1.38; P(1) media 39.7%, P(X) media 24.0%, P(2) media 36.3%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Brazilian Serie A | Athletico-PR | 6 | 12 | 1.20 | 2.40 | 0.907 | 1.813 | 11-29 A vs Mirassol 0-3; 11-22 H vs Remo 4-2; 11-18 A vs Flamengo 1-2; 11-04 H vs Vasco da Gama 1-3; 10-30 A vs Grêmio 0-2 |
| Brazilian Serie A | Atlético-MG | 1 | 5 | 0.20 | 1.00 | 0.151 | 0.756 | 11-29 H vs Vasco da Gama 0-2; 11-25 H vs Corinthians 1-1; 11-14 A vs Mirassol 0-0; 11-05 A vs Botafogo 0-1; 10-29 H vs Cruzeiro 0-1 |
| Brazilian Serie A | Bahia | 7 | 7 | 1.40 | 1.40 | 1.058 | 1.058 | 11-29 A vs Botafogo 2-1; 11-21 H vs Coritiba 0-1; 11-19 A vs Grêmio 0-0; 11-06 A vs Cruzeiro 2-3; 10-29 H vs São Paulo 3-2 |
| Brazilian Serie A | Botafogo | 4 | 9 | 0.80 | 1.80 | 0.604 | 1.360 | 11-29 H vs Bahia 1-2; 11-23 H vs São Paulo 1-1; 11-19 A vs Corinthians 0-4; 11-05 H vs Atlético-MG 1-0; 10-29 A vs Remo 1-2 |
| Brazilian Serie A | Chapecoense | 5 | 8 | 1.00 | 1.60 | 0.756 | 1.209 | 11-24 H vs Palmeiras 3-0; 11-22 H vs Cruzeiro 1-2; 11-18 A vs Remo 0-2; 11-14 H vs Vasco da Gama 0-2; 11-03 H vs Mirassol 1-2 |
| Brazilian Serie A | Corinthians | 10 | 2 | 2.00 | 0.40 | 1.511 | 0.302 | 11-29 H vs Grêmio 3-1; 11-25 A vs Atlético-MG 1-1; 11-19 H vs Botafogo 4-0; 11-05 A vs São Paulo 0-0; 10-30 H vs Mirassol 2-0 |
| Brazilian Serie A | Coritiba | 5 | 4 | 1.00 | 0.80 | 0.756 | 0.604 | 11-29 H vs Flamengo 2-2; 11-21 A vs Bahia 1-0; 11-18 H vs Santos 0-1; 11-04 A vs Internacional 0-1; 10-31 H vs Vitória 2-0 |
| Brazilian Serie A | Cruzeiro | 9 | 4 | 1.80 | 0.80 | 1.360 | 0.604 | 11-27 A vs Fluminense 1-0; 11-22 A vs Chapecoense 2-1; 11-18 H vs Palmeiras 2-1; 11-06 H vs Bahia 3-2; 10-29 A vs Atlético-MG 1-0 |
| Brazilian Serie A | Flamengo | 12 | 6 | 2.40 | 1.20 | 1.813 | 0.907 | 11-29 A vs Coritiba 2-2; 11-21 A vs Palmeiras 1-1; 11-18 H vs Athletico Paranaense 2-1; 11-04 H vs Grêmio 3-1; 10-29 A vs Vasco da Gama 4-1 |
| Brazilian Serie A | Fluminense | 7 | 2 | 1.40 | 0.40 | 1.058 | 0.302 | 11-27 H vs Cruzeiro 0-1; 11-22 H vs Mirassol 1-0; 11-20 A vs São Paulo 1-0; 11-06 A vs Vitória 3-0; 10-28 H vs Internacional 2-1 |
| Brazilian Serie A | Grêmio | 6 | 6 | 1.20 | 1.20 | 0.907 | 0.907 | 11-29 A vs Corinthians 1-3; 11-24 A vs Santos 2-0; 11-19 H vs Bahia 0-0; 11-04 A vs Flamengo 1-3; 10-30 H vs Athletico Paranaense 2-0 |
| Brazilian Serie A | Internacional | 6 | 9 | 1.20 | 1.80 | 0.907 | 1.360 | 11-29 H vs Red Bull Bragantino 1-0; 11-23 H vs Vitória 2-5; 11-19 A vs Vasco da Gama 1-2; 11-04 H vs Coritiba 1-0; 10-28 A vs Fluminense 1-2 |
| Brazilian Serie A | Mirassol | 5 | 4 | 1.00 | 0.80 | 0.756 | 0.604 | 11-29 H vs Athletico Paranaense 3-0; 11-22 A vs Fluminense 0-1; 11-14 H vs Atlético-MG 0-0; 11-03 A vs Chapecoense 2-1; 10-30 A vs Corinthians 0-2 |
| Brazilian Serie A | Palmeiras | 8 | 7 | 1.60 | 1.40 | 1.209 | 1.058 | 11-24 A vs Chapecoense 0-3; 11-21 H vs Flamengo 1-1; 11-18 A vs Cruzeiro 1-2; 11-05 H vs Remo 6-1; 10-28 A vs Santos 0-0 |
| Brazilian Serie A | Red Bull Bragantino | 7 | 4 | 1.40 | 0.80 | 1.058 | 0.604 | 11-29 A vs Internacional 0-1; 11-22 H vs Vasco da Gama 1-0; 11-19 A vs Vitória 1-2; 11-02 H vs Santos 2-1; 10-28 H vs Chapecoense 3-0 |
| Brazilian Serie A | Remo | 8 | 14 | 1.60 | 2.80 | 1.209 | 2.116 | 11-26 A vs São Paulo 1-3; 11-22 A vs Athletico Paranaense 2-4; 11-18 H vs Chapecoense 2-0; 11-05 A vs Palmeiras 1-6; 10-29 H vs Botafogo 2-1 |
| Brazilian Serie A | Santos | 5 | 6 | 1.00 | 1.20 | 0.756 | 0.907 | 11-29 A vs Vitória 3-2; 11-24 H vs Grêmio 0-2; 11-18 A vs Coritiba 1-0; 11-02 A vs Red Bull Bragantino 1-2; 10-28 H vs Palmeiras 0-0 |
| Brazilian Serie A | São Paulo | 6 | 6 | 1.20 | 1.20 | 0.907 | 0.907 | 11-26 H vs Remo 3-1; 11-23 A vs Botafogo 1-1; 11-20 H vs Fluminense 0-1; 11-05 H vs Corinthians 0-0; 10-29 A vs Bahia 2-3 |
| Brazilian Serie A | Vasco da Gama | 9 | 3 | 1.80 | 0.60 | 1.360 | 0.453 | 11-29 A vs Atlético-MG 2-0; 11-22 A vs Red Bull Bragantino 0-1; 11-19 H vs Internacional 2-1; 11-14 A vs Chapecoense 2-0; 11-04 A vs Athletico Paranaense 3-1 |
| Brazilian Serie A | Vitória | 9 | 11 | 1.80 | 2.20 | 1.360 | 1.662 | 11-29 H vs Santos 2-3; 11-23 A vs Internacional 5-2; 11-19 H vs Red Bull Bragantino 2-1; 11-06 H vs Fluminense 0-3; 10-31 A vs Coritiba 0-2 |
| Colombian Primera A | América de Cali | 6 | 3 | 1.20 | 0.60 | 1.229 | 0.615 | 11-28 A vs Millonarios 0-0; 11-25 H vs Deportivo Cali 2-1; 11-20 A vs Atlético Bucaramanga 2-2; 11-14 A vs Deportivo Pereira 2-0; 11-09 H vs Deportivo Cali 0-0 |
| Colombian Primera A | Atlético Bucaramanga | 9 | 7 | 1.80 | 1.40 | 1.844 | 1.434 | 11-27 A vs Deportivo Cali 1-1; 11-24 A vs Millonarios 1-4; 11-20 H vs América de Cali 2-2; 11-14 H vs Fortaleza CEIF 1-0; 11-08 A vs Jaguares de Córdoba 4-0 |
| Colombian Primera A | Atlético Nacional | 9 | 6 | 1.80 | 1.20 | 1.844 | 1.229 | 11-29 A vs Independiente Santa Fe 1-1; 11-26 H vs Independiente Medellín 3-1; 11-22 A vs Once Caldas 0-0; 11-14 H vs Once Caldas 1-1; 11-07 H vs Deportivo Pereira 4-3 |
| Colombian Primera A | Deportivo Cali | 4 | 5 | 0.80 | 1.00 | 0.820 | 1.024 | 11-27 H vs Atlético Bucaramanga 1-1; 11-25 A vs América de Cali 1-2; 11-21 H vs Millonarios 0-0; 11-14 H vs Deportes Tolima 2-2; 11-09 A vs América de Cali 0-0 |
| Colombian Primera A | Independiente Medellín | 7 | 3 | 1.40 | 0.60 | 1.434 | 0.615 | 11-29 H vs Once Caldas 1-0; 11-26 A vs Atlético Nacional 1-3; 11-20 H vs Independiente Santa Fe 1-0; 11-14 A vs Águilas Doradas 1-0; 11-07 A vs Fortaleza CEIF 3-0 |
| Colombian Primera A | Independiente Santa Fe | 11 | 2 | 2.20 | 0.40 | 2.254 | 0.410 | 11-29 H vs Atlético Nacional 1-1; 11-25 H vs Once Caldas 3-0; 11-20 A vs Independiente Medellín 0-1; 11-14 A vs Internacional de Bogotá 2-0; 11-08 H vs Deportivo Pasto 5-0 |
| Colombian Primera A | Millonarios | 7 | 3 | 1.40 | 0.60 | 1.434 | 0.615 | 11-28 H vs América de Cali 0-0; 11-24 H vs Atlético Bucaramanga 4-1; 11-21 A vs Deportivo Cali 0-0; 11-14 H vs Alianza FC 2-0; 11-08 A vs Deportes Tolima 1-2 |
| Colombian Primera A | Once Caldas | 2 | 5 | 0.40 | 1.00 | 0.410 | 1.024 | 11-29 A vs Independiente Medellín 0-1; 11-25 A vs Independiente Santa Fe 0-3; 11-22 H vs Atlético Nacional 0-0; 11-14 A vs Atlético Nacional 1-1; 11-07 H vs Águilas Doradas 1-0 |
| Danish Superliga | FC Nordsjælland | 17 | 8 | 3.40 | 1.60 | 2.354 | 1.108 | 11-22 H vs F.C. København 5-0; 11-08 A vs Randers FC 6-1; 11-01 H vs FC Midtjylland 2-3; 10-25 A vs Silkeborg IF 1-1; 10-18 A vs Lyngby Boldklub 3-3 |
| Danish Superliga | Odense Boldklub | 10 | 6 | 2.00 | 1.20 | 1.385 | 0.831 | 11-22 A vs Sønderjyske Fodbold 2-1; 11-07 H vs Viborg FF 1-2; 11-01 H vs Silkeborg IF 4-1; 10-26 A vs F.C. København 1-1; 10-18 H vs Brøndby IF 2-1 |
| Liga MX | Cruz Azul | 12 | 5 | 2.40 | 1.00 | 1.760 | 0.733 | 11-27 A vs León 4-0; 11-22 A vs Guadalajara 0-1; 11-08 A vs Tigres UANL 3-2; 11-02 H vs León 2-1; 10-26 A vs Querétaro 3-1 |
| Liga MX | Guadalajara | 8 | 5 | 1.60 | 1.00 | 1.173 | 0.733 | 11-27 A vs Pachuca 1-2; 11-22 H vs Cruz Azul 1-0; 11-09 A vs León 1-1; 11-01 H vs Atlante 4-2; 10-25 A vs Monterrey 1-0 |
| Liga MX | Monterrey | 5 | 4 | 1.00 | 0.80 | 0.733 | 0.587 | 11-29 A vs América 2-0; 11-26 H vs América 0-0; 11-22 A vs Pumas UNAM 2-0; 11-14 A vs Querétaro 1-0; 11-08 A vs Toluca 0-4 |
| Liga MX | Toluca | 10 | 6 | 2.00 | 1.20 | 1.467 | 0.880 | 11-29 A vs Atlas 2-2; 11-26 H vs Atlas 2-0; 11-21 A vs Pachuca 0-2; 11-08 H vs Monterrey 4-0; 11-01 A vs América 2-2 |
| Portuguese Primeira Liga | Benfica | 9 | 6 | 1.80 | 1.20 | 1.722 | 1.148 | 11-08 A vs Estrela 3-2; 11-02 H vs Alverca 1-0; 10-26 A vs Santa Clara 2-1; 10-11 H vs Vitória de Guimaraes 2-0; 09-20 A vs FC Porto 1-3 |
| Portuguese Primeira Liga | Braga | 6 | 6 | 1.20 | 1.20 | 1.148 | 1.148 | 11-08 A vs Rio Ave 1-0; 11-01 H vs FC Famalicao 3-0; 10-25 A vs C.D. Nacional 0-1; 10-19 H vs Gil Vicente 1-2; 10-09 H vs Sporting CP 1-3 |
| Portuguese Primeira Liga | Casa Pia | 5 | 5 | 1.00 | 1.00 | 0.957 | 0.957 | 11-07 A vs Alverca 1-1; 10-30 H vs Sporting CP 0-2; 10-24 A vs Estrela 2-0; 10-10 H vs Santa Clara 0-1; 09-20 A vs Estoril 2-1 |
| Portuguese Primeira Liga | FC Famalicao | 10 | 7 | 2.00 | 1.40 | 1.913 | 1.339 | 11-06 H vs Arouca 1-0; 11-01 A vs Braga 0-3; 10-25 A vs Rio Ave 4-0; 10-12 H vs Alverca 1-4; 09-19 A vs C.D. Nacional 4-0 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261123, 20261125, 20261128 | 20 | 28 | 19 | 2.350 | 1.400 | 0.950 | 1.175 |
| Brazilian Serie A | 20261119, 20261121, 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128 | 17 | 23 | 22 | 2.647 | 1.353 | 1.294 | 1.324 |
| Colombian Primera A | 20261112, 20261113, 20261114, 20261120, 20261121, 20261124, 20261125, 20261127, 20261128 | 21 | 25 | 16 | 1.952 | 1.190 | 0.762 | 0.976 |
| Danish Superliga | 20261101, 20261102, 20261106, 20261107, 20261108, 20261120, 20261122, 20261123, 20261127 | 18 | 29 | 23 | 2.889 | 1.611 | 1.278 | 1.444 |
| Greek Super League | 20261031, 20261101, 20261102, 20261107, 20261108, 20261121, 20261122, 20261123, 20261128 | 24 | 41 | 21 | 2.583 | 1.708 | 0.875 | 1.292 |
| Liga MX | 20261107, 20261108, 20261114, 20261120, 20261121, 20261122, 20261125, 20261126, 20261128 | 22 | 28 | 32 | 2.727 | 1.273 | 1.455 | 1.364 |
| Portuguese Primeira Liga | 20261030, 20261031, 20261101, 20261102, 20261106, 20261107, 20261108, 20261127, 20261128 | 22 | 24 | 22 | 2.091 | 1.091 | 1.000 | 1.045 |
| Champions League |  | 0 | 0 | 0 | 2.451 | 1.375 | 1.076 | 1.226 |
| Europa League |  | 0 | 0 | 0 | 2.451 | 1.375 | 1.076 | 1.226 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-11-30 al 2026-12-03: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 38 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 19 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
