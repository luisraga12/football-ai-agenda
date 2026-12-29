# Tabla de probabilidades Poisson — Semana 7 (Football AI Agenda)

**Partidos:** 2027-01-01 al 2027-01-03, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-31. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-31.

## (a) Tabla de los 41 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | 14:00 | Premier League | Leeds United | Everton | 2.63 | 0.41 | 84.6% | 11.5% | 3.9% | 58.8% | 31.5% |
| 2027-01-02 | 05:30 | Serie A | Cagliari | Genoa | 0.27 | 0.69 | 12.7% | 45.7% | 41.5% | 7.3% | 11.7% |
| 2027-01-02 | 06:30 | Premier League | Brighton & Hove Albion | Manchester United | 2.32 | 0.50 | 78.6% | 15.1% | 6.3% | 53.4% | 35.3% |
| 2027-01-02 | 07:00 | LaLiga | Rayo Vallecano | Atlético Madrid | 1.91 | 2.91 | 24.2% | 17.0% | 58.8% | 85.9% | 80.5% |
| 2027-01-02 | 08:00 | Serie A | Fiorentina | Lazio | 0.58 | 3.34 | 3.4% | 8.1% | 88.5% | 75.0% | 42.5% |
| 2027-01-02 | 08:00 | Serie A | Torino | Venezia | 1.18 | 0.59 | 50.4% | 31.0% | 18.6% | 26.4% | 31.1% |
| 2027-01-02 | 09:00 | Premier League | Arsenal | Ipswich Town | 2.90 | 0.17 | 91.8% | 7.2% | 1.1% | 59.1% | 14.4% |
| 2027-01-02 | 09:00 | Premier League | Brentford | Crystal Palace | 1.19 | 1.49 | 30.2% | 25.6% | 44.2% | 50.1% | 53.8% |
| 2027-01-02 | 09:00 | Premier League | Liverpool | Coventry City | 1.71 | 0.83 | 58.4% | 23.7% | 17.9% | 46.7% | 46.2% |
| 2027-01-02 | 09:00 | Premier League | Nottingham Forest | Fulham | 1.58 | 0.50 | 64.2% | 24.5% | 11.3% | 34.4% | 31.1% |
| 2027-01-02 | 09:00 | Premier League | Sunderland | Hull City | 1.69 | 0.99 | 53.6% | 24.2% | 22.2% | 50.1% | 51.3% |
| 2027-01-02 | 09:15 | LaLiga | Levante | Valencia | 0.79 | 1.57 | 18.9% | 25.3% | 55.7% | 42.1% | 43.4% |
| 2027-01-02 | 10:00 | Ligue 1 | Brest | Marseille | 1.02 | 1.25 | 30.2% | 28.4% | 41.4% | 39.5% | 45.6% |
| 2027-01-02 | 11:00 | Serie A | AS Roma | Frosinone | 4.11 | 2.25 | 70.4% | 12.5% | 17.0% | 95.2% | 88.0% |
| 2027-01-02 | 11:30 | Premier League | AFC Bournemouth | Aston Villa | 0.21 | 3.31 | 1.0% | 5.4% | 93.6% | 68.3% | 18.3% |
| 2027-01-02 | 11:30 | LaLiga | Real Sociedad | Osasuna | 1.19 | 1.57 | 29.0% | 25.0% | 46.1% | 52.1% | 55.1% |
| 2027-01-02 | 13:45 | Serie A | Monza | AC Milan | 0.65 | 1.34 | 18.2% | 28.5% | 53.3% | 32.1% | 35.4% |
| 2027-01-02 | 14:00 | LaLiga | Espanyol | Barcelona | 0.48 | 1.34 | 13.1% | 28.3% | 58.5% | 27.5% | 28.0% |
| 2027-01-02 | 14:00 | Ligue 1 | AS Monaco | Nice | 1.84 | 1.99 | 36.4% | 21.1% | 42.5% | 73.6% | 72.6% |
| 2027-01-02 | 14:00 | Ligue 1 | Lorient | AJ Auxerre | 1.23 | 0.25 | 62.1% | 30.4% | 7.5% | 18.5% | 15.6% |
| 2027-01-02 | 14:00 | Ligue 1 | Toulouse | Angers | 3.03 | 0.77 | 82.1% | 11.4% | 6.4% | 73.2% | 51.3% |
| 2027-01-02 | 14:00 | Ligue 1 | Troyes | Stade Rennais | 1.93 | 2.66 | 27.8% | 18.3% | 53.9% | 83.5% | 79.4% |
| 2027-01-02 | 14:30 | Portuguese Primeira Liga | Sporting CP | Santa Clara | 1.32 | 0.96 | 44.8% | 28.0% | 27.3% | 39.8% | 45.2% |
| 2027-01-03 | 05:30 | Serie A | Internazionale | Sassuolo | 2.42 | 1.78 | 52.2% | 19.3% | 28.5% | 79.0% | 75.8% |
| 2027-01-03 | 07:00 | LaLiga | Villarreal | Sevilla | 1.27 | 2.02 | 23.8% | 21.5% | 54.7% | 63.8% | 62.4% |
| 2027-01-03 | 08:00 | Premier League | Chelsea | Newcastle United | 1.45 | 1.93 | 29.0% | 22.1% | 48.9% | 65.7% | 65.4% |
| 2027-01-03 | 08:00 | Ligue 1 | Le Mans | Lyon | 1.40 | 0.83 | 50.4% | 27.4% | 22.3% | 38.5% | 42.5% |
| 2027-01-03 | 08:00 | Serie A | Como | Lecce | 2.13 | 0.30 | 80.5% | 15.4% | 4.1% | 43.7% | 22.6% |
| 2027-01-03 | 08:00 | Serie A | Udinese | Atalanta | 1.31 | 2.57 | 17.7% | 17.5% | 64.8% | 74.4% | 67.4% |
| 2027-01-03 | 09:15 | LaLiga | Real Madrid | Getafe | 2.97 | 0.07 | 93.8% | 5.8% | 0.4% | 58.4% | 6.2% |
| 2027-01-03 | 09:30 | Portuguese Primeira Liga | Moreirense | Académico de Viseu | 1.20 | 1.07 | 38.9% | 28.6% | 32.5% | 39.4% | 45.8% |
| 2027-01-03 | 10:15 | Ligue 1 | Lille | Strasbourg | 0.93 | 0.77 | 37.5% | 33.8% | 28.7% | 24.5% | 32.7% |
| 2027-01-03 | 10:15 | Ligue 1 | Paris FC | Le Havre AC | 1.17 | 0.42 | 55.1% | 31.8% | 13.2% | 21.2% | 23.4% |
| 2027-01-03 | 10:30 | Premier League | Manchester City | Tottenham Hotspur | 1.58 | 0.66 | 59.6% | 25.0% | 15.4% | 38.9% | 38.5% |
| 2027-01-03 | 11:00 | Serie A | Parma | Napoli | 0.29 | 1.29 | 8.3% | 29.1% | 62.6% | 21.1% | 18.2% |
| 2027-01-03 | 11:30 | LaLiga | Málaga | Elche | 1.27 | 1.34 | 35.1% | 26.3% | 38.6% | 48.5% | 53.2% |
| 2027-01-03 | 11:30 | LaLiga | Racing Santander | Athletic Club | 1.27 | 2.91 | 13.9% | 15.1% | 71.0% | 78.8% | 68.0% |
| 2027-01-03 | 13:45 | Ligue 1 | Lens | Paris Saint-Germain | 0.53 | 1.94 | 9.1% | 19.7% | 71.2% | 44.6% | 35.0% |
| 2027-01-03 | 13:45 | Serie A | Bologna | Juventus | 0.73 | 1.19 | 22.5% | 30.5% | 47.0% | 30.0% | 35.9% |
| 2027-01-03 | 14:00 | LaLiga | Celta Vigo | Deportivo | 1.38 | 1.23 | 40.3% | 26.3% | 33.5% | 48.4% | 53.0% |
| 2027-01-03 | 14:30 | Portuguese Primeira Liga | Vitória de Guimaraes | Rio Ave | 1.08 | 0.64 | 45.7% | 32.6% | 21.7% | 24.7% | 31.2% |

Promedios de la tabla: xG local 1.47, xG visitante 1.33; P(1) media 41.4%, P(X) media 22.5%, P(2) media 36.0%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Premier League | AFC Bournemouth | 2 | 8 | 0.40 | 1.60 | 0.270 | 1.079 | 12-26 A vs Tottenham Hotspur 0-1; 12-19 H vs Coventry City 1-1; 12-13 A vs Arsenal 1-4; 12-05 H vs Hull City 0-2; 12-02 H vs Brighton & Hove Albion 0-0 |
| Premier League | Arsenal | 10 | 6 | 2.00 | 1.20 | 1.349 | 0.809 | 12-27 A vs Crystal Palace 1-1; 12-20 H vs Manchester United 3-2; 12-13 H vs AFC Bournemouth 4-1; 12-06 A vs Tottenham Hotspur 1-1; 12-02 A vs Brentford 1-1 |
| Premier League | Aston Villa | 15 | 4 | 3.00 | 0.80 | 2.023 | 0.540 | 12-26 H vs Leeds United 2-0; 12-21 A vs Chelsea 2-0; 12-13 A vs Coventry City 6-0; 12-05 H vs Crystal Palace 3-3; 12-02 H vs Everton 2-1 |
| Premier League | Brentford | 5 | 6 | 1.00 | 1.20 | 0.674 | 0.809 | 12-26 A vs Ipswich Town 0-0; 12-19 H vs Newcastle United 1-4; 12-12 A vs Fulham 2-0; 12-05 H vs Manchester City 1-1; 12-02 H vs Arsenal 1-1 |
| Premier League | Brighton & Hove Albion | 11 | 2 | 2.20 | 0.40 | 1.484 | 0.270 | 12-29 A vs Tottenham Hotspur 1-1; 12-26 A vs Fulham 4-0; 12-20 H vs Ipswich Town 4-0; 12-13 H vs Everton 2-1; 12-05 A vs Nottingham Forest 0-0 |
| Premier League | Chelsea | 11 | 7 | 2.20 | 1.40 | 1.484 | 0.944 | 12-27 A vs Coventry City 3-1; 12-21 H vs Aston Villa 0-2; 12-12 A vs Manchester City 3-3; 12-05 H vs Liverpool 3-0; 12-02 H vs Crystal Palace 2-1 |
| Premier League | Coventry City | 5 | 13 | 1.00 | 2.60 | 0.674 | 1.753 | 12-27 H vs Chelsea 1-3; 12-19 A vs AFC Bournemouth 1-1; 12-13 H vs Aston Villa 0-6; 12-05 A vs Manchester United 1-3; 12-01 H vs Ipswich Town 2-0 |
| Premier League | Crystal Palace | 9 | 9 | 1.80 | 1.80 | 1.214 | 1.214 | 12-27 H vs Arsenal 1-1; 12-20 A vs Sunderland 2-2; 12-13 H vs Manchester United 2-1; 12-05 A vs Aston Villa 3-3; 12-02 A vs Chelsea 1-2 |
| Premier League | Everton | 5 | 10 | 1.00 | 2.00 | 0.674 | 1.349 | 12-26 H vs Sunderland 0-2; 12-20 A vs Nottingham Forest 1-2; 12-13 A vs Brighton & Hove Albion 1-2; 12-06 H vs Fulham 2-2; 12-02 A vs Aston Villa 1-2 |
| Premier League | Fulham | 3 | 12 | 0.60 | 2.40 | 0.405 | 1.619 | 12-26 H vs Brighton & Hove Albion 0-4; 12-19 A vs Leeds United 0-3; 12-12 H vs Brentford 0-2; 12-06 A vs Everton 2-2; 12-03 A vs Tottenham Hotspur 1-1 |
| Premier League | Hull City | 6 | 8 | 1.20 | 1.60 | 0.809 | 1.079 | 12-29 H vs Leeds United 0-5; 12-26 H vs Liverpool 1-1; 12-19 A vs Manchester City 1-2; 12-14 H vs Tottenham Hotspur 2-0; 12-05 A vs AFC Bournemouth 2-0 |
| Premier League | Ipswich Town | 1 | 11 | 0.20 | 2.20 | 0.135 | 1.484 | 12-26 H vs Brentford 0-0; 12-20 A vs Brighton & Hove Albion 0-4; 12-12 H vs Newcastle United 0-3; 12-05 A vs Leeds United 1-2; 12-01 A vs Coventry City 0-2 |
| Premier League | Leeds United | 10 | 3 | 2.00 | 0.60 | 1.349 | 0.405 | 12-29 A vs Hull City 5-0; 12-26 A vs Aston Villa 0-2; 12-19 H vs Fulham 3-0; 12-12 A vs Liverpool 0-0; 12-05 H vs Ipswich Town 2-1 |
| Premier League | Liverpool | 5 | 6 | 1.00 | 1.20 | 0.674 | 0.809 | 12-26 A vs Hull City 1-1; 12-19 H vs Tottenham Hotspur 2-1; 12-12 H vs Leeds United 0-0; 12-05 A vs Chelsea 0-3; 12-02 H vs Sunderland 2-1 |
| Premier League | Manchester City | 10 | 6 | 2.00 | 1.20 | 1.349 | 0.809 | 12-26 A vs Newcastle United 2-1; 12-19 H vs Hull City 2-1; 12-12 H vs Chelsea 3-3; 12-05 A vs Brentford 1-1; 12-02 H vs Leeds United 2-0 |
| Premier League | Manchester United | 9 | 8 | 1.80 | 1.60 | 1.214 | 1.079 | 12-27 H vs Nottingham Forest 2-0; 12-20 A vs Arsenal 2-3; 12-13 A vs Crystal Palace 1-2; 12-05 H vs Coventry City 3-1; 12-02 A vs Newcastle United 1-2 |
| Premier League | Newcastle United | 10 | 5 | 2.00 | 1.00 | 1.349 | 0.674 | 12-26 H vs Manchester City 1-2; 12-19 A vs Brentford 4-1; 12-12 A vs Ipswich Town 3-0; 12-06 H vs Sunderland 0-1; 12-02 H vs Manchester United 2-1 |
| Premier League | Nottingham Forest | 5 | 6 | 1.00 | 1.20 | 0.674 | 0.809 | 12-27 A vs Manchester United 0-2; 12-20 H vs Everton 2-1; 12-13 A vs Sunderland 2-2; 12-05 H vs Brighton & Hove Albion 0-0; 12-02 A vs Hull City 1-1 |
| Premier League | Sunderland | 8 | 6 | 1.60 | 1.20 | 1.079 | 0.809 | 12-26 A vs Everton 2-0; 12-20 H vs Crystal Palace 2-2; 12-13 H vs Nottingham Forest 2-2; 12-06 A vs Newcastle United 1-0; 12-02 A vs Liverpool 1-2 |
| Premier League | Tottenham Hotspur | 4 | 6 | 0.80 | 1.20 | 0.540 | 0.809 | 12-29 H vs Brighton & Hove Albion 1-1; 12-26 H vs AFC Bournemouth 1-0; 12-19 A vs Liverpool 1-2; 12-14 A vs Hull City 0-2; 12-06 H vs Arsenal 1-1 |
| LaLiga | Athletic Club | 13 | 6 | 2.60 | 1.20 | 1.589 | 0.733 | 12-21 H vs Real Betis 2-1; 12-13 A vs Deportivo 1-1; 12-09 A vs Rayo Vallecano 5-0; 12-06 H vs Real Madrid 1-1; 11-28 A vs Málaga 4-3 |
| LaLiga | Atlético Madrid | 13 | 12 | 2.60 | 2.40 | 1.589 | 1.467 | 12-20 A vs Celta Vigo 2-0; 12-13 H vs Valencia 2-2; 12-06 H vs Real Betis 5-6; 12-02 A vs Barcelona 1-2; 11-28 A vs Elche 3-2 |
| LaLiga | Barcelona | 20 | 3 | 4.00 | 0.60 | 2.444 | 0.367 | 12-19 H vs Real Sociedad 3-0; 12-12 A vs Málaga 6-0; 12-05 H vs Celta Vigo 4-1; 12-02 H vs Atlético Madrid 2-1; 11-29 A vs Deportivo 5-1 |
| LaLiga | Celta Vigo | 4 | 11 | 0.80 | 2.20 | 0.489 | 1.344 | 12-20 H vs Atlético Madrid 0-2; 12-14 A vs Espanyol 1-1; 12-05 A vs Barcelona 1-4; 11-29 H vs Villarreal 1-2; 11-21 A vs Real Madrid 1-2 |
| LaLiga | Deportivo | 5 | 13 | 1.00 | 2.60 | 0.611 | 1.589 | 12-20 H vs Real Madrid 0-3; 12-13 H vs Athletic Club 1-1; 12-05 A vs Racing Santander 2-1; 11-29 H vs Barcelona 1-5; 11-21 A vs Alavés 1-3 |
| LaLiga | Elche | 3 | 8 | 0.60 | 1.60 | 0.367 | 0.978 | 12-20 A vs Alavés 0-2; 12-11 H vs Sevilla 0-0; 12-06 A vs Osasuna 0-2; 11-28 H vs Atlético Madrid 2-3; 11-23 A vs Levante 1-1 |
| LaLiga | Espanyol | 6 | 3 | 1.20 | 0.60 | 0.733 | 0.367 | 12-19 A vs Valencia 2-0; 12-14 H vs Celta Vigo 1-1; 12-04 A vs Alavés 2-2; 11-30 H vs Getafe 0-0; 11-20 A vs Athletic Club 1-0 |
| LaLiga | Getafe | 1 | 8 | 0.20 | 1.60 | 0.122 | 0.978 | 12-20 H vs Levante 1-0; 12-13 A vs Real Sociedad 0-2; 12-06 H vs Valencia 0-3; 11-30 A vs Espanyol 0-0; 11-22 H vs Atlético Madrid 0-3 |
| LaLiga | Levante | 6 | 10 | 1.20 | 2.00 | 0.733 | 1.222 | 12-20 A vs Getafe 0-1; 12-12 H vs Alavés 3-3; 12-05 A vs Rayo Vallecano 1-2; 11-27 H vs Racing Santander 1-3; 11-23 H vs Elche 1-1 |
| LaLiga | Málaga | 6 | 20 | 1.20 | 4.00 | 0.733 | 2.444 | 12-20 A vs Rayo Vallecano 2-3; 12-12 H vs Barcelona 0-6; 12-07 A vs Sevilla 1-6; 11-28 H vs Athletic Club 3-4; 11-22 A vs Osasuna 0-1 |
| LaLiga | Osasuna | 5 | 9 | 1.00 | 1.80 | 0.611 | 1.100 | 12-19 H vs Villarreal 1-3; 12-13 A vs Real Madrid 0-5; 12-06 H vs Elche 2-0; 11-29 A vs Valencia 1-1; 11-22 H vs Málaga 1-0 |
| LaLiga | Racing Santander | 8 | 10 | 1.60 | 2.00 | 0.978 | 1.222 | 12-19 A vs Sevilla 0-4; 12-12 A vs Real Betis 1-1; 12-05 H vs Deportivo 1-2; 11-27 A vs Levante 3-1; 11-22 H vs Real Sociedad 3-2 |
| LaLiga | Rayo Vallecano | 6 | 10 | 1.20 | 2.00 | 0.733 | 1.222 | 12-20 H vs Málaga 3-2; 12-12 A vs Villarreal 0-2; 12-09 H vs Athletic Club 0-5; 12-05 H vs Levante 2-1; 11-28 A vs Real Betis 1-0 |
| LaLiga | Real Madrid | 14 | 3 | 2.80 | 0.60 | 1.711 | 0.367 | 12-20 A vs Deportivo 3-0; 12-13 H vs Osasuna 5-0; 12-06 A vs Athletic Club 1-1; 12-02 A vs Real Sociedad 4-0; 11-28 H vs Alavés 1-2 |
| LaLiga | Real Sociedad | 5 | 14 | 1.00 | 2.80 | 0.611 | 1.711 | 12-19 A vs Barcelona 0-3; 12-13 H vs Getafe 2-0; 12-05 A vs Villarreal 1-3; 12-02 H vs Real Madrid 0-4; 11-29 H vs Sevilla 2-4 |
| LaLiga | Sevilla | 15 | 4 | 3.00 | 0.80 | 1.833 | 0.489 | 12-19 H vs Racing Santander 4-0; 12-11 A vs Elche 0-0; 12-07 H vs Málaga 6-1; 11-29 A vs Real Sociedad 4-2; 11-21 H vs Real Betis 1-1 |
| LaLiga | Valencia | 7 | 5 | 1.40 | 1.00 | 0.856 | 0.611 | 12-19 H vs Espanyol 0-2; 12-13 A vs Atlético Madrid 2-2; 12-06 A vs Getafe 3-0; 11-29 H vs Osasuna 1-1; 11-21 A vs Rayo Vallecano 1-0 |
| LaLiga | Villarreal | 12 | 6 | 2.40 | 1.20 | 1.467 | 0.733 | 12-19 A vs Osasuna 3-1; 12-12 H vs Rayo Vallecano 2-0; 12-05 H vs Real Sociedad 3-1; 11-29 A vs Celta Vigo 2-1; 11-22 A vs Barcelona 2-3 |
| Ligue 1 | AJ Auxerre | 3 | 6 | 0.60 | 1.20 | 0.426 | 0.853 | 12-11 H vs Toulouse 1-1; 12-05 A vs Lille 1-1; 11-29 H vs Marseille 0-2; 11-21 A vs AS Monaco 1-1; 11-07 H vs Paris FC 0-1 |
| Ligue 1 | AS Monaco | 9 | 8 | 1.80 | 1.60 | 1.279 | 1.137 | 12-13 A vs Stade Rennais 2-4; 12-05 H vs Angers 2-1; 11-29 A vs Lyon 3-1; 11-21 H vs AJ Auxerre 1-1; 11-08 A vs Le Mans 1-1 |
| Ligue 1 | Angers | 4 | 13 | 0.80 | 2.60 | 0.568 | 1.847 | 12-12 H vs Strasbourg 1-0; 12-05 A vs AS Monaco 1-2; 11-28 H vs Lens 2-5; 11-22 A vs Paris FC 0-4; 11-08 H vs Nice 0-2 |
| Ligue 1 | Brest | 7 | 5 | 1.40 | 1.00 | 0.995 | 0.711 | 12-12 H vs Troyes 0-1; 12-06 A vs Stade Rennais 3-4; 11-27 H vs Paris FC 1-0; 11-21 A vs Strasbourg 1-0; 11-08 H vs Lyon 2-0 |
| Ligue 1 | Le Havre AC | 5 | 8 | 1.00 | 1.60 | 0.711 | 1.137 | 12-12 H vs Le Mans 2-0; 12-05 A vs Lens 1-0; 11-28 H vs Strasbourg 1-3; 11-20 A vs Troyes 1-3; 11-08 H vs Lorient 0-2 |
| Ligue 1 | Le Mans | 6 | 6 | 1.20 | 1.20 | 0.853 | 0.853 | 12-12 A vs Le Havre AC 0-2; 12-05 A vs Paris FC 0-0; 11-28 H vs Lille 2-1; 11-22 A vs Marseille 3-2; 11-08 H vs AS Monaco 1-1 |
| Ligue 1 | Lens | 9 | 7 | 1.80 | 1.40 | 1.279 | 0.995 | 12-12 A vs Nice 2-1; 12-05 H vs Le Havre AC 0-1; 11-28 A vs Angers 5-2; 11-21 H vs Toulouse 1-1; 11-08 H vs Marseille 1-2 |
| Ligue 1 | Lille | 4 | 7 | 0.80 | 1.40 | 0.568 | 0.995 | 12-13 A vs Lorient 0-2; 12-05 H vs AJ Auxerre 1-1; 11-28 A vs Le Mans 1-2; 11-21 H vs Lyon 0-1; 11-08 A vs Stade Rennais 2-1 |
| Ligue 1 | Lorient | 7 | 3 | 1.40 | 0.60 | 0.995 | 0.426 | 12-13 H vs Lille 2-0; 12-05 A vs Strasbourg 2-0; 11-28 A vs Paris Saint-Germain 0-2; 11-22 H vs Stade Rennais 1-1; 11-08 A vs Le Havre AC 2-0 |
| Ligue 1 | Lyon | 5 | 8 | 1.00 | 1.60 | 0.711 | 1.137 | 12-13 H vs Marseille 1-2; 12-06 A vs Troyes 2-1; 11-29 H vs AS Monaco 1-3; 11-21 A vs Lille 1-0; 11-08 A vs Brest 0-2 |
| Ligue 1 | Marseille | 9 | 5 | 1.80 | 1.00 | 1.279 | 0.711 | 12-13 A vs Lyon 2-1; 12-06 H vs Nice 1-0; 11-29 A vs AJ Auxerre 2-0; 11-22 H vs Le Mans 2-3; 11-08 A vs Lens 2-1 |
| Ligue 1 | Nice | 9 | 7 | 1.80 | 1.40 | 1.279 | 0.995 | 12-12 H vs Lens 1-2; 12-06 A vs Marseille 0-1; 11-28 H vs Troyes 4-1; 11-21 H vs Paris Saint-Germain 2-3; 11-08 A vs Angers 2-0 |
| Ligue 1 | Paris FC | 5 | 3 | 1.00 | 0.60 | 0.711 | 0.426 | 12-12 A vs Paris Saint-Germain 0-2; 12-05 H vs Le Mans 0-0; 11-27 A vs Brest 0-1; 11-22 H vs Angers 4-0; 11-07 A vs AJ Auxerre 1-0 |
| Ligue 1 | Paris Saint-Germain | 10 | 2 | 2.00 | 0.40 | 1.421 | 0.284 | 12-12 H vs Paris FC 2-0; 12-04 A vs Toulouse 2-0; 11-28 H vs Lorient 2-0; 11-21 A vs Nice 3-2; 11-07 H vs Troyes 1-0 |
| Ligue 1 | Stade Rennais | 12 | 11 | 2.40 | 2.20 | 1.705 | 1.563 | 12-13 H vs AS Monaco 4-2; 12-06 H vs Brest 4-3; 11-29 A vs Toulouse 2-3; 11-22 A vs Lorient 1-1; 11-08 H vs Lille 1-2 |
| Ligue 1 | Strasbourg | 4 | 8 | 0.80 | 1.60 | 0.568 | 1.137 | 12-12 A vs Angers 0-1; 12-05 H vs Lorient 0-2; 11-28 A vs Le Havre AC 3-1; 11-21 H vs Brest 0-1; 11-06 A vs Toulouse 1-3 |
| Ligue 1 | Toulouse | 8 | 7 | 1.60 | 1.40 | 1.137 | 0.995 | 12-11 A vs AJ Auxerre 1-1; 12-04 H vs Paris Saint-Germain 0-2; 11-29 H vs Stade Rennais 3-2; 11-21 A vs Lens 1-1; 11-06 H vs Strasbourg 3-1 |
| Ligue 1 | Troyes | 6 | 8 | 1.20 | 1.60 | 0.853 | 1.137 | 12-12 A vs Brest 1-0; 12-06 H vs Lyon 1-2; 11-28 A vs Nice 1-4; 11-20 H vs Le Havre AC 3-1; 11-07 A vs Paris Saint-Germain 0-1 |
| Serie A | AC Milan | 9 | 3 | 1.80 | 0.60 | 1.101 | 0.367 | 12-19 H vs Como 1-1; 12-13 A vs Napoli 1-1; 12-06 H vs Parma 1-0; 11-30 A vs Cagliari 1-0; 11-22 H vs Frosinone 5-1 |
| Serie A | AS Roma | 10 | 7 | 2.00 | 1.40 | 1.224 | 0.856 | 12-19 H vs Juventus 0-3; 12-13 A vs Lazio 1-2; 12-04 A vs Bologna 0-1; 11-29 H vs Monza 4-0; 11-21 A vs Parma 5-1 |
| Serie A | Atalanta | 13 | 9 | 2.60 | 1.80 | 1.591 | 1.101 | 12-20 H vs Napoli 2-2; 12-14 H vs Genoa 3-0; 12-06 A vs Lazio 2-2; 11-30 A vs Lecce 2-1; 11-22 H vs Internazionale 4-4 |
| Serie A | Bologna | 6 | 4 | 1.20 | 0.80 | 0.734 | 0.489 | 12-20 A vs Fiorentina 3-1; 12-12 A vs Como 1-2; 12-04 H vs AS Roma 1-0; 11-27 A vs Venezia 0-0; 11-22 H vs Udinese 1-1 |
| Serie A | Cagliari | 1 | 7 | 0.20 | 1.40 | 0.122 | 0.856 | 12-20 A vs Torino 0-1; 12-12 H vs Venezia 0-0; 12-07 A vs Fiorentina 1-3; 11-30 H vs AC Milan 0-1; 11-21 A vs Como 0-2 |
| Serie A | Como | 8 | 4 | 1.60 | 0.80 | 0.979 | 0.489 | 12-19 A vs AC Milan 1-1; 12-12 H vs Bologna 2-1; 12-05 A vs Monza 0-2; 11-29 H vs Juventus 3-0; 11-21 H vs Cagliari 2-0 |
| Serie A | Fiorentina | 4 | 9 | 0.80 | 1.80 | 0.489 | 1.101 | 12-20 H vs Bologna 1-3; 12-13 A vs Parma 0-1; 12-07 H vs Cagliari 3-1; 11-29 A vs Udinese 0-1; 11-23 A vs Monza 0-3 |
| Serie A | Frosinone | 13 | 17 | 2.60 | 3.40 | 1.591 | 2.080 | 12-18 H vs Lazio 2-6; 12-11 A vs Udinese 3-2; 12-05 H vs Internazionale 4-4; 11-28 H vs Parma 3-0; 11-22 A vs AC Milan 1-5 |
| Serie A | Genoa | 4 | 11 | 0.80 | 2.20 | 0.489 | 1.346 | 12-20 H vs Udinese 0-2; 12-14 A vs Atalanta 0-3; 12-06 H vs Torino 2-2; 11-28 A vs Internazionale 0-4; 11-22 A vs Sassuolo 2-0 |
| Serie A | Internazionale | 20 | 12 | 4.00 | 2.40 | 2.447 | 1.468 | 12-18 A vs Lecce 5-1; 12-13 H vs Torino 3-3; 12-05 A vs Frosinone 4-4; 11-28 H vs Genoa 4-0; 11-22 A vs Atalanta 4-4 |
| Serie A | Juventus | 12 | 5 | 2.40 | 1.00 | 1.468 | 0.612 | 12-19 A vs AS Roma 3-0; 12-14 H vs Monza 1-2; 12-06 H vs Udinese 4-0; 11-29 A vs Como 0-3; 11-22 H vs Venezia 4-0 |
| Serie A | Lazio | 15 | 6 | 3.00 | 1.20 | 1.835 | 0.734 | 12-18 A vs Frosinone 6-2; 12-13 H vs AS Roma 2-1; 12-06 H vs Atalanta 2-2; 11-28 A vs Torino 2-1; 11-21 H vs Lecce 3-0 |
| Serie A | Lecce | 3 | 11 | 0.60 | 2.20 | 0.367 | 1.346 | 12-18 H vs Internazionale 1-5; 12-12 H vs Sassuolo 0-1; 12-05 A vs Napoli 1-0; 11-30 H vs Atalanta 1-2; 11-21 A vs Lazio 0-3 |
| Serie A | Monza | 9 | 6 | 1.80 | 1.20 | 1.101 | 0.734 | 12-20 A vs Venezia 2-1; 12-14 A vs Juventus 2-1; 12-05 H vs Como 2-0; 11-29 A vs AS Roma 0-4; 11-23 H vs Fiorentina 3-0 |
| Serie A | Napoli | 4 | 4 | 0.80 | 0.80 | 0.489 | 0.489 | 12-20 A vs Atalanta 2-2; 12-13 H vs AC Milan 1-1; 12-05 H vs Lecce 0-1; 11-29 A vs Sassuolo 0-0; 11-21 H vs Torino 1-0 |
| Serie A | Parma | 3 | 13 | 0.60 | 2.60 | 0.367 | 1.591 | 12-19 A vs Sassuolo 1-4; 12-13 H vs Fiorentina 1-0; 12-06 A vs AC Milan 0-1; 11-28 A vs Frosinone 0-3; 11-21 H vs AS Roma 1-5 |
| Serie A | Sassuolo | 6 | 5 | 1.20 | 1.00 | 0.734 | 0.612 | 12-19 H vs Parma 4-1; 12-12 A vs Lecce 1-0; 12-07 A vs Venezia 1-2; 11-29 H vs Napoli 0-0; 11-22 H vs Genoa 0-2 |
| Serie A | Torino | 7 | 8 | 1.40 | 1.60 | 0.856 | 0.979 | 12-20 H vs Cagliari 1-0; 12-13 A vs Internazionale 3-3; 12-06 A vs Genoa 2-2; 11-28 H vs Lazio 1-2; 11-21 A vs Napoli 0-1 |
| Serie A | Udinese | 6 | 8 | 1.20 | 1.60 | 0.734 | 0.979 | 12-20 A vs Genoa 2-0; 12-11 H vs Frosinone 2-3; 12-06 A vs Juventus 0-4; 11-29 H vs Fiorentina 1-0; 11-22 A vs Bologna 1-1 |
| Serie A | Venezia | 3 | 7 | 0.60 | 1.40 | 0.367 | 0.856 | 12-20 H vs Monza 1-2; 12-12 A vs Cagliari 0-0; 12-07 H vs Sassuolo 2-1; 11-27 H vs Bologna 0-0; 11-22 A vs Juventus 0-4 |
| Portuguese Primeira Liga | Académico de Viseu | 5 | 10 | 1.00 | 2.00 | 0.566 | 1.132 | 12-22 A vs Braga 2-3; 12-11 H vs Arouca 1-1; 12-06 A vs FC Famalicao 1-3; 11-28 H vs Alverca 1-2; 11-08 A vs C.D. Nacional 0-1 |
| Portuguese Primeira Liga | Moreirense | 5 | 10 | 1.00 | 2.00 | 0.566 | 1.132 | 12-20 A vs C.D. Nacional 1-1; 12-13 H vs FC Famalicao 2-2; 12-07 A vs Alverca 2-4; 11-28 H vs Santa Clara 0-2; 11-07 A vs Sporting CP 0-1 |
| Portuguese Primeira Liga | Rio Ave | 6 | 9 | 1.20 | 1.80 | 0.679 | 1.019 | 12-21 H vs Benfica 2-5; 12-12 A vs Maritimo 2-1; 12-06 H vs Casa Pia 2-2; 11-28 A vs Arouca 0-0; 11-08 H vs Braga 0-1 |
| Portuguese Primeira Liga | Santa Clara | 9 | 5 | 1.80 | 1.00 | 1.019 | 0.566 | 12-27 H vs Estrela 4-0; 12-20 H vs Vitória de Guimaraes 1-1; 12-12 A vs Estoril 0-2; 12-05 H vs FC Porto 2-2; 11-28 A vs Moreirense 2-0 |
| Portuguese Primeira Liga | Sporting CP | 11 | 5 | 2.20 | 1.00 | 1.245 | 0.566 | 12-22 H vs Estoril 3-1; 12-12 A vs Gil Vicente 4-0; 12-04 H vs Maritimo 3-2; 11-29 A vs FC Porto 0-2; 11-07 H vs Moreirense 1-0 |
| Portuguese Primeira Liga | Vitória de Guimaraes | 5 | 5 | 1.00 | 1.00 | 0.566 | 0.566 | 12-20 A vs Santa Clara 1-1; 12-13 H vs Alverca 2-1; 12-06 A vs Estoril 0-0; 11-28 H vs Estrela 1-1; 11-08 H vs FC Porto 1-2 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol |  | 0 | 0 | 0 | 3.037 | 1.606 | 1.431 | 1.518 |
| Brazilian Serie A |  | 0 | 0 | 0 | 3.037 | 1.606 | 1.431 | 1.518 |
| Colombian Primera A |  | 0 | 0 | 0 | 3.037 | 1.606 | 1.431 | 1.518 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261213, 20261214, 20261219, 20261220, 20261221, 20261226, 20261227, 20261229, 20261230 | 29 | 42 | 44 | 2.966 | 1.448 | 1.517 | 1.483 |
| LaLiga | 20261207, 20261209, 20261211, 20261212, 20261213, 20261214, 20261219, 20261220, 20261221 | 22 | 39 | 33 | 3.273 | 1.773 | 1.500 | 1.636 |
| Ligue 1 | 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213 | 27 | 39 | 37 | 2.815 | 1.444 | 1.370 | 1.407 |
| Bundesliga | 20261204, 20261205, 20261206, 20261211, 20261212, 20261213, 20261218, 20261219, 20261220 | 27 | 53 | 45 | 3.630 | 1.963 | 1.667 | 1.815 |
| Greek Super League | 20261206, 20261207, 20261212, 20261213, 20261214, 20261216, 20261219, 20261220, 20261223 | 22 | 38 | 26 | 2.909 | 1.727 | 1.182 | 1.455 |
| Serie A | 20261206, 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219, 20261220 | 26 | 42 | 43 | 3.269 | 1.615 | 1.654 | 1.635 |
| Liga MX | 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206, 20261210, 20261213 | 11 | 17 | 15 | 2.909 | 1.545 | 1.364 | 1.455 |
| Eredivisie | 20261129, 20261204, 20261205, 20261206, 20261212, 20261213, 20261218, 20261219, 20261220 | 30 | 44 | 39 | 2.767 | 1.467 | 1.300 | 1.383 |
| Portuguese Primeira Liga | 20261214, 20261219, 20261220, 20261221, 20261222, 20261227, 20261228, 20261229, 20261230 | 15 | 28 | 25 | 3.533 | 1.867 | 1.667 | 1.767 |
| Turkish Super Lig | 20261207, 20261211, 20261212, 20261213, 20261214, 20261218, 20261219, 20261220, 20261221 | 19 | 25 | 23 | 2.526 | 1.316 | 1.211 | 1.263 |
| MLS |  | 0 | 0 | 0 | 3.037 | 1.606 | 1.431 | 1.518 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2027-01-01 al 2027-01-03: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 82 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 41 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
