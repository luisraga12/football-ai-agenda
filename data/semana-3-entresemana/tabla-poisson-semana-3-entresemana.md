# Tabla de probabilidades Poisson — Semana 3 entre semana (Football AI Agenda)

**Partidos:** 2026-11-30 al 2026-12-03, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-11-29. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-11-29.

## (a) Tabla de los 40 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | 10:00 | Turkish Super Lig | Goztepe | Trabzonspor | 0.60 | 1.07 | 20.4% | 33.1% | 46.5% | 23.3% | 29.4% |
| 2026-11-30 | 11:30 | Serie A | Lecce | Atalanta | 1.22 | 2.97 | 12.6% | 14.5% | 73.0% | 78.9% | 66.8% |
| 2026-11-30 | 12:00 | Danish Superliga | Odense Boldklub | FC Nordsjælland | 2.47 | 2.50 | 40.3% | 18.4% | 41.3% | 87.3% | 84.0% |
| 2026-11-30 | 12:00 | Turkish Super Lig | Besiktas | Galatasaray | 1.37 | 1.89 | 27.9% | 22.4% | 49.7% | 63.2% | 63.2% |
| 2026-11-30 | 13:45 | Serie A | Cagliari | AC Milan | 0.87 | 2.91 | 8.3% | 12.9% | 78.8% | 72.9% | 55.1% |
| 2026-11-30 | 14:00 | LaLiga | Espanyol | Getafe | 0.90 | 0.44 | 45.1% | 37.7% | 17.2% | 15.1% | 20.9% |
| 2026-11-30 | 14:15 | Portuguese Primeira Liga | Benfica | FC Famalicao | 2.52 | 2.20 | 46.3% | 18.8% | 34.9% | 84.9% | 81.7% |
| 2026-11-30 | 14:15 | Portuguese Primeira Liga | Casa Pia | Braga | 1.20 | 1.10 | 38.3% | 28.4% | 33.4% | 40.3% | 46.5% |
| 2026-12-01 | 14:00 | Premier League | Coventry City | Ipswich Town | 2.00 | 1.21 | 55.5% | 21.6% | 22.9% | 62.3% | 60.8% |
| 2026-12-01 | 17:20 | Colombian Primera A | Atlético Bucaramanga | Deportivo Cali | 2.25 | 0.90 | 68.0% | 18.5% | 13.6% | 60.8% | 52.9% |
| 2026-12-01 | 19:30 | Colombian Primera A | América de Cali | Millonarios | 0.90 | 0.67 | 38.9% | 35.4% | 25.8% | 20.9% | 29.0% |
| 2026-12-02 | 12:00 | LaLiga | Real Sociedad | Real Madrid | 0.87 | 3.99 | 3.8% | 6.9% | 89.3% | 86.3% | 57.1% |
| 2026-12-02 | 13:30 | Premier League | Chelsea | Crystal Palace | 2.06 | 1.01 | 61.6% | 20.6% | 17.8% | 59.3% | 55.5% |
| 2026-12-02 | 13:30 | Premier League | Hull City | Nottingham Forest | 2.03 | 0.85 | 64.8% | 20.4% | 14.8% | 54.9% | 49.7% |
| 2026-12-02 | 13:30 | Premier League | Liverpool | Sunderland | 1.59 | 0.12 | 75.6% | 21.8% | 2.6% | 24.5% | 9.1% |
| 2026-12-02 | 13:30 | Premier League | Manchester City | Leeds United | 0.48 | 1.46 | 12.0% | 26.4% | 61.7% | 30.5% | 29.0% |
| 2026-12-02 | 14:00 | Liga MX | Monterrey | Guadalajara | 0.68 | 1.00 | 24.4% | 33.6% | 42.0% | 23.9% | 31.4% |
| 2026-12-02 | 14:00 | Liga MX | Toluca | Cruz Azul | 1.37 | 2.25 | 22.7% | 19.9% | 57.4% | 70.1% | 66.7% |
| 2026-12-02 | 14:15 | Premier League | AFC Bournemouth | Brighton & Hove Albion | 1.74 | 0.12 | 78.8% | 18.9% | 2.2% | 28.7% | 9.4% |
| 2026-12-02 | 14:15 | Premier League | Aston Villa | Everton | 2.28 | 0.81 | 70.6% | 17.7% | 11.7% | 59.7% | 49.8% |
| 2026-12-02 | 14:15 | Premier League | Brentford | Arsenal | 1.40 | 0.49 | 59.7% | 27.5% | 12.8% | 29.1% | 28.9% |
| 2026-12-02 | 14:15 | Premier League | Newcastle United | Manchester United | 3.23 | 0.32 | 91.6% | 6.7% | 1.7% | 69.0% | 26.6% |
| 2026-12-02 | 14:30 | LaLiga | Barcelona | Atlético Madrid | 1.85 | 2.54 | 28.1% | 18.8% | 53.2% | 81.4% | 77.6% |
| 2026-12-02 | 17:20 | Colombian Primera A | Once Caldas | Independiente Medellín | 0.30 | 1.12 | 9.9% | 33.0% | 57.1% | 17.1% | 17.4% |
| 2026-12-02 | 18:00 | MLS | New England Revolution | Philadelphia Union | 0.72 | 0.66 | 32.7% | 38.6% | 28.7% | 16.1% | 24.7% |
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
| 2026-12-02 | 19:00 | MLS | FC Dallas | Portland Timbers | 2.41 | 0.96 | 69.3% | 17.4% | 13.3% | 65.4% | 56.2% |
| 2026-12-02 | 19:00 | MLS | St. Louis CITY SC | LAFC | 2.31 | 2.19 | 42.7% | 19.4% | 38.0% | 82.7% | 80.0% |
| 2026-12-02 | 19:30 | Colombian Primera A | Atlético Nacional | Independiente Santa Fe | 0.90 | 2.11 | 15.0% | 19.8% | 65.2% | 57.9% | 52.1% |
| 2026-12-02 | 21:00 | MLS | San Jose Earthquakes | Houston Dynamo FC | 2.16 | 1.31 | 56.9% | 20.5% | 22.7% | 67.5% | 64.7% |
| 2026-12-03 | 14:00 | Premier League | Tottenham Hotspur | Fulham | 1.27 | 0.10 | 68.3% | 28.8% | 2.9% | 15.9% | 6.9% |

Promedios de la tabla: xG local 1.52, xG visitante 1.34; P(1) media 43.5%, P(X) media 22.7%, P(2) media 33.8%.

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
| Premier League | AFC Bournemouth | 11 | 2 | 2.20 | 0.40 | 1.429 | 0.260 | 11-29 A vs Fulham 2-1; 11-21 H vs Nottingham Forest 2-0; 11-08 A vs Ipswich Town 2-1; 10-31 H vs Leeds United 2-0; 10-25 A vs Manchester United 3-0 |
| Premier League | Arsenal | 8 | 4 | 1.60 | 0.80 | 1.039 | 0.519 | 11-29 H vs Manchester City 2-2; 11-21 A vs Newcastle United 2-2; 11-07 H vs Hull City 1-0; 11-01 A vs Liverpool 1-0; 10-24 H vs Everton 2-0 |
| Premier League | Aston Villa | 9 | 8 | 1.80 | 1.60 | 1.169 | 1.039 | 11-28 A vs Ipswich Town 2-2; 11-21 H vs Sunderland 0-0; 11-08 A vs Manchester United 4-4; 10-31 H vs Fulham 1-1; 10-24 H vs Manchester City 2-1 |
| Premier League | Brentford | 11 | 3 | 2.20 | 0.60 | 1.429 | 0.390 | 11-28 A vs Manchester United 4-0; 11-23 H vs Everton 4-0; 11-08 A vs Brighton & Hove Albion 0-2; 10-31 H vs Nottingham Forest 2-0; 10-25 A vs Hull City 1-1 |
| Premier League | Brighton & Hove Albion | 3 | 5 | 0.60 | 1.00 | 0.390 | 0.649 | 11-29 H vs Newcastle United 0-1; 11-22 A vs Hull City 0-2; 11-08 H vs Brentford 2-0; 10-31 A vs Manchester City 1-0; 10-25 A vs Liverpool 0-2 |
| Premier League | Chelsea | 5 | 10 | 1.00 | 2.00 | 0.649 | 1.299 | 11-27 A vs Nottingham Forest 2-3; 11-21 H vs Leeds United 1-4; 11-08 A vs Sunderland 0-1; 10-31 H vs Manchester United 2-0; 10-24 H vs Tottenham Hotspur 0-2 |
| Premier League | Coventry City | 7 | 10 | 1.40 | 2.00 | 0.909 | 1.299 | 11-28 A vs Leeds United 0-3; 11-21 H vs Crystal Palace 3-2; 11-06 A vs Everton 1-3; 10-31 H vs Sunderland 3-1; 10-24 H vs Fulham 0-1 |
| Premier League | Crystal Palace | 5 | 13 | 1.00 | 2.60 | 0.649 | 1.688 | 11-29 H vs Hull City 2-3; 11-21 A vs Coventry City 2-3; 11-08 H vs Liverpool 1-3; 10-31 A vs Tottenham Hotspur 0-2; 10-25 H vs Newcastle United 0-2 |
| Premier League | Everton | 5 | 8 | 1.00 | 1.60 | 0.649 | 1.039 | 11-29 H vs Liverpool 1-1; 11-23 A vs Brentford 0-4; 11-06 H vs Coventry City 3-1; 11-02 A vs Newcastle United 1-0; 10-24 A vs Arsenal 0-2 |
| Premier League | Fulham | 5 | 5 | 1.00 | 1.00 | 0.649 | 0.649 | 11-29 H vs AFC Bournemouth 1-2; 11-21 A vs Manchester City 1-1; 11-07 H vs Newcastle United 1-1; 10-31 A vs Aston Villa 1-1; 10-24 A vs Coventry City 1-0 |
| Premier League | Hull City | 8 | 6 | 1.60 | 1.20 | 1.039 | 0.779 | 11-29 A vs Crystal Palace 3-2; 11-22 H vs Brighton & Hove Albion 2-0; 11-07 A vs Arsenal 0-1; 10-31 H vs Ipswich Town 2-2; 10-25 H vs Brentford 1-1 |
| Premier League | Ipswich Town | 6 | 9 | 1.20 | 1.80 | 0.779 | 1.169 | 11-28 H vs Aston Villa 2-2; 11-21 A vs Tottenham Hotspur 0-2; 11-08 H vs AFC Bournemouth 1-2; 10-31 A vs Hull City 2-2; 10-23 H vs Nottingham Forest 1-1 |
| Premier League | Leeds United | 8 | 3 | 1.60 | 0.60 | 1.039 | 0.390 | 11-28 H vs Coventry City 3-0; 11-21 A vs Chelsea 4-1; 11-07 H vs Tottenham Hotspur 1-0; 10-31 A vs AFC Bournemouth 0-2; 10-25 A vs Sunderland 0-0 |
| Premier League | Liverpool | 10 | 3 | 2.00 | 0.60 | 1.299 | 0.390 | 11-29 A vs Everton 1-1; 11-22 H vs Manchester United 4-0; 11-08 A vs Crystal Palace 3-1; 11-01 H vs Arsenal 0-1; 10-25 H vs Brighton & Hove Albion 2-0 |
| Premier League | Manchester City | 5 | 9 | 1.00 | 1.80 | 0.649 | 1.169 | 11-29 A vs Arsenal 2-2; 11-21 H vs Fulham 1-1; 11-07 A vs Nottingham Forest 1-3; 10-31 H vs Brighton & Hove Albion 0-1; 10-24 A vs Aston Villa 1-2 |
| Premier League | Manchester United | 4 | 17 | 0.80 | 3.40 | 0.519 | 2.208 | 11-28 H vs Brentford 0-4; 11-22 A vs Liverpool 0-4; 11-08 H vs Aston Villa 4-4; 10-31 A vs Chelsea 0-2; 10-25 H vs AFC Bournemouth 0-3 |
| Premier League | Newcastle United | 6 | 4 | 1.20 | 0.80 | 0.779 | 0.519 | 11-29 A vs Brighton & Hove Albion 1-0; 11-21 H vs Arsenal 2-2; 11-07 A vs Fulham 1-1; 11-02 H vs Everton 0-1; 10-25 A vs Crystal Palace 2-0 |
| Premier League | Nottingham Forest | 7 | 8 | 1.40 | 1.60 | 0.909 | 1.039 | 11-27 H vs Chelsea 3-2; 11-21 A vs AFC Bournemouth 0-2; 11-07 H vs Manchester City 3-1; 10-31 A vs Brentford 0-2; 10-23 A vs Ipswich Town 1-1 |
| Premier League | Sunderland | 2 | 5 | 0.40 | 1.00 | 0.260 | 0.649 | 11-29 H vs Tottenham Hotspur 0-2; 11-21 A vs Aston Villa 0-0; 11-08 H vs Chelsea 1-0; 10-31 A vs Coventry City 1-3; 10-25 H vs Leeds United 0-0 |
| Premier League | Tottenham Hotspur | 8 | 1 | 1.60 | 0.20 | 1.039 | 0.130 | 11-29 A vs Sunderland 2-0; 11-21 H vs Ipswich Town 2-0; 11-07 A vs Leeds United 0-1; 10-31 H vs Crystal Palace 2-0; 10-24 A vs Chelsea 2-0 |
| LaLiga | Atlético Madrid | 10 | 4 | 2.00 | 0.80 | 1.587 | 0.635 | 11-28 A vs Elche 3-2; 11-22 A vs Getafe 3-0; 11-08 H vs Barcelona 1-2; 10-31 A vs Levante 2-0; 10-24 H vs Deportivo 1-0 |
| LaLiga | Barcelona | 17 | 7 | 3.40 | 1.40 | 2.698 | 1.111 | 11-29 A vs Deportivo 5-1; 11-22 H vs Villarreal 3-2; 11-08 A vs Atlético Madrid 2-1; 10-31 H vs Alavés 6-1; 10-25 H vs Real Madrid 1-2 |
| LaLiga | Espanyol | 3 | 3 | 0.60 | 0.60 | 0.476 | 0.476 | 11-20 A vs Athletic Club 1-0; 11-07 H vs Deportivo 0-0; 10-30 A vs Villarreal 1-0; 10-24 A vs Racing Santander 1-2; 10-17 H vs Atlético Madrid 0-1 |
| LaLiga | Getafe | 4 | 11 | 0.80 | 2.20 | 0.635 | 1.746 | 11-22 H vs Atlético Madrid 0-3; 11-08 A vs Villarreal 0-2; 11-01 H vs Sevilla 3-1; 10-25 A vs Athletic Club 0-4; 10-19 H vs Rayo Vallecano 1-1 |
| LaLiga | Real Madrid | 11 | 4 | 2.20 | 0.80 | 1.746 | 0.635 | 11-28 H vs Alavés 1-2; 11-21 H vs Celta Vigo 2-1; 11-07 A vs Valencia 3-0; 11-01 A vs Racing Santander 3-0; 10-25 A vs Barcelona 2-1 |
| LaLiga | Real Sociedad | 8 | 10 | 1.60 | 2.00 | 1.270 | 1.587 | 11-29 H vs Sevilla 2-4; 11-22 A vs Racing Santander 2-3; 11-08 H vs Rayo Vallecano 1-0; 11-01 A vs Athletic Club 1-2; 10-25 H vs Levante 2-1 |
| Serie A | AC Milan | 14 | 7 | 2.80 | 1.40 | 1.820 | 0.910 | 11-22 H vs Frosinone 5-1; 11-08 A vs Genoa 2-1; 10-31 H vs Internazionale 3-1; 10-28 H vs Bologna 2-4; 10-25 A vs Udinese 2-0 |
| Serie A | Atalanta | 11 | 13 | 2.20 | 2.60 | 1.430 | 1.690 | 11-22 H vs Internazionale 4-4; 11-08 A vs Monza 1-0; 11-02 H vs Parma 0-3; 10-29 A vs Fiorentina 2-2; 10-25 H vs Frosinone 4-4 |
| Serie A | Cagliari | 4 | 10 | 0.80 | 2.00 | 0.520 | 1.300 | 11-21 A vs Como 0-2; 11-07 H vs Frosinone 1-0; 11-01 A vs Lazio 1-2; 10-27 A vs AS Roma 2-4; 10-24 H vs Bologna 0-2 |
| Serie A | Lecce | 3 | 13 | 0.60 | 2.60 | 0.390 | 1.690 | 11-21 A vs Lazio 0-3; 11-07 A vs Torino 1-1; 11-01 H vs Genoa 1-2; 10-29 A vs Frosinone 1-5; 10-25 H vs Juventus 0-2 |
| Liga MX | Cruz Azul | 12 | 5 | 2.40 | 1.00 | 1.760 | 0.733 | 11-27 A vs León 4-0; 11-22 A vs Guadalajara 0-1; 11-08 A vs Tigres UANL 3-2; 11-02 H vs León 2-1; 10-26 A vs Querétaro 3-1 |
| Liga MX | Guadalajara | 8 | 5 | 1.60 | 1.00 | 1.173 | 0.733 | 11-27 A vs Pachuca 1-2; 11-22 H vs Cruz Azul 1-0; 11-09 A vs León 1-1; 11-01 H vs Atlante 4-2; 10-25 A vs Monterrey 1-0 |
| Liga MX | Monterrey | 5 | 4 | 1.00 | 0.80 | 0.733 | 0.587 | 11-29 A vs América 2-0; 11-26 H vs América 0-0; 11-22 A vs Pumas UNAM 2-0; 11-14 A vs Querétaro 1-0; 11-08 A vs Toluca 0-4 |
| Liga MX | Toluca | 10 | 6 | 2.00 | 1.20 | 1.467 | 0.880 | 11-29 A vs Atlas 2-2; 11-26 H vs Atlas 2-0; 11-21 A vs Pachuca 0-2; 11-08 H vs Monterrey 4-0; 11-01 A vs América 2-2 |
| Portuguese Primeira Liga | Benfica | 9 | 6 | 1.80 | 1.20 | 1.722 | 1.148 | 11-08 A vs Estrela 3-2; 11-02 H vs Alverca 1-0; 10-26 A vs Santa Clara 2-1; 10-11 H vs Vitória de Guimaraes 2-0; 09-20 A vs FC Porto 1-3 |
| Portuguese Primeira Liga | Braga | 6 | 6 | 1.20 | 1.20 | 1.148 | 1.148 | 11-08 A vs Rio Ave 1-0; 11-01 H vs FC Famalicao 3-0; 10-25 A vs C.D. Nacional 0-1; 10-19 H vs Gil Vicente 1-2; 10-09 H vs Sporting CP 1-3 |
| Portuguese Primeira Liga | Casa Pia | 5 | 5 | 1.00 | 1.00 | 0.957 | 0.957 | 11-07 A vs Alverca 1-1; 10-30 H vs Sporting CP 0-2; 10-24 A vs Estrela 2-0; 10-10 H vs Santa Clara 0-1; 09-20 A vs Estoril 2-1 |
| Portuguese Primeira Liga | FC Famalicao | 10 | 7 | 2.00 | 1.40 | 1.913 | 1.339 | 11-06 H vs Arouca 1-0; 11-01 A vs Braga 0-3; 10-25 A vs Rio Ave 4-0; 10-12 H vs Alverca 1-4; 09-19 A vs C.D. Nacional 4-0 |
| Turkish Super Lig | Besiktas | 11 | 6 | 2.20 | 1.20 | 1.349 | 0.736 | 11-22 A vs Konyaspor 4-2; 11-08 H vs Genclerbirligi 3-0; 11-01 A vs Kasimpasa 2-2; 10-26 H vs Istanbul Basaksehir 2-0; 10-19 A vs Trabzonspor 0-2 |
| Turkish Super Lig | Galatasaray | 13 | 5 | 2.60 | 1.00 | 1.595 | 0.613 | 11-21 H vs Samsunspor 2-1; 11-07 H vs Amed SFK 4-3; 10-30 A vs Konyaspor 4-0; 10-26 H vs Fenerbahce 2-1; 10-17 A vs Genclerbirligi 1-0 |
| Turkish Super Lig | Goztepe | 8 | 4 | 1.60 | 0.80 | 0.981 | 0.491 | 11-22 A vs Erzurum BB 1-0; 11-07 H vs Istanbul Basaksehir 1-2; 10-31 A vs Fenerbahce 2-1; 10-25 H vs Çorum FK 2-0; 10-18 A vs Kocaelispor 2-1 |
| Turkish Super Lig | Trabzonspor | 11 | 3 | 2.20 | 0.60 | 1.349 | 0.368 | 11-22 H vs Eyupspor 1-0; 11-08 A vs Alanyaspor 2-0; 11-01 H vs Gaziantep FK 2-0; 10-26 A vs Caykur Rizespor 4-3; 10-19 H vs Besiktas 2-0 |
| MLS | FC Dallas | 10 | 4 | 2.00 | 0.80 | 1.298 | 0.519 | 11-21 H vs Portland Timbers 3-0; 11-08 H vs Colorado Rapids 3-1; 10-31 A vs Sporting Kansas City 1-1; 10-29 H vs Columbus Crew 0-2; 10-25 H vs San Jose Earthquakes 3-0 |
| MLS | Houston Dynamo FC | 6 | 8 | 1.20 | 1.60 | 0.779 | 1.039 | 11-28 H vs San Jose Earthquakes 3-2; 11-25 A vs San Jose Earthquakes 1-2; 11-08 H vs St. Louis CITY SC 0-1; 11-02 A vs Portland Timbers 1-3; 10-29 A vs Seattle Sounders FC 1-0 |
| MLS | LAFC | 10 | 11 | 2.00 | 2.20 | 1.298 | 1.428 | 11-29 H vs St. Louis CITY SC 4-1; 11-24 A vs St. Louis CITY SC 2-3; 11-08 A vs Seattle Sounders FC 1-2; 11-02 H vs Minnesota United FC 1-3; 10-26 H vs LA Galaxy 2-2 |
| MLS | New England Revolution | 6 | 6 | 1.20 | 1.20 | 0.779 | 0.779 | 11-28 A vs Philadelphia Union 0-1; 11-21 H vs Philadelphia Union 2-0; 11-07 A vs Orlando City SC 0-1; 11-02 H vs Inter Miami CF 1-2; 10-28 H vs Red Bull New York 3-2 |
| MLS | Philadelphia Union | 5 | 4 | 1.00 | 0.80 | 0.649 | 0.519 | 11-28 H vs New England Revolution 1-0; 11-21 A vs New England Revolution 0-2; 11-07 H vs Toronto FC 4-1; 10-31 A vs FC Cincinnati 0-1; 10-29 A vs Nashville SC 0-0 |
| MLS | Portland Timbers | 11 | 8 | 2.20 | 1.60 | 1.428 | 1.039 | 11-21 A vs FC Dallas 0-3; 11-08 A vs Austin FC 2-0; 11-02 H vs Houston Dynamo FC 3-1; 10-29 A vs St. Louis CITY SC 3-2; 10-25 H vs Charlotte FC 3-2 |
| MLS | San Jose Earthquakes | 9 | 10 | 1.80 | 2.00 | 1.168 | 1.298 | 11-28 A vs Houston Dynamo FC 2-3; 11-25 H vs Houston Dynamo FC 2-1; 11-08 A vs Minnesota United FC 1-3; 10-31 H vs Real Salt Lake 2-1; 10-29 H vs Colorado Rapids 2-2 |
| MLS | St. Louis CITY SC | 7 | 10 | 1.40 | 2.00 | 0.909 | 1.298 | 11-29 A vs LAFC 1-4; 11-24 H vs LAFC 3-2; 11-08 A vs Houston Dynamo FC 1-0; 10-31 H vs San Diego FC 0-1; 10-29 H vs Portland Timbers 2-3 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261123, 20261125, 20261128 | 20 | 28 | 19 | 2.350 | 1.400 | 0.950 | 1.175 |
| Brazilian Serie A | 20261119, 20261121, 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128 | 17 | 23 | 22 | 2.647 | 1.353 | 1.294 | 1.324 |
| Colombian Primera A | 20261112, 20261113, 20261114, 20261120, 20261121, 20261124, 20261125, 20261127, 20261128 | 21 | 25 | 16 | 1.952 | 1.190 | 0.762 | 0.976 |
| Danish Superliga | 20261101, 20261102, 20261106, 20261107, 20261108, 20261120, 20261122, 20261123, 20261127 | 18 | 29 | 23 | 2.889 | 1.611 | 1.278 | 1.444 |
| Premier League | 20261102, 20261106, 20261107, 20261108, 20261121, 20261122, 20261123, 20261127, 20261128 | 25 | 47 | 30 | 3.080 | 1.880 | 1.200 | 1.540 |
| LaLiga | 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261123, 20261127, 20261128 | 25 | 27 | 36 | 2.520 | 1.080 | 1.440 | 1.260 |
| Ligue 1 | 20261102, 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261127, 20261128 | 25 | 35 | 35 | 2.800 | 1.400 | 1.400 | 1.400 |
| Bundesliga | 20261101, 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261127, 20261128 | 26 | 57 | 29 | 3.308 | 2.192 | 1.115 | 1.654 |
| Greek Super League | 20261031, 20261101, 20261102, 20261107, 20261108, 20261121, 20261122, 20261123, 20261128 | 24 | 41 | 21 | 2.583 | 1.708 | 0.875 | 1.292 |
| Serie A | 20261102, 20261106, 20261107, 20261108, 20261121, 20261122, 20261123, 20261127, 20261128 | 26 | 48 | 32 | 3.077 | 1.846 | 1.231 | 1.538 |
| Liga MX | 20261107, 20261108, 20261114, 20261120, 20261121, 20261122, 20261125, 20261126, 20261128 | 22 | 28 | 32 | 2.727 | 1.273 | 1.455 | 1.364 |
| Eredivisie | 20261031, 20261101, 20261106, 20261107, 20261108, 20261121, 20261122, 20261127, 20261128 | 31 | 63 | 62 | 4.032 | 2.032 | 2.000 | 2.016 |
| Portuguese Primeira Liga | 20261030, 20261031, 20261101, 20261102, 20261106, 20261107, 20261108, 20261127, 20261128 | 22 | 24 | 22 | 2.091 | 1.091 | 1.000 | 1.045 |
| Turkish Super Lig | 20261102, 20261106, 20261107, 20261108, 20261121, 20261122, 20261123, 20261127, 20261128 | 23 | 38 | 37 | 3.261 | 1.652 | 1.609 | 1.630 |
| Champions League |  | 0 | 0 | 0 | 2.881 | 1.599 | 1.282 | 1.441 |
| Europa League |  | 0 | 0 | 0 | 2.881 | 1.599 | 1.282 | 1.441 |
| MLS | 20261101, 20261107, 20261119, 20261121, 20261122, 20261123, 20261124, 20261127, 20261128 | 37 | 66 | 48 | 3.081 | 1.784 | 1.297 | 1.541 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-11-30 al 2026-12-03: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 80 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 40 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
