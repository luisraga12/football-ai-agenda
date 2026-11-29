# Tabla de probabilidades Poisson — Semana 2 (Football AI Agenda)

**Partidos:** 2026-11-27 al 2026-11-29, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-11-26. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-11-26.

## (a) Tabla de los 60 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Vie 27 nov | 13:30 | Bundesliga | Werder Bremen | Borussia Mönchengladbach | 2.78 | 0.54 | 83.7% | 11.5% | 4.9% | 64.5% | 39.3% |
| Vie 27 nov | 13:45 | Serie A | Venezia | Bologna | 0.29 | 2.11 | 4.1% | 15.6% | 80.3% | 43.0% | 22.3% |
| Vie 27 nov | 14:00 | Premier League | Nottingham Forest | Chelsea | 1.09 | 0.72 | 44.0% | 32.0% | 24.0% | 27.0% | 33.9% |
| Vie 27 nov | 14:00 | LaLiga | Levante | Racing Santander | 1.50 | 1.55 | 36.8% | 24.1% | 39.2% | 58.7% | 61.1% |
| Sáb 28 nov | 07:00 | LaLiga | Real Betis | Rayo Vallecano | 1.40 | 1.03 | 45.2% | 26.9% | 27.9% | 43.8% | 48.5% |
| Sáb 28 nov | 08:00 | Serie A | Frosinone | Parma | 3.16 | 1.40 | 72.1% | 14.2% | 13.7% | 83.3% | 72.2% |
| Sáb 28 nov | 08:30 | Bundesliga | Hamburg SV | Bayern Munich | 0.95 | 2.74 | 10.4% | 14.7% | 74.9% | 71.2% | 57.3% |
| Sáb 28 nov | 08:30 | Bundesliga | FC Cologne | SV Elversberg | 1.04 | 0.98 | 36.4% | 30.6% | 33.0% | 32.9% | 40.4% |
| Sáb 28 nov | 08:30 | Bundesliga | Mainz | 1. FC Union Berlin | 1.71 | 0.78 | 59.4% | 23.7% | 16.9% | 45.3% | 44.4% |
| Sáb 28 nov | 08:30 | Bundesliga | SC Paderborn 07 | Schalke 04 | 0.79 | 0.17 | 48.7% | 43.6% | 7.7% | 7.4% | 8.7% |
| Sáb 28 nov | 09:00 | Premier League | Manchester United | Brentford | 0.97 | 2.29 | 14.5% | 18.4% | 67.1% | 63.3% | 55.8% |
| Sáb 28 nov | 09:00 | Premier League | Leeds United | Coventry City | 2.33 | 0.66 | 75.0% | 16.3% | 8.8% | 57.3% | 43.4% |
| Sáb 28 nov | 09:15 | LaLiga | Málaga | Athletic Club | 1.00 | 3.25 | 7.9% | 11.5% | 80.6% | 79.6% | 60.7% |
| Sáb 28 nov | 11:00 | Serie A | Torino | Lazio | 0.73 | 2.68 | 7.7% | 13.7% | 78.6% | 66.3% | 48.3% |
| Sáb 28 nov | 11:30 | LaLiga | Elche | Atlético Madrid | 0.27 | 1.18 | 8.3% | 31.5% | 60.2% | 17.8% | 16.2% |
| Sáb 28 nov | 11:30 | Bundesliga | VfB Stuttgart | Eintracht Frankfurt | 0.88 | 0.91 | 32.8% | 32.9% | 34.3% | 26.9% | 35.1% |
| Sáb 28 nov | 11:30 | Premier League | Ipswich Town | Aston Villa | 1.40 | 1.64 | 32.7% | 24.0% | 43.3% | 58.5% | 60.6% |
| Sáb 28 nov | 13:45 | Serie A | Internazionale | Genoa | 0.97 | 1.36 | 26.6% | 27.5% | 45.9% | 41.1% | 46.0% |
| Sáb 28 nov | 14:00 | LaLiga | Real Madrid | Alavés | 4.65 | 0.66 | 94.8% | 3.7% | 1.5% | 90.0% | 48.1% |
| Sáb 28 nov | 17:30 | MLS | FC Cincinnati | Nashville SC | 0.60 | 0.73 | 26.4% | 39.3% | 34.3% | 15.1% | 23.5% |
| Sáb 28 nov | 19:00 | Liga MX | Atlas | Toluca | 1.53 | 3.55 | 12.5% | 12.6% | 75.0% | 88.2% | 76.1% |
| Sáb 28 nov | 19:30 | MLS | LAFC | St. Louis CITY SC | 1.81 | 1.38 | 47.7% | 22.9% | 29.4% | 61.7% | 62.5% |
| Sáb 28 nov | 21:10 | Liga MX | América | Monterrey | 1.19 | 1.18 | 36.3% | 27.8% | 35.8% | 42.4% | 48.3% |
| Sáb 28 nov | 22:00 | MLS | Portland Timbers | FC Dallas | 1.26 | 1.67 | 29.0% | 24.1% | 47.0% | 56.2% | 58.2% |
| Dom 29 nov | 04:30 | Turkish Super Lig | Çorum FK | Kocaelispor | 0.91 | 2.05 | 15.8% | 20.4% | 63.8% | 56.6% | 51.9% |
| Dom 29 nov | 05:15 | Eredivisie | ADO Den Haag | FC Utrecht | 1.54 | 1.76 | 33.9% | 22.9% | 43.2% | 64.0% | 65.0% |
| Dom 29 nov | 05:30 | Serie A | Udinese | Fiorentina | 1.29 | 1.91 | 25.7% | 22.3% | 52.1% | 62.0% | 61.7% |
| Dom 29 nov | 06:00 | Premier League | Everton | Liverpool | 0.47 | 2.03 | 7.4% | 18.1% | 74.5% | 45.4% | 32.3% |
| Dom 29 nov | 07:00 | LaLiga | Valencia | Osasuna | 0.50 | 0.92 | 19.1% | 36.6% | 44.3% | 17.2% | 23.7% |
| Dom 29 nov | 07:00 | Turkish Super Lig | Eyupspor | Istanbul Basaksehir | 0.21 | 3.22 | 1.0% | 5.8% | 93.2% | 66.5% | 17.9% |
| Dom 29 nov | 07:30 | Eredivisie | Feyenoord Rotterdam | Ajax Amsterdam | 1.01 | 3.67 | 6.0% | 9.2% | 84.8% | 84.5% | 61.8% |
| Dom 29 nov | 07:30 | Eredivisie | Fortuna Sittard | Heerenveen | 0.77 | 1.74 | 16.2% | 23.3% | 60.5% | 45.8% | 44.2% |
| Dom 29 nov | 08:00 | Serie A | Sassuolo | Napoli | 0.82 | 3.25 | 5.9% | 10.3% | 83.8% | 77.3% | 53.8% |
| Dom 29 nov | 08:00 | Ligue 1 | AJ Auxerre | Marseille | 1.87 | 3.42 | 18.2% | 14.5% | 67.3% | 89.8% | 81.9% |
| Dom 29 nov | 08:05 | Premier League | Brighton & Hove Albion | Newcastle United | 1.55 | 0.41 | 66.0% | 24.5% | 9.5% | 31.3% | 26.5% |
| Dom 29 nov | 08:05 | Premier League | Crystal Palace | Hull City | 0.58 | 1.54 | 13.9% | 25.4% | 60.7% | 35.5% | 34.6% |
| Dom 29 nov | 08:05 | Premier League | Fulham | AFC Bournemouth | 0.19 | 0.68 | 9.5% | 47.6% | 42.9% | 5.8% | 8.7% |
| Dom 29 nov | 08:05 | Premier League | Sunderland | Tottenham Hotspur | 0.16 | 0.92 | 6.1% | 39.1% | 54.8% | 9.5% | 8.7% |
| Dom 29 nov | 08:30 | Bundesliga | SC Freiburg | RB Leipzig | 1.99 | 2.22 | 35.7% | 20.0% | 44.2% | 79.1% | 76.9% |
| Dom 29 nov | 09:15 | LaLiga | Deportivo | Barcelona | 1.06 | 3.77 | 6.1% | 9.0% | 84.8% | 86.0% | 64.0% |
| Dom 29 nov | 09:45 | Eredivisie | PEC Zwolle | AZ Alkmaar | 1.65 | 0.96 | 53.6% | 24.6% | 21.9% | 48.2% | 49.7% |
| Dom 29 nov | 10:00 | Turkish Super Lig | Fenerbahce | Erzurum BB | 2.17 | 0.94 | 65.4% | 19.4% | 15.2% | 60.3% | 54.2% |
| Dom 29 nov | 10:15 | Ligue 1 | Toulouse | Stade Rennais | 2.91 | 1.01 | 76.1% | 13.8% | 10.1% | 75.1% | 60.2% |
| Dom 29 nov | 10:30 | Premier League | Arsenal | Manchester City | 2.44 | 0.25 | 86.0% | 11.5% | 2.5% | 50.4% | 19.9% |
| Dom 29 nov | 10:30 | Bundesliga | TSG Hoffenheim | FC Augsburg | 2.88 | 1.09 | 74.1% | 14.5% | 11.4% | 75.6% | 62.5% |
| Dom 29 nov | 11:00 | Serie A | AS Roma | Monza | 5.85 | 1.19 | 95.1% | 3.1% | 1.8% | 97.1% | 69.4% |
| Dom 29 nov | 11:30 | LaLiga | Celta Vigo | Villarreal | 0.50 | 1.33 | 13.9% | 28.6% | 57.5% | 27.7% | 28.9% |
| Dom 29 nov | 12:30 | Bundesliga | Borussia Dortmund | Bayer Leverkusen | 1.71 | 0.65 | 62.9% | 23.3% | 13.8% | 41.9% | 39.2% |
| Dom 29 nov | 13:00 | Eredivisie | NEC Nijmegen | FC Twente | 0.73 | 3.82 | 3.3% | 6.8% | 89.9% | 83.2% | 50.7% |
| Dom 29 nov | 13:45 | Serie A | Como | Juventus | 0.94 | 0.64 | 41.0% | 35.1% | 23.9% | 21.0% | 28.7% |
| Dom 29 nov | 13:45 | Ligue 1 | Lyon | AS Monaco | 1.21 | 0.51 | 53.8% | 30.7% | 15.5% | 24.8% | 27.9% |
| Dom 29 nov | 14:00 | LaLiga | Real Sociedad | Sevilla | 2.93 | 1.48 | 67.2% | 15.9% | 17.0% | 81.5% | 73.0% |
| Dom 29 nov | 15:30 | Brazilian Serie A | Corinthians | Grêmio | 0.95 | 0.76 | 38.5% | 33.7% | 27.8% | 24.6% | 32.7% |
| Dom 29 nov | 15:30 | Brazilian Serie A | Internacional | Red Bull Bragantino | 1.41 | 1.99 | 27.2% | 21.7% | 51.1% | 66.1% | 65.3% |
| Dom 29 nov | 15:30 | Brazilian Serie A | Mirassol | Athletico-PR | 1.06 | 1.11 | 34.1% | 29.4% | 36.5% | 36.8% | 43.7% |
| Dom 29 nov | 16:30 | Brazilian Serie A | Atlético-MG | Vasco da Gama | 0.74 | 1.52 | 18.2% | 25.9% | 55.8% | 39.3% | 40.9% |
| Dom 29 nov | 17:30 | Argentine Liga Profesional de Fútbol | Boca Juniors | Gimnasia La Plata | 1.09 | 0.24 | 57.8% | 34.0% | 8.3% | 15.0% | 14.3% |
| Dom 29 nov | 17:30 | Colombian Primera A | Independiente Medellín | Once Caldas | 1.39 | 0.33 | 64.2% | 27.1% | 8.7% | 24.9% | 21.2% |
| Dom 29 nov | 19:07 | Liga MX | Guadalajara | Pachuca | 1.09 | 1.18 | 33.4% | 28.5% | 38.0% | 39.7% | 46.0% |
| Dom 29 nov | 21:00 | Liga MX | Cruz Azul | León | 1.70 | 1.38 | 45.2% | 23.6% | 31.2% | 59.5% | 61.2% |

Promedios de la tabla: xG local 1.41, xG visitante 1.52; P(1) media 36.5%, P(X) media 22.4%, P(2) media 41.1%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | Boca Juniors | 7 | 1 | 1.40 | 0.20 | 1.153 | 0.165 | 11-26 H vs Independiente Rivadavia 2-0; 11-07 H vs Defensa y Justicia 1-0; 11-01 H vs River Plate 1-0; 10-25 A vs Independiente 1-0; 10-17 H vs Talleres (Córdoba) 2-1 |
| Argentine Liga Profesional de Fútbol | Gimnasia La Plata | 9 | 4 | 1.80 | 0.80 | 1.482 | 0.659 | 11-05 H vs Belgrano (Córdoba) 2-1; 10-30 A vs Estudiantes de Río Cuarto 2-1; 10-23 H vs Sarmiento (Junín) 2-0; 10-15 A vs Huracán 2-1; 10-09 H vs Atlético Tucumán 1-1 |
| Brazilian Serie A | Athletico-PR | 7 | 10 | 1.40 | 2.00 | 1.171 | 1.673 | 11-22 H vs Remo 4-2; 11-18 A vs Flamengo 1-2; 11-04 H vs Vasco da Gama 1-3; 10-30 A vs Grêmio 0-2; 10-24 A vs Vitória 1-1 |
| Brazilian Serie A | Atlético-MG | 3 | 6 | 0.60 | 1.20 | 0.502 | 1.004 | 11-25 H vs Corinthians 1-1; 11-14 A vs Mirassol 0-0; 11-05 A vs Botafogo 0-1; 10-29 H vs Cruzeiro 0-1; 10-26 A vs Flamengo 2-3 |
| Brazilian Serie A | Corinthians | 9 | 4 | 1.80 | 0.80 | 1.505 | 0.669 | 11-25 A vs Atlético-MG 1-1; 11-19 H vs Botafogo 4-0; 11-05 A vs São Paulo 0-0; 10-30 H vs Mirassol 2-0; 10-24 A vs Vasco da Gama 2-3 |
| Brazilian Serie A | Grêmio | 6 | 3 | 1.20 | 0.60 | 1.004 | 0.502 | 11-24 A vs Santos 2-0; 11-19 H vs Bahia 0-0; 11-04 A vs Flamengo 1-3; 10-30 H vs Athletico Paranaense 2-0; 10-26 A vs Coritiba 1-0 |
| Brazilian Serie A | Internacional | 8 | 9 | 1.60 | 1.80 | 1.338 | 1.505 | 11-23 H vs Vitória 2-5; 11-19 A vs Vasco da Gama 1-2; 11-04 H vs Coritiba 1-0; 10-28 A vs Fluminense 1-2; 10-24 H vs Botafogo 3-0 |
| Brazilian Serie A | Mirassol | 3 | 5 | 0.60 | 1.00 | 0.502 | 0.836 | 11-22 A vs Fluminense 0-1; 11-14 H vs Atlético-MG 0-0; 11-03 A vs Chapecoense 2-1; 10-30 A vs Corinthians 0-2; 10-24 H vs São Paulo 1-1 |
| Brazilian Serie A | Red Bull Bragantino | 7 | 5 | 1.40 | 1.00 | 1.171 | 0.836 | 11-22 H vs Vasco da Gama 1-0; 11-19 A vs Vitória 1-2; 11-02 H vs Santos 2-1; 10-28 H vs Chapecoense 3-0; 10-24 A vs Palmeiras 0-2 |
| Brazilian Serie A | Vasco da Gama | 8 | 7 | 1.60 | 1.40 | 1.338 | 1.171 | 11-22 A vs Red Bull Bragantino 0-1; 11-19 H vs Internacional 2-1; 11-14 A vs Chapecoense 2-0; 11-04 A vs Athletico Paranaense 3-1; 10-29 H vs Flamengo 1-4 |
| Colombian Primera A | Independiente Medellín | 8 | 4 | 1.60 | 0.80 | 1.422 | 0.711 | 11-26 A vs Atlético Nacional 1-3; 11-20 H vs Independiente Santa Fe 1-0; 11-14 A vs Águilas Doradas 1-0; 11-07 A vs Fortaleza CEIF 3-0; 11-01 H vs Alianza FC 2-1 |
| Colombian Primera A | Once Caldas | 3 | 4 | 0.60 | 0.80 | 0.533 | 0.711 | 11-25 A vs Independiente Santa Fe 0-3; 11-22 H vs Atlético Nacional 0-0; 11-14 A vs Atlético Nacional 1-1; 11-07 H vs Águilas Doradas 1-0; 10-28 H vs Alianza FC 1-0 |
| Premier League | AFC Bournemouth | 11 | 1 | 2.20 | 0.20 | 1.630 | 0.148 | 11-21 H vs Nottingham Forest 2-0; 11-08 A vs Ipswich Town 2-1; 10-31 H vs Leeds United 2-0; 10-25 A vs Manchester United 3-0; 10-18 H vs Sunderland 2-0 |
| Premier League | Arsenal | 7 | 2 | 1.40 | 0.40 | 1.037 | 0.296 | 11-21 A vs Newcastle United 2-2; 11-07 H vs Hull City 1-0; 11-01 A vs Liverpool 1-0; 10-24 H vs Everton 2-0; 10-18 A vs Nottingham Forest 1-0 |
| Premier League | Aston Villa | 8 | 6 | 1.60 | 1.20 | 1.185 | 0.889 | 11-21 H vs Sunderland 0-0; 11-08 A vs Manchester United 4-4; 10-31 H vs Fulham 1-1; 10-24 H vs Manchester City 2-1; 10-17 A vs Newcastle United 1-0 |
| Premier League | Brentford | 8 | 5 | 1.60 | 1.00 | 1.185 | 0.741 | 11-23 H vs Everton 4-0; 11-08 A vs Brighton & Hove Albion 0-2; 10-31 H vs Nottingham Forest 2-0; 10-25 A vs Hull City 1-1; 10-17 H vs Liverpool 1-2 |
| Premier League | Brighton & Hove Albion | 8 | 4 | 1.60 | 0.80 | 1.185 | 0.593 | 11-22 A vs Hull City 0-2; 11-08 H vs Brentford 2-0; 10-31 A vs Manchester City 1-0; 10-25 A vs Liverpool 0-2; 10-18 H vs Crystal Palace 5-0 |
| Premier League | Chelsea | 5 | 7 | 1.00 | 1.40 | 0.741 | 1.037 | 11-21 H vs Leeds United 1-4; 11-08 A vs Sunderland 0-1; 10-31 H vs Manchester United 2-0; 10-24 H vs Tottenham Hotspur 0-2; 10-17 A vs Everton 2-0 |
| Premier League | Coventry City | 8 | 10 | 1.60 | 2.00 | 1.185 | 1.481 | 11-21 H vs Crystal Palace 3-2; 11-06 A vs Everton 1-3; 10-31 H vs Sunderland 3-1; 10-24 H vs Fulham 0-1; 10-19 A vs Tottenham Hotspur 1-3 |
| Premier League | Crystal Palace | 3 | 15 | 0.60 | 3.00 | 0.444 | 2.222 | 11-21 A vs Coventry City 2-3; 11-08 H vs Liverpool 1-3; 10-31 A vs Tottenham Hotspur 0-2; 10-25 H vs Newcastle United 0-2; 10-18 A vs Brighton & Hove Albion 0-5 |
| Premier League | Everton | 4 | 9 | 0.80 | 1.80 | 0.593 | 1.333 | 11-23 A vs Brentford 0-4; 11-06 H vs Coventry City 3-1; 11-02 A vs Newcastle United 1-0; 10-24 A vs Arsenal 0-2; 10-17 H vs Chelsea 0-2 |
| Premier League | Fulham | 5 | 3 | 1.00 | 0.60 | 0.741 | 0.444 | 11-21 A vs Manchester City 1-1; 11-07 H vs Newcastle United 1-1; 10-31 A vs Aston Villa 1-1; 10-24 A vs Coventry City 1-0; 10-17 H vs Hull City 1-0 |
| Premier League | Hull City | 5 | 5 | 1.00 | 1.00 | 0.741 | 0.741 | 11-22 H vs Brighton & Hove Albion 2-0; 11-07 A vs Arsenal 0-1; 10-31 H vs Ipswich Town 2-2; 10-25 H vs Brentford 1-1; 10-17 A vs Fulham 0-1 |
| Premier League | Ipswich Town | 6 | 10 | 1.20 | 2.00 | 0.889 | 1.481 | 11-21 A vs Tottenham Hotspur 0-2; 11-08 H vs AFC Bournemouth 1-2; 10-31 A vs Hull City 2-2; 10-23 H vs Nottingham Forest 1-1; 10-17 A vs Manchester City 2-3 |
| Premier League | Leeds United | 6 | 4 | 1.20 | 0.80 | 0.889 | 0.593 | 11-21 A vs Chelsea 4-1; 11-07 H vs Tottenham Hotspur 1-0; 10-31 A vs AFC Bournemouth 0-2; 10-25 A vs Sunderland 0-0; 10-18 H vs Manchester United 1-1 |
| Premier League | Liverpool | 11 | 3 | 2.20 | 0.60 | 1.630 | 0.444 | 11-22 H vs Manchester United 4-0; 11-08 A vs Crystal Palace 3-1; 11-01 H vs Arsenal 0-1; 10-25 H vs Brighton & Hove Albion 2-0; 10-17 A vs Brentford 2-1 |
| Premier League | Manchester City | 6 | 9 | 1.20 | 1.80 | 0.889 | 1.333 | 11-21 H vs Fulham 1-1; 11-07 A vs Nottingham Forest 1-3; 10-31 H vs Brighton & Hove Albion 0-1; 10-24 A vs Aston Villa 1-2; 10-17 H vs Ipswich Town 3-2 |
| Premier League | Manchester United | 5 | 14 | 1.00 | 2.80 | 0.741 | 2.074 | 11-22 A vs Liverpool 0-4; 11-08 H vs Aston Villa 4-4; 10-31 A vs Chelsea 0-2; 10-25 H vs AFC Bournemouth 0-3; 10-18 A vs Leeds United 1-1 |
| Premier League | Newcastle United | 5 | 5 | 1.00 | 1.00 | 0.741 | 0.741 | 11-21 H vs Arsenal 2-2; 11-07 A vs Fulham 1-1; 11-02 H vs Everton 0-1; 10-25 A vs Crystal Palace 2-0; 10-17 H vs Aston Villa 0-1 |
| Premier League | Nottingham Forest | 4 | 7 | 0.80 | 1.40 | 0.593 | 1.037 | 11-21 A vs AFC Bournemouth 0-2; 11-07 H vs Manchester City 3-1; 10-31 A vs Brentford 0-2; 10-23 A vs Ipswich Town 1-1; 10-18 H vs Arsenal 0-1 |
| Premier League | Sunderland | 2 | 5 | 0.40 | 1.00 | 0.296 | 0.741 | 11-21 A vs Aston Villa 0-0; 11-08 H vs Chelsea 1-0; 10-31 A vs Coventry City 1-3; 10-25 H vs Leeds United 0-0; 10-18 A vs AFC Bournemouth 0-2 |
| Premier League | Tottenham Hotspur | 9 | 2 | 1.80 | 0.40 | 1.333 | 0.296 | 11-21 H vs Ipswich Town 2-0; 11-07 A vs Leeds United 0-1; 10-31 H vs Crystal Palace 2-0; 10-24 A vs Chelsea 2-0; 10-19 H vs Coventry City 3-1 |
| LaLiga | Alavés | 6 | 10 | 1.20 | 2.00 | 1.053 | 1.754 | 11-21 H vs Deportivo 3-1; 11-06 A vs Sevilla 0-0; 10-31 A vs Barcelona 1-6; 10-23 H vs Málaga 1-1; 10-18 A vs Celta Vigo 1-2 |
| LaLiga | Athletic Club | 8 | 6 | 1.60 | 1.20 | 1.404 | 1.053 | 11-20 H vs Espanyol 0-1; 11-07 A vs Osasuna 1-1; 11-01 H vs Real Sociedad 2-1; 10-25 H vs Getafe 4-0; 10-21 A vs Levante 1-3 |
| LaLiga | Atlético Madrid | 8 | 2 | 1.60 | 0.40 | 1.404 | 0.351 | 11-22 A vs Getafe 3-0; 11-08 H vs Barcelona 1-2; 10-31 A vs Levante 2-0; 10-24 H vs Deportivo 1-0; 10-17 A vs Espanyol 1-0 |
| LaLiga | Barcelona | 17 | 8 | 3.40 | 1.60 | 2.982 | 1.404 | 11-22 H vs Villarreal 3-2; 11-08 A vs Atlético Madrid 2-1; 10-31 H vs Alavés 6-1; 10-25 H vs Real Madrid 1-2; 10-17 A vs Real Betis 5-2 |
| LaLiga | Celta Vigo | 3 | 6 | 0.60 | 1.20 | 0.526 | 1.053 | 11-21 A vs Real Madrid 1-2; 11-08 H vs Levante 0-0; 10-31 A vs Rayo Vallecano 0-3; 10-25 H vs Real Betis 0-0; 10-18 H vs Alavés 2-1 |
| LaLiga | Deportivo | 4 | 6 | 0.80 | 1.20 | 0.702 | 1.053 | 11-21 A vs Alavés 1-3; 11-07 A vs Espanyol 0-0; 11-02 H vs Osasuna 2-1; 10-24 A vs Atlético Madrid 0-1; 10-16 H vs Levante 1-1 |
| LaLiga | Elche | 4 | 4 | 0.80 | 0.80 | 0.702 | 0.702 | 11-23 A vs Levante 1-1; 11-08 H vs Real Betis 0-2; 11-01 H vs Valencia 0-1; 10-24 A vs Rayo Vallecano 3-0; 10-17 A vs Villarreal 0-0 |
| LaLiga | Levante | 5 | 6 | 1.00 | 1.20 | 0.877 | 1.053 | 11-23 H vs Elche 1-1; 11-08 A vs Celta Vigo 0-0; 10-31 H vs Atlético Madrid 0-2; 10-25 A vs Real Sociedad 1-2; 10-21 H vs Athletic Club 3-1 |
| LaLiga | Málaga | 5 | 11 | 1.00 | 2.20 | 0.877 | 1.930 | 11-22 A vs Osasuna 0-1; 11-07 H vs Racing Santander 1-2; 10-31 A vs Real Betis 1-2; 10-23 A vs Alavés 1-1; 10-18 H vs Real Sociedad 2-5 |
| LaLiga | Osasuna | 5 | 5 | 1.00 | 1.00 | 0.877 | 0.877 | 11-22 H vs Málaga 1-0; 11-07 H vs Athletic Club 1-1; 11-02 A vs Deportivo 1-2; 10-26 A vs Sevilla 0-2; 10-18 H vs Racing Santander 2-0 |
| LaLiga | Racing Santander | 7 | 9 | 1.40 | 1.80 | 1.228 | 1.579 | 11-22 H vs Real Sociedad 3-2; 11-07 A vs Málaga 2-1; 11-01 H vs Real Madrid 0-3; 10-24 H vs Espanyol 2-1; 10-18 A vs Osasuna 0-2 |
| LaLiga | Rayo Vallecano | 4 | 6 | 0.80 | 1.20 | 0.702 | 1.053 | 11-21 H vs Valencia 0-1; 11-08 A vs Real Sociedad 0-1; 10-31 H vs Celta Vigo 3-0; 10-24 H vs Elche 0-3; 10-19 A vs Getafe 1-1 |
| LaLiga | Real Betis | 7 | 7 | 1.40 | 1.40 | 1.228 | 1.228 | 11-21 A vs Sevilla 1-1; 11-08 A vs Elche 2-0; 10-31 H vs Málaga 2-1; 10-25 A vs Celta Vigo 0-0; 10-17 H vs Barcelona 2-5 |
| LaLiga | Real Madrid | 14 | 3 | 2.80 | 0.60 | 2.456 | 0.526 | 11-21 H vs Celta Vigo 2-1; 11-07 A vs Valencia 3-0; 11-01 A vs Racing Santander 3-0; 10-25 A vs Barcelona 2-1; 10-18 H vs Sevilla 4-1 |
| LaLiga | Real Sociedad | 11 | 8 | 2.20 | 1.60 | 1.930 | 1.404 | 11-22 A vs Racing Santander 2-3; 11-08 H vs Rayo Vallecano 1-0; 11-01 A vs Athletic Club 1-2; 10-25 H vs Levante 2-1; 10-18 A vs Málaga 5-2 |
| LaLiga | Sevilla | 5 | 8 | 1.00 | 1.60 | 0.877 | 1.404 | 11-21 H vs Real Betis 1-1; 11-06 H vs Alavés 0-0; 11-01 A vs Getafe 1-3; 10-26 H vs Osasuna 2-0; 10-18 A vs Real Madrid 1-4 |
| LaLiga | Valencia | 3 | 5 | 0.60 | 1.00 | 0.526 | 0.877 | 11-21 A vs Rayo Vallecano 1-0; 11-07 H vs Real Madrid 0-3; 11-01 A vs Elche 1-0; 10-24 H vs Villarreal 1-2; 10-17 H vs Athletic Club 0-0 |
| LaLiga | Villarreal | 6 | 5 | 1.20 | 1.00 | 1.053 | 0.877 | 11-22 A vs Barcelona 2-3; 11-08 H vs Getafe 2-0; 10-30 H vs Espanyol 0-1; 10-24 A vs Valencia 2-1; 10-17 H vs Elche 0-0 |
| Ligue 1 | AJ Auxerre | 6 | 9 | 1.20 | 1.80 | 0.900 | 1.350 | 11-21 A vs AS Monaco 1-1; 11-07 H vs Paris FC 0-1; 11-01 A vs Strasbourg 1-5; 10-25 H vs Le Mans 1-1; 10-18 A vs Le Havre AC 3-1 |
| Ligue 1 | AS Monaco | 4 | 7 | 0.80 | 1.40 | 0.600 | 1.050 | 11-21 H vs AJ Auxerre 1-1; 11-08 A vs Le Mans 1-1; 11-01 A vs Paris FC 1-3; 10-25 H vs Lille 1-1; 10-18 A vs Lorient 0-1 |
| Ligue 1 | Lyon | 5 | 5 | 1.00 | 1.00 | 0.750 | 0.750 | 11-21 A vs Lille 1-0; 11-08 A vs Brest 0-2; 11-01 H vs Angers 2-0; 10-26 A vs Paris Saint-Germain 0-2; 10-18 H vs Nice 2-1 |
| Ligue 1 | Marseille | 15 | 9 | 3.00 | 1.80 | 2.250 | 1.350 | 11-22 H vs Le Mans 2-3; 11-08 A vs Lens 2-1; 11-01 H vs Toulouse 2-0; 10-25 H vs Le Havre AC 4-3; 10-18 A vs Angers 5-2 |
| Ligue 1 | Stade Rennais | 10 | 12 | 2.00 | 2.40 | 1.500 | 1.800 | 11-22 A vs Lorient 1-1; 11-08 H vs Lille 1-2; 10-30 A vs Nice 2-5; 10-25 H vs Strasbourg 3-0; 10-18 A vs Paris FC 3-4 |
| Ligue 1 | Toulouse | 7 | 4 | 1.40 | 0.80 | 1.050 | 0.600 | 11-21 A vs Lens 1-1; 11-06 H vs Strasbourg 3-1; 11-01 A vs Marseille 0-2; 10-25 H vs Troyes 0-0; 10-16 A vs Le Mans 3-0 |
| Bundesliga | 1. FC Union Berlin | 3 | 9 | 0.60 | 1.80 | 0.400 | 1.200 | 11-21 H vs RB Leipzig 1-5; 11-08 A vs SC Freiburg 0-2; 11-01 H vs FC Cologne 1-1; 10-24 A vs FC Augsburg 1-1; 10-17 H vs Borussia Dortmund 0-0 |
| Bundesliga | Bayer Leverkusen | 10 | 9 | 2.00 | 1.80 | 1.333 | 1.200 | 11-21 H vs SC Paderborn 07 4-0; 11-08 A vs FC Cologne 2-1; 10-31 H vs VfB Stuttgart 2-4; 10-25 A vs TSG Hoffenheim 0-3; 10-18 H vs SC Freiburg 2-1 |
| Bundesliga | Bayern Munich | 14 | 6 | 2.80 | 1.20 | 1.867 | 0.800 | 11-20 H vs FC Cologne 1-1; 11-07 A vs Mainz 2-1; 10-31 H vs Borussia Dortmund 2-2; 10-25 A vs SC Freiburg 3-1; 10-17 H vs RB Leipzig 6-1 |
| Bundesliga | Borussia Dortmund | 6 | 3 | 1.20 | 0.60 | 0.800 | 0.400 | 11-21 A vs Borussia Mönchengladbach 1-0; 11-07 H vs SV Elversberg 2-1; 10-31 A vs Bayern Munich 2-2; 10-24 H vs Eintracht Frankfurt 1-0; 10-17 A vs 1. FC Union Berlin 0-0 |
| Bundesliga | Borussia Mönchengladbach | 5 | 8 | 1.00 | 1.60 | 0.667 | 1.067 | 11-21 H vs Borussia Dortmund 0-1; 11-06 A vs Hamburg SV 1-3; 10-31 H vs SC Paderborn 07 0-0; 10-23 A vs VfB Stuttgart 3-2; 10-18 H vs TSG Hoffenheim 1-2 |
| Bundesliga | Eintracht Frankfurt | 7 | 4 | 1.40 | 0.80 | 0.933 | 0.533 | 11-21 H vs TSG Hoffenheim 1-0; 11-07 A vs SC Paderborn 07 2-2; 11-01 H vs Hamburg SV 3-1; 10-24 A vs Borussia Dortmund 0-1; 10-16 H vs FC Cologne 1-0 |
| Bundesliga | FC Augsburg | 10 | 13 | 2.00 | 2.60 | 1.333 | 1.733 | 11-22 H vs Mainz 3-1; 11-07 A vs RB Leipzig 2-5; 10-31 H vs SC Freiburg 1-2; 10-24 H vs 1. FC Union Berlin 1-1; 10-17 A vs SV Elversberg 3-4 |
| Bundesliga | FC Cologne | 3 | 5 | 0.60 | 1.00 | 0.400 | 0.667 | 11-20 A vs Bayern Munich 1-1; 11-08 H vs Bayer Leverkusen 1-2; 11-01 A vs 1. FC Union Berlin 1-1; 10-24 H vs Schalke 04 0-0; 10-16 A vs Eintracht Frankfurt 0-1 |
| Bundesliga | Hamburg SV | 5 | 9 | 1.00 | 1.80 | 0.667 | 1.200 | 11-22 A vs Werder Bremen 0-4; 11-06 H vs Borussia Mönchengladbach 3-1; 11-01 A vs Eintracht Frankfurt 1-3; 10-24 A vs SC Paderborn 07 0-1; 10-17 H vs VfB Stuttgart 1-0 |
| Bundesliga | Mainz | 6 | 12 | 1.20 | 2.40 | 0.800 | 1.600 | 11-22 A vs FC Augsburg 1-3; 11-07 H vs Bayern Munich 1-2; 10-30 A vs SV Elversberg 1-4; 10-24 H vs Werder Bremen 2-3; 10-17 A vs Schalke 04 1-0 |
| Bundesliga | RB Leipzig | 17 | 9 | 3.40 | 1.80 | 2.267 | 1.200 | 11-21 A vs 1. FC Union Berlin 5-1; 11-07 H vs FC Augsburg 5-2; 10-31 A vs Schalke 04 2-0; 10-24 H vs SV Elversberg 4-0; 10-17 A vs Bayern Munich 1-6 |
| Bundesliga | SC Freiburg | 7 | 6 | 1.40 | 1.20 | 0.933 | 0.800 | 11-21 A vs SV Elversberg 1-0; 11-08 H vs 1. FC Union Berlin 2-0; 10-31 A vs FC Augsburg 2-1; 10-25 H vs Bayern Munich 1-3; 10-18 A vs Bayer Leverkusen 1-2 |
| Bundesliga | SC Paderborn 07 | 5 | 8 | 1.00 | 1.60 | 0.667 | 1.067 | 11-21 A vs Bayer Leverkusen 0-4; 11-07 H vs Eintracht Frankfurt 2-2; 10-31 A vs Borussia Mönchengladbach 0-0; 10-24 H vs Hamburg SV 1-0; 10-17 A vs Werder Bremen 2-2 |
| Bundesliga | SV Elversberg | 9 | 11 | 1.80 | 2.20 | 1.200 | 1.467 | 11-21 H vs SC Freiburg 0-1; 11-07 A vs Borussia Dortmund 1-2; 10-30 H vs Mainz 4-1; 10-24 A vs RB Leipzig 0-4; 10-17 H vs FC Augsburg 4-3 |
| Bundesliga | Schalke 04 | 1 | 5 | 0.20 | 1.00 | 0.133 | 0.667 | 11-21 H vs VfB Stuttgart 0-0; 11-08 A vs TSG Hoffenheim 1-2; 10-31 H vs RB Leipzig 0-2; 10-24 A vs FC Cologne 0-0; 10-17 H vs Mainz 0-1 |
| Bundesliga | TSG Hoffenheim | 7 | 5 | 1.40 | 1.00 | 0.933 | 0.667 | 11-21 A vs Eintracht Frankfurt 0-1; 11-08 H vs Schalke 04 2-1; 10-31 A vs Werder Bremen 0-2; 10-25 H vs Bayer Leverkusen 3-0; 10-18 A vs Borussia Mönchengladbach 2-1 |
| Bundesliga | VfB Stuttgart | 7 | 6 | 1.40 | 1.20 | 0.933 | 0.800 | 11-21 A vs Schalke 04 0-0; 11-07 H vs Werder Bremen 1-0; 10-31 A vs Bayer Leverkusen 4-2; 10-23 H vs Borussia Mönchengladbach 2-3; 10-17 A vs Hamburg SV 0-1 |
| Bundesliga | Werder Bremen | 11 | 5 | 2.20 | 1.00 | 1.467 | 0.667 | 11-22 H vs Hamburg SV 4-0; 11-07 A vs VfB Stuttgart 0-1; 10-31 H vs TSG Hoffenheim 2-0; 10-24 A vs Mainz 3-2; 10-17 H vs SC Paderborn 07 2-2 |
| Serie A | AS Roma | 20 | 8 | 4.00 | 1.60 | 2.526 | 1.011 | 11-21 A vs Parma 5-1; 11-07 H vs Sassuolo 3-0; 10-31 A vs Udinese 5-2; 10-27 H vs Cagliari 4-2; 10-24 A vs Napoli 3-3 |
| Serie A | Bologna | 11 | 5 | 2.20 | 1.00 | 1.389 | 0.632 | 11-22 H vs Udinese 1-1; 11-07 A vs Parma 2-1; 10-31 H vs Monza 2-1; 10-28 A vs AC Milan 4-2; 10-24 A vs Cagliari 2-0 |
| Serie A | Como | 8 | 3 | 1.60 | 0.60 | 1.011 | 0.379 | 11-21 H vs Cagliari 2-0; 11-08 A vs Internazionale 0-2; 11-01 H vs Venezia 1-0; 10-27 A vs Torino 3-1; 10-24 H vs Sassuolo 2-0 |
| Serie A | Fiorentina | 9 | 11 | 1.80 | 2.20 | 1.137 | 1.389 | 11-23 A vs Monza 0-3; 11-08 H vs Juventus 2-2; 11-02 A vs Sassuolo 4-2; 10-29 H vs Atalanta 2-2; 10-25 A vs Internazionale 1-2 |
| Serie A | Frosinone | 12 | 11 | 2.40 | 2.20 | 1.516 | 1.389 | 11-22 A vs AC Milan 1-5; 11-07 A vs Cagliari 0-1; 11-01 H vs Torino 2-0; 10-29 H vs Lecce 5-1; 10-25 A vs Atalanta 4-4 |
| Serie A | Genoa | 8 | 3 | 1.60 | 0.60 | 1.011 | 0.379 | 11-22 A vs Sassuolo 2-0; 11-08 H vs AC Milan 1-2; 11-01 A vs Lecce 2-1; 10-28 H vs Juventus 2-0; 10-25 H vs Venezia 1-0 |
| Serie A | Internazionale | 11 | 8 | 2.20 | 1.60 | 1.389 | 1.011 | 11-22 A vs Atalanta 4-4; 11-08 H vs Como 2-0; 10-31 A vs AC Milan 1-3; 10-28 A vs Venezia 2-0; 10-25 H vs Fiorentina 2-1 |
| Serie A | Juventus | 10 | 4 | 2.00 | 0.80 | 1.263 | 0.505 | 11-22 H vs Venezia 4-0; 11-08 A vs Fiorentina 2-2; 11-01 H vs Napoli 2-0; 10-28 A vs Genoa 0-2; 10-25 A vs Lecce 2-0 |
| Serie A | Lazio | 14 | 5 | 2.80 | 1.00 | 1.768 | 0.632 | 11-21 H vs Lecce 3-0; 11-08 A vs Napoli 1-1; 11-01 H vs Cagliari 2-1; 10-27 A vs Sassuolo 6-2; 10-24 H vs Parma 2-1 |
| Serie A | Monza | 7 | 10 | 1.40 | 2.00 | 0.884 | 1.263 | 11-23 H vs Fiorentina 3-0; 11-08 H vs Atalanta 0-1; 10-31 A vs Bologna 1-2; 10-28 H vs Napoli 1-4; 10-23 A vs Torino 2-3 |
| Serie A | Napoli | 9 | 7 | 1.80 | 1.40 | 1.137 | 0.884 | 11-21 H vs Torino 1-0; 11-08 H vs Lazio 1-1; 11-01 A vs Juventus 0-2; 10-28 A vs Monza 4-1; 10-24 H vs AS Roma 3-3 |
| Serie A | Parma | 6 | 9 | 1.20 | 1.80 | 0.758 | 1.137 | 11-21 H vs AS Roma 1-5; 11-07 H vs Bologna 1-2; 11-02 A vs Atalanta 3-0; 10-28 H vs Udinese 0-0; 10-24 A vs Lazio 1-2 |
| Serie A | Sassuolo | 4 | 17 | 0.80 | 3.40 | 0.505 | 2.147 | 11-22 H vs Genoa 0-2; 11-07 A vs AS Roma 0-3; 11-02 H vs Fiorentina 2-4; 10-27 H vs Lazio 2-6; 10-24 A vs Como 0-2 |
| Serie A | Torino | 5 | 9 | 1.00 | 1.80 | 0.632 | 1.137 | 11-21 A vs Napoli 0-1; 11-07 H vs Lecce 1-1; 11-01 A vs Frosinone 0-2; 10-27 H vs Como 1-3; 10-23 H vs Monza 3-2 |
| Serie A | Udinese | 4 | 10 | 0.80 | 2.00 | 0.505 | 1.263 | 11-22 A vs Bologna 1-1; 11-06 A vs Venezia 1-2; 10-31 H vs AS Roma 2-5; 10-28 A vs Parma 0-0; 10-25 H vs AC Milan 0-2 |
| Serie A | Venezia | 2 | 9 | 0.40 | 1.80 | 0.253 | 1.137 | 11-22 A vs Juventus 0-4; 11-06 H vs Udinese 2-1; 11-01 A vs Como 0-1; 10-28 H vs Internazionale 0-2; 10-25 A vs Genoa 0-1 |
| Liga MX | América | 5 | 6 | 1.00 | 1.20 | 0.836 | 1.004 | 11-26 A vs Monterrey 0-0; 11-22 A vs Tigres UANL 0-1; 11-08 A vs Pumas UNAM 2-2; 11-01 H vs Toluca 2-2; 10-29 H vs Tijuana 1-1 |
| Liga MX | Atlas | 9 | 12 | 1.80 | 2.40 | 1.505 | 2.007 | 11-26 A vs Toluca 0-2; 11-21 A vs FC Juárez 3-3; 11-07 H vs Pachuca 1-4; 10-31 A vs Atlético de San Luis 1-0; 10-25 H vs Puebla 4-3 |
| Liga MX | Cruz Azul | 10 | 6 | 2.00 | 1.20 | 1.673 | 1.004 | 11-22 A vs Guadalajara 0-1; 11-08 A vs Tigres UANL 3-2; 11-02 H vs León 2-1; 10-26 A vs Querétaro 3-1; 10-22 A vs Pachuca 2-1 |
| Liga MX | Guadalajara | 8 | 3 | 1.60 | 0.60 | 1.338 | 0.502 | 11-22 H vs Cruz Azul 1-0; 11-09 A vs León 1-1; 11-01 H vs Atlante 4-2; 10-25 A vs Monterrey 1-0; 10-21 H vs Necaxa 1-0 |
| Liga MX | León | 7 | 5 | 1.40 | 1.00 | 1.171 | 0.836 | 11-21 A vs Santos 2-1; 11-09 H vs Guadalajara 1-1; 11-02 A vs Cruz Azul 1-2; 10-24 H vs Toluca 1-1; 10-21 A vs Tigres UANL 2-0 |
| Liga MX | Monterrey | 6 | 7 | 1.20 | 1.40 | 1.004 | 1.171 | 11-26 H vs América 0-0; 11-22 A vs Pumas UNAM 2-0; 11-14 A vs Querétaro 1-0; 11-08 A vs Toluca 0-4; 11-01 H vs Tijuana 3-3 |
| Liga MX | Pachuca | 12 | 4 | 2.40 | 0.80 | 2.007 | 0.669 | 11-21 H vs Toluca 2-0; 11-07 A vs Atlas 4-1; 10-31 H vs Tigres UANL 3-0; 10-26 A vs América 2-1; 10-22 H vs Cruz Azul 1-2 |
| Liga MX | Toluca | 9 | 5 | 1.80 | 1.00 | 1.505 | 0.836 | 11-26 H vs Atlas 2-0; 11-21 A vs Pachuca 0-2; 11-08 H vs Monterrey 4-0; 11-01 A vs América 2-2; 10-24 A vs León 1-1 |
| Eredivisie | ADO Den Haag | 7 | 9 | 1.40 | 1.80 | 0.700 | 0.900 | 11-22 A vs Ajax Amsterdam 0-3; 11-07 H vs Sparta Rotterdam 3-1; 11-01 A vs PEC Zwolle 0-1; 10-24 H vs Heerenveen 2-3; 10-17 H vs PSV Eindhoven 2-1 |
| Eredivisie | AZ Alkmaar | 11 | 9 | 2.20 | 1.80 | 1.100 | 0.900 | 11-22 A vs Sparta Rotterdam 5-1; 11-08 H vs FC Groningen 4-3; 10-31 A vs Ajax Amsterdam 0-1; 10-25 H vs FC Twente 0-2; 10-18 A vs SC Cambuur 2-2 |
| Eredivisie | Ajax Amsterdam | 13 | 5 | 2.60 | 1.00 | 1.300 | 0.500 | 11-22 H vs ADO Den Haag 3-0; 11-08 A vs FC Twente 2-2; 10-31 H vs AZ Alkmaar 1-0; 10-25 A vs Sparta Rotterdam 2-1; 10-18 A vs FC Groningen 5-2 |
| Eredivisie | FC Twente | 16 | 5 | 3.20 | 1.00 | 1.600 | 0.500 | 11-22 H vs Willem II 2-1; 11-08 H vs Ajax Amsterdam 2-2; 11-01 A vs Excelsior 9-0; 10-25 A vs AZ Alkmaar 2-0; 10-18 H vs FC Utrecht 1-2 |
| Eredivisie | FC Utrecht | 9 | 12 | 1.80 | 2.40 | 0.900 | 1.200 | 11-21 H vs SC Cambuur 2-3; 11-08 H vs NEC Nijmegen 2-3; 11-01 A vs Telstar 2-4; 10-24 H vs PEC Zwolle 1-1; 10-18 A vs FC Twente 2-1 |
| Eredivisie | Feyenoord Rotterdam | 11 | 13 | 2.20 | 2.60 | 1.100 | 1.300 | 11-21 H vs Excelsior 2-3; 11-08 A vs Heerenveen 3-5; 10-31 H vs Fortuna Sittard 1-1; 10-25 A vs PSV Eindhoven 1-1; 10-17 A vs Telstar 4-3 |
| Eredivisie | Fortuna Sittard | 7 | 5 | 1.40 | 1.00 | 0.700 | 0.500 | 11-22 A vs Go Ahead Eagles 1-0; 11-07 H vs Telstar 2-2; 10-31 A vs Feyenoord Rotterdam 1-1; 10-25 H vs Excelsior 1-0; 10-18 A vs NEC Nijmegen 2-2 |
| Eredivisie | Heerenveen | 16 | 6 | 3.20 | 1.20 | 1.600 | 0.600 | 11-21 A vs FC Groningen 3-1; 11-08 H vs Feyenoord Rotterdam 5-3; 10-31 H vs NEC Nijmegen 1-0; 10-24 A vs ADO Den Haag 3-2; 10-16 H vs Excelsior 4-0 |
| Eredivisie | NEC Nijmegen | 8 | 11 | 1.60 | 2.20 | 0.800 | 1.100 | 11-21 H vs PSV Eindhoven 1-4; 11-08 A vs FC Utrecht 3-2; 10-31 A vs Heerenveen 0-1; 10-25 H vs FC Groningen 2-2; 10-18 H vs Fortuna Sittard 2-2 |
| Eredivisie | PEC Zwolle | 10 | 4 | 2.00 | 0.80 | 1.000 | 0.400 | 11-21 A vs Telstar 3-1; 11-06 A vs Willem II 1-1; 11-01 H vs ADO Den Haag 1-0; 10-24 A vs FC Utrecht 1-1; 10-18 H vs Go Ahead Eagles 4-1 |
| Turkish Super Lig | Erzurum BB | 7 | 7 | 1.40 | 1.40 | 0.847 | 0.847 | 11-22 H vs Goztepe 0-1; 11-08 A vs Caykur Rizespor 1-2; 10-31 H vs Çorum FK 1-3; 10-24 A vs Gaziantep FK 3-1; 10-17 H vs Eyupspor 2-0 |
| Turkish Super Lig | Eyupspor | 1 | 11 | 0.20 | 2.20 | 0.121 | 1.330 | 11-22 A vs Trabzonspor 0-1; 11-07 H vs Kocaelispor 0-2; 11-01 A vs Amed SFK 1-5; 10-24 H vs Kasimpasa 0-1; 10-17 A vs Erzurum BB 0-2 |
| Turkish Super Lig | Fenerbahce | 12 | 6 | 2.40 | 1.20 | 1.451 | 0.726 | 11-21 A vs Kocaelispor 2-2; 11-08 A vs Çorum FK 5-0; 10-31 H vs Goztepe 1-2; 10-26 A vs Galatasaray 1-2; 10-17 H vs Alanyaspor 3-0 |
| Turkish Super Lig | Istanbul Basaksehir | 13 | 8 | 2.60 | 1.60 | 1.572 | 0.967 | 11-23 H vs Çorum FK 4-2; 11-07 A vs Goztepe 2-1; 11-01 H vs Samsunspor 5-2; 10-26 A vs Besiktas 0-2; 10-18 H vs Gaziantep FK 2-1 |
| Turkish Super Lig | Kocaelispor | 7 | 5 | 1.40 | 1.00 | 0.847 | 0.605 | 11-21 H vs Fenerbahce 2-2; 11-07 A vs Eyupspor 2-0; 10-31 H vs Caykur Rizespor 0-0; 10-23 A vs Alanyaspor 2-1; 10-18 H vs Goztepe 1-2 |
| Turkish Super Lig | Çorum FK | 7 | 13 | 1.40 | 2.60 | 0.847 | 1.572 | 11-23 A vs Istanbul Basaksehir 2-4; 11-08 H vs Fenerbahce 0-5; 10-31 A vs Erzurum BB 3-1; 10-25 A vs Goztepe 0-2; 10-16 H vs Caykur Rizespor 2-1 |
| MLS | FC Cincinnati | 7 | 5 | 1.40 | 1.00 | 0.868 | 0.620 | 11-22 A vs Nashville SC 1-0; 11-20 A vs Orlando City SC 3-1; 11-07 H vs Nashville SC 0-2; 10-31 H vs Philadelphia Union 1-0; 10-28 A vs Inter Miami CF 2-2 |
| MLS | FC Dallas | 10 | 4 | 2.00 | 0.80 | 1.240 | 0.496 | 11-21 H vs Portland Timbers 3-0; 11-08 H vs Colorado Rapids 3-1; 10-31 A vs Sporting Kansas City 1-1; 10-29 H vs Columbus Crew 0-2; 10-25 H vs San Jose Earthquakes 3-0 |
| MLS | LAFC | 7 | 11 | 1.40 | 2.20 | 0.868 | 1.364 | 11-24 A vs St. Louis CITY SC 2-3; 11-08 A vs Seattle Sounders FC 1-2; 11-02 H vs Minnesota United FC 1-3; 10-26 H vs LA Galaxy 2-2; 10-17 A vs New York City FC 1-1 |
| MLS | Nashville SC | 7 | 3 | 1.40 | 0.60 | 0.868 | 0.372 | 11-22 H vs FC Cincinnati 0-1; 11-07 A vs FC Cincinnati 2-0; 11-01 H vs Red Bull New York 3-2; 10-29 H vs Philadelphia Union 0-0; 10-24 A vs CF Montréal 2-0 |
| MLS | Portland Timbers | 11 | 8 | 2.20 | 1.60 | 1.364 | 0.992 | 11-21 A vs FC Dallas 0-3; 11-08 A vs Austin FC 2-0; 11-02 H vs Houston Dynamo FC 3-1; 10-29 A vs St. Louis CITY SC 3-2; 10-25 H vs Charlotte FC 3-2 |
| MLS | St. Louis CITY SC | 6 | 9 | 1.20 | 1.80 | 0.744 | 1.116 | 11-24 H vs LAFC 3-2; 11-08 A vs Houston Dynamo FC 1-0; 10-31 H vs San Diego FC 0-1; 10-29 H vs Portland Timbers 2-3; 10-25 A vs Real Salt Lake 0-3 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261105, 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261123, 20261125 | 21 | 30 | 21 | 2.429 | 1.429 | 1.000 | 1.214 |
| Brazilian Serie A | 20261106, 20261114, 20261118, 20261119, 20261121, 20261122, 20261123, 20261124, 20261125 | 23 | 29 | 26 | 2.391 | 1.261 | 1.130 | 1.196 |
| Colombian Primera A | 20261108, 20261109, 20261112, 20261113, 20261114, 20261120, 20261121, 20261124, 20261125 | 24 | 33 | 21 | 2.250 | 1.375 | 0.875 | 1.125 |
| Danish Superliga | 20261030, 20261101, 20261102, 20261106, 20261107, 20261108, 20261120, 20261122, 20261123 | 18 | 30 | 23 | 2.944 | 1.667 | 1.278 | 1.472 |
| Premier League | 20261031, 20261101, 20261102, 20261106, 20261107, 20261108, 20261121, 20261122, 20261123 | 30 | 53 | 28 | 2.700 | 1.767 | 0.933 | 1.350 |
| LaLiga | 20261101, 20261102, 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261123 | 25 | 27 | 30 | 2.280 | 1.080 | 1.200 | 1.140 |
| Ligue 1 | 20261031, 20261101, 20261102, 20261106, 20261107, 20261108, 20261120, 20261121, 20261122 | 24 | 37 | 27 | 2.667 | 1.542 | 1.125 | 1.333 |
| Bundesliga | 20261030, 20261031, 20261101, 20261106, 20261107, 20261108, 20261120, 20261121, 20261122 | 27 | 48 | 33 | 3.000 | 1.778 | 1.222 | 1.500 |
| Greek Super League | 20261025, 20261031, 20261101, 20261102, 20261107, 20261108, 20261121, 20261122, 20261123 | 25 | 46 | 22 | 2.720 | 1.840 | 0.880 | 1.360 |
| Serie A | 20261031, 20261101, 20261102, 20261106, 20261107, 20261108, 20261121, 20261122, 20261123 | 30 | 55 | 40 | 3.167 | 1.833 | 1.333 | 1.583 |
| Liga MX | 20261101, 20261106, 20261107, 20261108, 20261114, 20261120, 20261121, 20261122, 20261125 | 23 | 28 | 27 | 2.391 | 1.217 | 1.174 | 1.196 |
| Eredivisie | 20261024, 20261025, 20261031, 20261101, 20261106, 20261107, 20261108, 20261121, 20261122 | 35 | 64 | 76 | 4.000 | 1.829 | 2.171 | 2.000 |
| Portuguese Primeira Liga | 20261025, 20261026, 20261030, 20261031, 20261101, 20261102, 20261106, 20261107, 20261108 | 22 | 25 | 26 | 2.318 | 1.136 | 1.182 | 1.159 |
| Turkish Super Lig | 20261031, 20261101, 20261102, 20261106, 20261107, 20261108, 20261121, 20261122, 20261123 | 26 | 46 | 40 | 3.308 | 1.769 | 1.538 | 1.654 |
| MLS | 20261028, 20261031, 20261101, 20261107, 20261119, 20261121, 20261122, 20261123, 20261124 | 53 | 99 | 72 | 3.226 | 1.868 | 1.358 | 1.613 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-11-27 al 2026-11-29: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 120 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 60 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
