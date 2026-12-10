# Tabla de probabilidades Poisson — Semana 4 (Football AI Agenda)

**Partidos:** 2026-12-11 al 2026-12-13, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-10. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-10.

## (a) Tabla de los 79 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | 11:00 | Turkish Super Lig | Çorum FK | Amed SFK | 1.24 | 3.09 | 12.0% | 13.8% | 74.2% | 80.5% | 67.7% |
| 2026-12-11 | 13:30 | Bundesliga | Hamburg SV | Schalke 04 | 2.31 | 0.35 | 81.8% | 14.0% | 4.2% | 49.6% | 26.7% |
| 2026-12-11 | 13:45 | Serie A | Udinese | Frosinone | 2.12 | 1.99 | 42.4% | 20.4% | 37.3% | 77.7% | 75.9% |
| 2026-12-11 | 13:45 | Ligue 1 | AJ Auxerre | Toulouse | 0.63 | 1.94 | 11.2% | 20.3% | 68.4% | 47.4% | 40.1% |
| 2026-12-11 | 14:00 | LaLiga | Elche | Sevilla | 0.36 | 2.40 | 4.1% | 13.1% | 82.8% | 52.2% | 27.7% |
| 2026-12-11 | 14:15 | Portuguese Primeira Liga | Académico de Viseu | Arouca | 0.69 | 0.79 | 28.4% | 37.0% | 34.6% | 18.6% | 27.2% |
| 2026-12-12 | 04:30 | Turkish Super Lig | Erzurum BB | Kasimpasa | 0.77 | 1.98 | 13.6% | 20.5% | 65.9% | 51.9% | 46.3% |
| 2026-12-12 | 07:00 | LaLiga | Levante | Alavés | 0.52 | 1.42 | 13.5% | 27.1% | 59.4% | 30.8% | 30.8% |
| 2026-12-12 | 07:00 | Turkish Super Lig | Alanyaspor | Samsunspor | 1.15 | 2.16 | 19.5% | 20.2% | 60.4% | 64.4% | 60.6% |
| 2026-12-12 | 08:00 | Serie A | Cagliari | Venezia | 0.89 | 0.53 | 42.2% | 37.0% | 20.8% | 17.1% | 24.2% |
| 2026-12-12 | 08:30 | Bundesliga | Borussia Dortmund | FC Augsburg | 1.66 | 1.17 | 48.7% | 24.3% | 27.0% | 53.7% | 55.8% |
| 2026-12-12 | 08:30 | Bundesliga | FC Cologne | RB Leipzig | 1.89 | 1.76 | 41.9% | 21.7% | 36.4% | 70.6% | 70.3% |
| 2026-12-12 | 08:30 | Bundesliga | SC Paderborn 07 | SV Elversberg | 3.25 | 1.56 | 70.5% | 14.3% | 15.2% | 85.9% | 76.0% |
| 2026-12-12 | 08:30 | Bundesliga | VfB Stuttgart | 1. FC Union Berlin | 3.19 | 0.70 | 85.1% | 9.9% | 5.0% | 74.6% | 48.4% |
| 2026-12-12 | 09:00 | Premier League | Fulham | Brentford | 0.77 | 1.78 | 15.8% | 22.7% | 61.5% | 47.1% | 44.8% |
| 2026-12-12 | 09:00 | Premier League | Ipswich Town | Newcastle United | 0.64 | 1.53 | 15.6% | 25.7% | 58.8% | 37.0% | 37.2% |
| 2026-12-12 | 09:00 | Premier League | Liverpool | Leeds United | 1.29 | 1.53 | 32.1% | 25.0% | 43.0% | 53.5% | 56.7% |
| 2026-12-12 | 09:00 | Greek Super League | Kalamata | Panetolikos | 2.00 | 0.42 | 75.1% | 18.1% | 6.8% | 43.6% | 29.8% |
| 2026-12-12 | 09:15 | LaLiga | Villarreal | Rayo Vallecano | 1.25 | 0.40 | 58.0% | 30.1% | 11.9% | 22.9% | 23.5% |
| 2026-12-12 | 09:30 | Eredivisie | FC Utrecht | Fortuna Sittard | 1.03 | 1.95 | 19.6% | 21.7% | 58.7% | 57.2% | 55.1% |
| 2026-12-12 | 09:30 | Portuguese Primeira Liga | Estoril | Santa Clara | 0.51 | 2.57 | 5.4% | 12.9% | 81.7% | 59.6% | 37.2% |
| 2026-12-12 | 09:30 | Greek Super League | Iraklis | Aris | 1.75 | 1.03 | 54.1% | 23.6% | 22.3% | 52.6% | 53.2% |
| 2026-12-12 | 10:00 | Turkish Super Lig | Eyupspor | Galatasaray | 0.38 | 3.65 | 1.5% | 5.3% | 93.2% | 76.6% | 31.1% |
| 2026-12-12 | 10:15 | Ligue 1 | Paris Saint-Germain | Paris FC | 0.68 | 0.66 | 31.0% | 39.2% | 29.8% | 15.4% | 24.1% |
| 2026-12-12 | 10:30 | Greek Super League | Levadiakos | Asteras Tripoli | 1.71 | 0.49 | 67.4% | 22.5% | 10.2% | 37.9% | 31.9% |
| 2026-12-12 | 11:00 | Serie A | Lecce | Sassuolo | 1.87 | 0.40 | 73.3% | 19.7% | 7.1% | 39.4% | 27.7% |
| 2026-12-12 | 11:30 | Premier League | Manchester City | Chelsea | 2.03 | 1.43 | 51.5% | 21.5% | 27.0% | 67.1% | 66.0% |
| 2026-12-12 | 11:30 | LaLiga | Málaga | Barcelona | 0.62 | 5.33 | 0.8% | 2.2% | 97.0% | 93.6% | 46.2% |
| 2026-12-12 | 11:30 | Bundesliga | Borussia Mönchengladbach | Eintracht Frankfurt | 0.89 | 1.95 | 16.4% | 21.3% | 62.3% | 54.0% | 50.5% |
| 2026-12-12 | 11:45 | Eredivisie | Heerenveen | Go Ahead Eagles | 2.95 | 0.55 | 85.3% | 10.3% | 4.3% | 67.9% | 40.1% |
| 2026-12-12 | 12:00 | Portuguese Primeira Liga | Maritimo | Rio Ave | 1.03 | 1.04 | 34.6% | 30.2% | 35.1% | 34.2% | 41.5% |
| 2026-12-12 | 13:45 | Serie A | Como | Bologna | 0.76 | 0.40 | 40.9% | 41.6% | 17.5% | 11.2% | 17.5% |
| 2026-12-12 | 13:45 | Ligue 1 | Angers | Strasbourg | 0.63 | 3.74 | 2.8% | 6.6% | 90.6% | 81.1% | 45.7% |
| 2026-12-12 | 13:45 | Ligue 1 | Brest | Troyes | 1.90 | 0.77 | 63.9% | 21.5% | 14.6% | 49.9% | 45.8% |
| 2026-12-12 | 13:45 | Ligue 1 | Le Havre AC | Le Mans | 0.63 | 2.16 | 9.5% | 17.8% | 72.7% | 52.8% | 41.4% |
| 2026-12-12 | 13:45 | Ligue 1 | Nice | Lens | 2.40 | 1.36 | 60.5% | 18.9% | 20.6% | 72.3% | 67.5% |
| 2026-12-12 | 14:00 | LaLiga | Real Betis | Racing Santander | 1.72 | 1.60 | 41.0% | 22.9% | 36.1% | 64.4% | 65.5% |
| 2026-12-12 | 14:00 | Eredivisie | PEC Zwolle | Excelsior | 1.61 | 0.27 | 71.4% | 22.7% | 5.9% | 29.2% | 19.2% |
| 2026-12-12 | 14:30 | Portuguese Primeira Liga | Gil Vicente | Sporting CP | 1.03 | 0.69 | 42.8% | 33.1% | 24.1% | 24.9% | 32.1% |
| 2026-12-12 | 16:00 | Argentine Liga Profesional de Fútbol | Rosario Central | River Plate | 1.26 | 0.41 | 57.9% | 30.0% | 12.1% | 23.4% | 24.1% |
| 2026-12-12 | 17:30 | MLS | New England Revolution | Charlotte FC | 1.32 | 1.13 | 41.0% | 27.2% | 31.8% | 44.2% | 49.5% |
| 2026-12-12 | 20:00 | MLS | Vancouver Whitecaps | St. Louis CITY SC | 3.08 | 0.48 | 87.8% | 8.9% | 3.3% | 69.0% | 36.6% |
| 2026-12-13 | 04:30 | Turkish Super Lig | Kocaelispor | Genclerbirligi | 1.15 | 0.56 | 50.4% | 31.7% | 18.0% | 24.7% | 29.4% |
| 2026-12-13 | 05:15 | Eredivisie | PSV Eindhoven | Telstar | 4.08 | 0.73 | 91.5% | 5.8% | 2.7% | 85.9% | 51.1% |
| 2026-12-13 | 05:30 | Serie A | Lazio | AS Roma | 1.70 | 1.41 | 44.5% | 23.6% | 32.0% | 59.9% | 61.7% |
| 2026-12-13 | 07:00 | LaLiga | Atlético Madrid | Valencia | 0.90 | 1.60 | 21.2% | 25.0% | 53.8% | 45.6% | 47.4% |
| 2026-12-13 | 07:00 | Turkish Super Lig | Caykur Rizespor | Istanbul Basaksehir | 1.98 | 2.16 | 36.3% | 20.2% | 43.4% | 78.2% | 76.3% |
| 2026-12-13 | 07:00 | Turkish Super Lig | Goztepe | Konyaspor | 1.37 | 0.60 | 55.8% | 27.9% | 16.3% | 31.6% | 33.7% |
| 2026-12-13 | 07:30 | Eredivisie | FC Groningen | Feyenoord Rotterdam | 1.81 | 1.92 | 37.1% | 21.5% | 41.5% | 72.1% | 71.5% |
| 2026-12-13 | 07:30 | Eredivisie | Willem II | ADO Den Haag | 0.99 | 2.02 | 17.9% | 21.0% | 61.1% | 57.8% | 54.4% |
| 2026-12-13 | 08:00 | Premier League | Arsenal | AFC Bournemouth | 0.90 | 0.92 | 33.2% | 32.7% | 34.1% | 27.4% | 35.7% |
| 2026-12-13 | 08:00 | Premier League | Brighton & Hove Albion | Everton | 0.64 | 0.54 | 32.3% | 42.3% | 25.4% | 11.6% | 19.7% |
| 2026-12-13 | 08:00 | Premier League | Sunderland | Nottingham Forest | 0.58 | 0.71 | 25.8% | 40.0% | 34.1% | 14.1% | 22.4% |
| 2026-12-13 | 08:00 | Serie A | Internazionale | Torino | 5.09 | 0.73 | 95.8% | 3.0% | 1.2% | 92.9% | 51.4% |
| 2026-12-13 | 08:00 | Ligue 1 | Lorient | Lille | 0.66 | 0.69 | 29.4% | 39.1% | 31.5% | 15.5% | 24.1% |
| 2026-12-13 | 08:30 | Bundesliga | Mainz | SC Freiburg | 0.95 | 1.72 | 20.6% | 23.8% | 55.6% | 49.8% | 50.2% |
| 2026-12-13 | 09:00 | Greek Super League | Atromitos | Olympiacos | 0.89 | 2.80 | 9.2% | 13.9% | 76.9% | 71.3% | 55.4% |
| 2026-12-13 | 09:15 | LaLiga | Deportivo | Athletic Club | 0.62 | 2.44 | 7.5% | 15.0% | 77.5% | 59.2% | 42.4% |
| 2026-12-13 | 09:30 | Portuguese Primeira Liga | Casa Pia | C.D. Nacional | 1.03 | 0.59 | 45.4% | 33.8% | 20.8% | 22.3% | 28.8% |
| 2026-12-13 | 09:30 | Portuguese Primeira Liga | Moreirense | FC Famalicao | 1.60 | 1.78 | 35.0% | 22.6% | 42.4% | 65.7% | 66.4% |
| 2026-12-13 | 09:45 | Eredivisie | AZ Alkmaar | NEC Nijmegen | 1.81 | 1.28 | 49.9% | 23.0% | 27.1% | 59.8% | 60.5% |
| 2026-12-13 | 10:00 | Turkish Super Lig | Fenerbahce | Trabzonspor | 0.00 | 1.08 | 0.0% | 33.9% | 66.1% | 9.6% | 0.0% |
| 2026-12-13 | 10:15 | Ligue 1 | Stade Rennais | AS Monaco | 1.84 | 3.10 | 21.0% | 16.0% | 63.1% | 87.0% | 80.4% |
| 2026-12-13 | 10:30 | Premier League | Coventry City | Aston Villa | 2.25 | 3.08 | 27.9% | 16.7% | 55.4% | 90.1% | 85.4% |
| 2026-12-13 | 10:30 | Bundesliga | TSG Hoffenheim | Bayern Munich | 0.35 | 1.05 | 12.4% | 34.5% | 53.2% | 16.9% | 19.5% |
| 2026-12-13 | 11:00 | Serie A | Parma | Fiorentina | 1.91 | 1.64 | 44.5% | 21.9% | 33.5% | 68.8% | 68.6% |
| 2026-12-13 | 11:00 | Greek Super League | AEK Athens | Volos NFC | 3.53 | 0.12 | 95.8% | 3.8% | 0.4% | 70.6% | 10.8% |
| 2026-12-13 | 11:30 | LaLiga | Real Sociedad | Getafe | 0.94 | 0.93 | 34.0% | 32.1% | 33.9% | 28.8% | 36.9% |
| 2026-12-13 | 11:30 | Greek Super League | PAOK | Panathinaikos | 0.39 | 1.41 | 10.2% | 26.9% | 62.9% | 27.0% | 24.5% |
| 2026-12-13 | 12:00 | Portuguese Primeira Liga | Vitória de Guimaraes | Alverca | 1.20 | 0.52 | 53.0% | 30.9% | 16.0% | 24.8% | 28.3% |
| 2026-12-13 | 12:30 | Bundesliga | Werder Bremen | Bayer Leverkusen | 2.07 | 1.52 | 50.4% | 21.2% | 28.4% | 69.6% | 68.3% |
| 2026-12-13 | 13:00 | Premier League | Crystal Palace | Manchester United | 4.35 | 2.85 | 64.3% | 13.1% | 22.6% | 97.5% | 93.0% |
| 2026-12-13 | 13:00 | Eredivisie | Ajax Amsterdam | SC Cambuur | 2.49 | 0.82 | 73.8% | 15.9% | 10.3% | 64.4% | 51.5% |
| 2026-12-13 | 13:45 | Serie A | Napoli | AC Milan | 0.25 | 0.79 | 11.2% | 42.5% | 46.3% | 8.9% | 12.3% |
| 2026-12-13 | 13:45 | Ligue 1 | Lyon | Marseille | 0.63 | 1.49 | 15.7% | 26.1% | 58.2% | 35.7% | 36.3% |
| 2026-12-13 | 14:00 | LaLiga | Real Madrid | Osasuna | 0.76 | 0.53 | 37.2% | 39.7% | 23.1% | 14.2% | 22.1% |
| 2026-12-13 | 14:30 | Portuguese Primeira Liga | FC Porto | Estrela | 2.52 | 0.37 | 84.1% | 12.1% | 3.8% | 55.1% | 28.5% |
| 2026-12-13 | 17:30 | Colombian Primera A | Independiente Santa Fe | Atlético Bucaramanga | 2.30 | 0.50 | 78.1% | 15.4% | 6.5% | 53.3% | 35.7% |
| 2026-12-13 | 20:07 | Liga MX | Guadalajara | Cruz Azul | 1.21 | 1.00 | 40.9% | 28.9% | 30.2% | 37.9% | 44.2% |

Promedios de la tabla: xG local 1.47, xG visitante 1.39; P(1) media 40.1%, P(X) media 22.7%, P(2) media 37.2%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | River Plate | 12 | 3 | 2.40 | 0.60 | 1.655 | 0.414 | 12-06 H vs Independiente 6-1; 11-29 A vs Instituto (Córdoba) 1-0; 11-22 H vs Lanús 3-1; 11-05 A vs Aldosivi 2-0; 11-01 A vs Boca Juniors 0-1 |
| Argentine Liga Profesional de Fútbol | Rosario Central | 11 | 2 | 2.20 | 0.40 | 1.517 | 0.276 | 12-07 H vs Boca Juniors 2-0; 11-22 H vs Gimnasia (Mendoza) 3-1; 11-07 H vs Estudiantes de Río Cuarto 2-0; 10-31 A vs Sarmiento (Junín) 2-1; 10-25 H vs Huracán 2-0 |
| Colombian Primera A | Atlético Bucaramanga | 9 | 7 | 1.80 | 1.40 | 1.557 | 1.211 | 12-09 A vs América de Cali 2-1; 12-06 H vs Millonarios 1-0; 12-01 H vs Deportivo Cali 4-1; 11-27 A vs Deportivo Cali 1-1; 11-24 A vs Millonarios 1-4 |
| Colombian Primera A | Independiente Santa Fe | 8 | 2 | 1.60 | 0.40 | 1.384 | 0.346 | 12-10 H vs Independiente Medellín 2-0; 12-07 A vs Once Caldas 1-0; 12-03 A vs Atlético Nacional 1-1; 11-29 H vs Atlético Nacional 1-1; 11-25 H vs Once Caldas 3-0 |
| Premier League | AFC Bournemouth | 6 | 4 | 1.20 | 0.80 | 0.865 | 0.577 | 12-05 H vs Hull City 0-2; 12-02 H vs Brighton & Hove Albion 0-0; 11-29 A vs Fulham 2-1; 11-21 H vs Nottingham Forest 2-0; 11-08 A vs Ipswich Town 2-1 |
| Premier League | Arsenal | 7 | 6 | 1.40 | 1.20 | 1.009 | 0.865 | 12-06 A vs Tottenham Hotspur 1-1; 12-02 A vs Brentford 1-1; 11-29 H vs Manchester City 2-2; 11-21 A vs Newcastle United 2-2; 11-07 H vs Hull City 1-0 |
| Premier League | Aston Villa | 11 | 10 | 2.20 | 2.00 | 1.586 | 1.442 | 12-05 H vs Crystal Palace 3-3; 12-02 H vs Everton 2-1; 11-28 A vs Ipswich Town 2-2; 11-21 H vs Sunderland 0-0; 11-08 A vs Manchester United 4-4 |
| Premier League | Brentford | 10 | 4 | 2.00 | 0.80 | 1.442 | 0.577 | 12-05 H vs Manchester City 1-1; 12-02 H vs Arsenal 1-1; 11-28 A vs Manchester United 4-0; 11-23 H vs Everton 4-0; 11-08 A vs Brighton & Hove Albion 0-2 |
| Premier League | Brighton & Hove Albion | 2 | 3 | 0.40 | 0.60 | 0.288 | 0.433 | 12-05 A vs Nottingham Forest 0-0; 12-02 A vs AFC Bournemouth 0-0; 11-29 H vs Newcastle United 0-1; 11-22 A vs Hull City 0-2; 11-08 H vs Brentford 2-0 |
| Premier League | Chelsea | 8 | 9 | 1.60 | 1.80 | 1.153 | 1.298 | 12-05 H vs Liverpool 3-0; 12-02 H vs Crystal Palace 2-1; 11-27 A vs Nottingham Forest 2-3; 11-21 H vs Leeds United 1-4; 11-08 A vs Sunderland 0-1 |
| Premier League | Coventry City | 7 | 11 | 1.40 | 2.20 | 1.009 | 1.586 | 12-05 A vs Manchester United 1-3; 12-01 H vs Ipswich Town 2-0; 11-28 A vs Leeds United 0-3; 11-21 H vs Crystal Palace 3-2; 11-06 A vs Everton 1-3 |
| Premier League | Crystal Palace | 9 | 14 | 1.80 | 2.80 | 1.298 | 2.019 | 12-05 A vs Aston Villa 3-3; 12-02 A vs Chelsea 1-2; 11-29 H vs Hull City 2-3; 11-21 A vs Coventry City 2-3; 11-08 H vs Liverpool 1-3 |
| Premier League | Everton | 7 | 10 | 1.40 | 2.00 | 1.009 | 1.442 | 12-06 H vs Fulham 2-2; 12-02 A vs Aston Villa 1-2; 11-29 H vs Liverpool 1-1; 11-23 A vs Brentford 0-4; 11-06 H vs Coventry City 3-1 |
| Premier League | Fulham | 6 | 7 | 1.20 | 1.40 | 0.865 | 1.009 | 12-06 A vs Everton 2-2; 12-03 A vs Tottenham Hotspur 1-1; 11-29 H vs AFC Bournemouth 1-2; 11-21 A vs Manchester City 1-1; 11-07 H vs Newcastle United 1-1 |
| Premier League | Ipswich Town | 4 | 10 | 0.80 | 2.00 | 0.577 | 1.442 | 12-05 A vs Leeds United 1-2; 12-01 A vs Coventry City 0-2; 11-28 H vs Aston Villa 2-2; 11-21 A vs Tottenham Hotspur 0-2; 11-08 H vs AFC Bournemouth 1-2 |
| Premier League | Leeds United | 10 | 4 | 2.00 | 0.80 | 1.442 | 0.577 | 12-05 H vs Ipswich Town 2-1; 12-02 A vs Manchester City 0-2; 11-28 H vs Coventry City 3-0; 11-21 A vs Chelsea 4-1; 11-07 H vs Tottenham Hotspur 1-0 |
| Premier League | Liverpool | 10 | 6 | 2.00 | 1.20 | 1.442 | 0.865 | 12-05 A vs Chelsea 0-3; 12-02 H vs Sunderland 2-1; 11-29 A vs Everton 1-1; 11-22 H vs Manchester United 4-0; 11-08 A vs Crystal Palace 3-1 |
| Premier League | Manchester City | 7 | 7 | 1.40 | 1.40 | 1.009 | 1.009 | 12-05 A vs Brentford 1-1; 12-02 H vs Leeds United 2-0; 11-29 A vs Arsenal 2-2; 11-21 H vs Fulham 1-1; 11-07 A vs Nottingham Forest 1-3 |
| Premier League | Manchester United | 8 | 15 | 1.60 | 3.00 | 1.153 | 2.163 | 12-05 H vs Coventry City 3-1; 12-02 A vs Newcastle United 1-2; 11-28 H vs Brentford 0-4; 11-22 A vs Liverpool 0-4; 11-08 H vs Aston Villa 4-4 |
| Premier League | Newcastle United | 6 | 5 | 1.20 | 1.00 | 0.865 | 0.721 | 12-06 H vs Sunderland 0-1; 12-02 H vs Manchester United 2-1; 11-29 A vs Brighton & Hove Albion 1-0; 11-21 H vs Arsenal 2-2; 11-07 A vs Fulham 1-1 |
| Premier League | Nottingham Forest | 7 | 6 | 1.40 | 1.20 | 1.009 | 0.865 | 12-05 H vs Brighton & Hove Albion 0-0; 12-02 A vs Hull City 1-1; 11-27 H vs Chelsea 3-2; 11-21 A vs AFC Bournemouth 0-2; 11-07 H vs Manchester City 3-1 |
| Premier League | Sunderland | 3 | 4 | 0.60 | 0.80 | 0.433 | 0.577 | 12-06 A vs Newcastle United 1-0; 12-02 A vs Liverpool 1-2; 11-29 H vs Tottenham Hotspur 0-2; 11-21 A vs Aston Villa 0-0; 11-08 H vs Chelsea 1-0 |
| LaLiga | Alavés | 8 | 10 | 1.60 | 2.00 | 0.791 | 0.989 | 12-04 H vs Espanyol 2-2; 11-28 A vs Real Madrid 2-1; 11-21 H vs Deportivo 3-1; 11-06 A vs Sevilla 0-0; 10-31 A vs Barcelona 1-6 |
| LaLiga | Athletic Club | 11 | 6 | 2.20 | 1.20 | 1.088 | 0.593 | 12-09 A vs Rayo Vallecano 5-0; 12-06 H vs Real Madrid 1-1; 11-28 A vs Málaga 4-3; 11-20 H vs Espanyol 0-1; 11-07 A vs Osasuna 1-1 |
| LaLiga | Atlético Madrid | 13 | 12 | 2.60 | 2.40 | 1.285 | 1.187 | 12-06 H vs Real Betis 5-6; 12-02 A vs Barcelona 1-2; 11-28 A vs Elche 3-2; 11-22 A vs Getafe 3-0; 11-08 H vs Barcelona 1-2 |
| LaLiga | Barcelona | 16 | 6 | 3.20 | 1.20 | 1.582 | 0.593 | 12-05 H vs Celta Vigo 4-1; 12-02 H vs Atlético Madrid 2-1; 11-29 A vs Deportivo 5-1; 11-22 H vs Villarreal 3-2; 11-08 A vs Atlético Madrid 2-1 |
| LaLiga | Deportivo | 6 | 10 | 1.20 | 2.00 | 0.593 | 0.989 | 12-05 A vs Racing Santander 2-1; 11-29 H vs Barcelona 1-5; 11-21 A vs Alavés 1-3; 11-07 A vs Espanyol 0-0; 11-02 H vs Osasuna 2-1 |
| LaLiga | Elche | 3 | 9 | 0.60 | 1.80 | 0.297 | 0.890 | 12-06 A vs Osasuna 0-2; 11-28 H vs Atlético Madrid 2-3; 11-23 A vs Levante 1-1; 11-08 H vs Real Betis 0-2; 11-01 H vs Valencia 0-1 |
| LaLiga | Getafe | 3 | 9 | 0.60 | 1.80 | 0.297 | 0.890 | 12-06 H vs Valencia 0-3; 11-30 A vs Espanyol 0-0; 11-22 H vs Atlético Madrid 0-3; 11-08 A vs Villarreal 0-2; 11-01 H vs Sevilla 3-1 |
| LaLiga | Levante | 3 | 8 | 0.60 | 1.60 | 0.297 | 0.791 | 12-05 A vs Rayo Vallecano 1-2; 11-27 H vs Racing Santander 1-3; 11-23 H vs Elche 1-1; 11-08 A vs Celta Vigo 0-0; 10-31 H vs Atlético Madrid 0-2 |
| LaLiga | Málaga | 6 | 15 | 1.20 | 3.00 | 0.593 | 1.483 | 12-07 A vs Sevilla 1-6; 11-28 H vs Athletic Club 3-4; 11-22 A vs Osasuna 0-1; 11-07 H vs Racing Santander 1-2; 10-31 A vs Real Betis 1-2 |
| LaLiga | Osasuna | 6 | 4 | 1.20 | 0.80 | 0.593 | 0.396 | 12-06 H vs Elche 2-0; 11-29 A vs Valencia 1-1; 11-22 H vs Málaga 1-0; 11-07 H vs Athletic Club 1-1; 11-02 A vs Deportivo 1-2 |
| LaLiga | Racing Santander | 9 | 9 | 1.80 | 1.80 | 0.890 | 0.890 | 12-05 H vs Deportivo 1-2; 11-27 A vs Levante 3-1; 11-22 H vs Real Sociedad 3-2; 11-07 A vs Málaga 2-1; 11-01 H vs Real Madrid 0-3 |
| LaLiga | Rayo Vallecano | 3 | 8 | 0.60 | 1.60 | 0.297 | 0.791 | 12-09 H vs Athletic Club 0-5; 12-05 H vs Levante 2-1; 11-28 A vs Real Betis 1-0; 11-21 H vs Valencia 0-1; 11-08 A vs Real Sociedad 0-1 |
| LaLiga | Real Betis | 11 | 8 | 2.20 | 1.60 | 1.088 | 0.791 | 12-06 A vs Atlético Madrid 6-5; 11-28 H vs Rayo Vallecano 0-1; 11-21 A vs Sevilla 1-1; 11-08 A vs Elche 2-0; 10-31 H vs Málaga 2-1 |
| LaLiga | Real Madrid | 11 | 4 | 2.20 | 0.80 | 1.088 | 0.396 | 12-06 A vs Athletic Club 1-1; 12-02 A vs Real Sociedad 4-0; 11-28 H vs Alavés 1-2; 11-21 H vs Celta Vigo 2-1; 11-07 A vs Valencia 3-0 |
| LaLiga | Real Sociedad | 6 | 14 | 1.20 | 2.80 | 0.593 | 1.384 | 12-05 A vs Villarreal 1-3; 12-02 H vs Real Madrid 0-4; 11-29 H vs Sevilla 2-4; 11-22 A vs Racing Santander 2-3; 11-08 H vs Rayo Vallecano 1-0 |
| LaLiga | Sevilla | 12 | 7 | 2.40 | 1.40 | 1.187 | 0.692 | 12-07 H vs Málaga 6-1; 11-29 A vs Real Sociedad 4-2; 11-21 H vs Real Betis 1-1; 11-06 H vs Alavés 0-0; 11-01 A vs Getafe 1-3 |
| LaLiga | Valencia | 6 | 4 | 1.20 | 0.80 | 0.593 | 0.396 | 12-06 A vs Getafe 3-0; 11-29 H vs Osasuna 1-1; 11-21 A vs Rayo Vallecano 1-0; 11-07 H vs Real Madrid 0-3; 11-01 A vs Elche 1-0 |
| LaLiga | Villarreal | 9 | 6 | 1.80 | 1.20 | 0.890 | 0.593 | 12-05 H vs Real Sociedad 3-1; 11-29 A vs Celta Vigo 2-1; 11-22 A vs Barcelona 2-3; 11-08 H vs Getafe 2-0; 10-30 H vs Espanyol 0-1 |
| Ligue 1 | AJ Auxerre | 3 | 10 | 0.60 | 2.00 | 0.405 | 1.350 | 12-05 A vs Lille 1-1; 11-29 H vs Marseille 0-2; 11-21 A vs AS Monaco 1-1; 11-07 H vs Paris FC 0-1; 11-01 A vs Strasbourg 1-5 |
| Ligue 1 | AS Monaco | 8 | 7 | 1.60 | 1.40 | 1.080 | 0.945 | 12-05 H vs Angers 2-1; 11-29 A vs Lyon 3-1; 11-21 H vs AJ Auxerre 1-1; 11-08 A vs Le Mans 1-1; 11-01 A vs Paris FC 1-3 |
| Ligue 1 | Angers | 3 | 15 | 0.60 | 3.00 | 0.405 | 2.025 | 12-05 A vs AS Monaco 1-2; 11-28 H vs Lens 2-5; 11-22 A vs Paris FC 0-4; 11-08 H vs Nice 0-2; 11-01 A vs Lyon 0-2 |
| Ligue 1 | Brest | 9 | 4 | 1.80 | 0.80 | 1.215 | 0.540 | 12-06 A vs Stade Rennais 3-4; 11-27 H vs Paris FC 1-0; 11-21 A vs Strasbourg 1-0; 11-08 H vs Lyon 2-0; 11-02 A vs Lorient 2-0 |
| Ligue 1 | Le Havre AC | 4 | 13 | 0.80 | 2.60 | 0.540 | 1.755 | 12-05 A vs Lens 1-0; 11-28 H vs Strasbourg 1-3; 11-20 A vs Troyes 1-3; 11-08 H vs Lorient 0-2; 10-30 H vs Paris Saint-Germain 1-5 |
| Ligue 1 | Le Mans | 6 | 6 | 1.20 | 1.20 | 0.810 | 0.810 | 12-05 A vs Paris FC 0-0; 11-28 H vs Lille 2-1; 11-22 A vs Marseille 3-2; 11-08 H vs AS Monaco 1-1; 10-31 A vs Troyes 0-2 |
| Ligue 1 | Lens | 7 | 7 | 1.40 | 1.40 | 0.945 | 0.945 | 12-05 H vs Le Havre AC 0-1; 11-28 A vs Angers 5-2; 11-21 H vs Toulouse 1-1; 11-08 H vs Marseille 1-2; 10-30 A vs Lille 0-1 |
| Ligue 1 | Lille | 5 | 5 | 1.00 | 1.00 | 0.675 | 0.675 | 12-05 H vs AJ Auxerre 1-1; 11-28 A vs Le Mans 1-2; 11-21 H vs Lyon 0-1; 11-08 A vs Stade Rennais 2-1; 10-30 H vs Lens 1-0 |
| Ligue 1 | Lorient | 5 | 5 | 1.00 | 1.00 | 0.675 | 0.675 | 12-05 A vs Strasbourg 2-0; 11-28 A vs Paris Saint-Germain 0-2; 11-22 H vs Stade Rennais 1-1; 11-08 A vs Le Havre AC 2-0; 11-02 H vs Brest 0-2 |
| Ligue 1 | Lyon | 6 | 6 | 1.20 | 1.20 | 0.810 | 0.810 | 12-06 A vs Troyes 2-1; 11-29 H vs AS Monaco 1-3; 11-21 A vs Lille 1-0; 11-08 A vs Brest 0-2; 11-01 H vs Angers 2-0 |
| Ligue 1 | Marseille | 9 | 4 | 1.80 | 0.80 | 1.215 | 0.540 | 12-06 H vs Nice 1-0; 11-29 A vs AJ Auxerre 2-0; 11-22 H vs Le Mans 2-3; 11-08 A vs Lens 2-1; 11-01 H vs Toulouse 2-0 |
| Ligue 1 | Nice | 13 | 7 | 2.60 | 1.40 | 1.755 | 0.945 | 12-06 A vs Marseille 0-1; 11-28 H vs Troyes 4-1; 11-21 H vs Paris Saint-Germain 2-3; 11-08 A vs Angers 2-0; 10-30 H vs Stade Rennais 5-2 |
| Ligue 1 | Paris FC | 8 | 2 | 1.60 | 0.40 | 1.080 | 0.270 | 12-05 H vs Le Mans 0-0; 11-27 A vs Brest 0-1; 11-22 H vs Angers 4-0; 11-07 A vs AJ Auxerre 1-0; 11-01 H vs AS Monaco 3-1 |
| Ligue 1 | Paris Saint-Germain | 13 | 3 | 2.60 | 0.60 | 1.755 | 0.405 | 12-04 A vs Toulouse 2-0; 11-28 H vs Lorient 2-0; 11-21 A vs Nice 3-2; 11-07 H vs Troyes 1-0; 10-30 A vs Le Havre AC 5-1 |
| Ligue 1 | Stade Rennais | 10 | 14 | 2.00 | 2.80 | 1.350 | 1.890 | 12-06 H vs Brest 4-3; 11-29 A vs Toulouse 2-3; 11-22 A vs Lorient 1-1; 11-08 H vs Lille 1-2; 10-30 A vs Nice 2-5 |
| Ligue 1 | Strasbourg | 9 | 8 | 1.80 | 1.60 | 1.215 | 1.080 | 12-05 H vs Lorient 0-2; 11-28 A vs Le Havre AC 3-1; 11-21 H vs Brest 0-1; 11-06 A vs Toulouse 1-3; 11-01 H vs AJ Auxerre 5-1 |
| Ligue 1 | Toulouse | 7 | 8 | 1.40 | 1.60 | 0.945 | 1.080 | 12-04 H vs Paris Saint-Germain 0-2; 11-29 H vs Stade Rennais 3-2; 11-21 A vs Lens 1-1; 11-06 H vs Strasbourg 3-1; 11-01 A vs Marseille 0-2 |
| Ligue 1 | Troyes | 7 | 8 | 1.40 | 1.60 | 0.945 | 1.080 | 12-06 H vs Lyon 1-2; 11-28 A vs Nice 1-4; 11-20 H vs Le Havre AC 3-1; 11-07 A vs Paris Saint-Germain 0-1; 10-31 H vs Le Mans 2-0 |
| Bundesliga | 1. FC Union Berlin | 4 | 12 | 0.80 | 2.40 | 0.491 | 1.473 | 12-05 H vs Hamburg SV 1-2; 11-28 A vs Mainz 1-2; 11-21 H vs RB Leipzig 1-5; 11-08 A vs SC Freiburg 0-2; 11-01 H vs FC Cologne 1-1 |
| Bundesliga | Bayer Leverkusen | 13 | 7 | 2.60 | 1.40 | 1.595 | 0.859 | 12-05 H vs Borussia Mönchengladbach 3-1; 11-29 A vs Borussia Dortmund 2-1; 11-21 H vs SC Paderborn 07 4-0; 11-08 A vs FC Cologne 2-1; 10-31 H vs VfB Stuttgart 2-4 |
| Bundesliga | Bayern Munich | 6 | 4 | 1.20 | 0.80 | 0.736 | 0.491 | 12-04 H vs SC Paderborn 07 1-0; 11-28 A vs Hamburg SV 0-0; 11-20 H vs FC Cologne 1-1; 11-07 A vs Mainz 2-1; 10-31 H vs Borussia Dortmund 2-2 |
| Bundesliga | Borussia Dortmund | 7 | 5 | 1.40 | 1.00 | 0.859 | 0.614 | 12-06 A vs Schalke 04 1-0; 11-29 H vs Bayer Leverkusen 1-2; 11-21 A vs Borussia Mönchengladbach 1-0; 11-07 H vs SV Elversberg 2-1; 10-31 A vs Bayern Munich 2-2 |
| Bundesliga | Borussia Mönchengladbach | 5 | 10 | 1.00 | 2.00 | 0.614 | 1.227 | 12-05 A vs Bayer Leverkusen 1-3; 11-27 A vs Werder Bremen 3-3; 11-21 H vs Borussia Dortmund 0-1; 11-06 A vs Hamburg SV 1-3; 10-31 H vs SC Paderborn 07 0-0 |
| Bundesliga | Eintracht Frankfurt | 10 | 6 | 2.00 | 1.20 | 1.227 | 0.736 | 12-05 H vs Werder Bremen 2-1; 11-28 A vs VfB Stuttgart 2-2; 11-21 H vs TSG Hoffenheim 1-0; 11-07 A vs SC Paderborn 07 2-2; 11-01 H vs Hamburg SV 3-1 |
| Bundesliga | FC Augsburg | 12 | 8 | 2.40 | 1.60 | 1.473 | 0.982 | 12-05 H vs FC Cologne 2-0; 11-29 A vs TSG Hoffenheim 4-0; 11-22 H vs Mainz 3-1; 11-07 A vs RB Leipzig 2-5; 10-31 H vs SC Freiburg 1-2 |
| Bundesliga | FC Cologne | 8 | 6 | 1.60 | 1.20 | 0.982 | 0.736 | 12-05 A vs FC Augsburg 0-2; 11-28 H vs SV Elversberg 5-0; 11-20 A vs Bayern Munich 1-1; 11-08 H vs Bayer Leverkusen 1-2; 11-01 A vs 1. FC Union Berlin 1-1 |
| Bundesliga | Hamburg SV | 6 | 9 | 1.20 | 1.80 | 0.736 | 1.105 | 12-05 A vs 1. FC Union Berlin 2-1; 11-28 H vs Bayern Munich 0-0; 11-22 A vs Werder Bremen 0-4; 11-06 H vs Borussia Mönchengladbach 3-1; 11-01 A vs Eintracht Frankfurt 1-3 |
| Bundesliga | Mainz | 8 | 11 | 1.60 | 2.20 | 0.982 | 1.350 | 12-05 A vs RB Leipzig 3-1; 11-28 H vs 1. FC Union Berlin 2-1; 11-22 A vs FC Augsburg 1-3; 11-07 H vs Bayern Munich 1-2; 10-30 A vs SV Elversberg 1-4 |
| Bundesliga | RB Leipzig | 15 | 8 | 3.00 | 1.60 | 1.841 | 0.982 | 12-05 H vs Mainz 1-3; 11-29 A vs SC Freiburg 2-2; 11-21 A vs 1. FC Union Berlin 5-1; 11-07 H vs FC Augsburg 5-2; 10-31 A vs Schalke 04 2-0 |
| Bundesliga | SC Freiburg | 8 | 4 | 1.60 | 0.80 | 0.982 | 0.491 | 12-05 H vs TSG Hoffenheim 1-1; 11-29 H vs RB Leipzig 2-2; 11-21 A vs SV Elversberg 1-0; 11-08 H vs 1. FC Union Berlin 2-0; 10-31 A vs FC Augsburg 2-1 |
| Bundesliga | SC Paderborn 07 | 10 | 8 | 2.00 | 1.60 | 1.227 | 0.982 | 12-04 A vs Bayern Munich 0-1; 11-28 H vs Schalke 04 8-1; 11-21 A vs Bayer Leverkusen 0-4; 11-07 H vs Eintracht Frankfurt 2-2; 10-31 A vs Borussia Mönchengladbach 0-0 |
| Bundesliga | SV Elversberg | 10 | 11 | 2.00 | 2.20 | 1.227 | 1.350 | 12-06 H vs VfB Stuttgart 5-2; 11-28 A vs FC Cologne 0-5; 11-21 H vs SC Freiburg 0-1; 11-07 A vs Borussia Dortmund 1-2; 10-30 H vs Mainz 4-1 |
| Bundesliga | Schalke 04 | 2 | 13 | 0.40 | 2.60 | 0.245 | 1.595 | 12-06 H vs Borussia Dortmund 0-1; 11-28 A vs SC Paderborn 07 1-8; 11-21 H vs VfB Stuttgart 0-0; 11-08 A vs TSG Hoffenheim 1-2; 10-31 H vs RB Leipzig 0-2 |
| Bundesliga | TSG Hoffenheim | 3 | 9 | 0.60 | 1.80 | 0.368 | 1.105 | 12-05 A vs SC Freiburg 1-1; 11-29 H vs FC Augsburg 0-4; 11-21 A vs Eintracht Frankfurt 0-1; 11-08 H vs Schalke 04 2-1; 10-31 A vs Werder Bremen 0-2 |
| Bundesliga | VfB Stuttgart | 9 | 9 | 1.80 | 1.80 | 1.105 | 1.105 | 12-06 A vs SV Elversberg 2-5; 11-28 H vs Eintracht Frankfurt 2-2; 11-21 A vs Schalke 04 0-0; 11-07 H vs Werder Bremen 1-0; 10-31 A vs Bayer Leverkusen 4-2 |
| Bundesliga | Werder Bremen | 10 | 6 | 2.00 | 1.20 | 1.227 | 0.736 | 12-05 A vs Eintracht Frankfurt 1-2; 11-27 H vs Borussia Mönchengladbach 3-3; 11-22 H vs Hamburg SV 4-0; 11-07 A vs VfB Stuttgart 0-1; 10-31 H vs TSG Hoffenheim 2-0 |
| Greek Super League | AEK Athens | 11 | 5 | 2.20 | 1.00 | 1.627 | 0.740 | 11-29 H vs PAOK 3-2; 11-21 A vs Kalamata 1-0; 11-08 H vs Levadiakos 2-1; 11-01 A vs Panathinaikos 0-2; 10-24 H vs Panetolikos 5-0 |
| Greek Super League | Aris | 4 | 7 | 0.80 | 1.40 | 0.592 | 1.036 | 12-06 A vs Panathinaikos 0-2; 11-29 H vs Olympiacos 0-2; 11-23 A vs Asteras Tripoli 1-0; 11-07 H vs Panetolikos 3-0; 11-01 A vs Levadiakos 0-3 |
| Greek Super League | Asteras Tripoli | 3 | 8 | 0.60 | 1.60 | 0.444 | 1.184 | 12-06 H vs Kifisia 1-4; 11-28 A vs Volos NFC 0-0; 11-23 H vs Aris 0-1; 11-08 H vs Kalamata 1-1; 11-01 A vs PAOK 1-2 |
| Greek Super League | Atromitos | 5 | 7 | 1.00 | 1.40 | 0.740 | 1.036 | 12-07 A vs Panetolikos 1-2; 11-29 H vs Panathinaikos 0-4; 11-22 A vs Levadiakos 1-1; 11-08 A vs OFI Crete 0-0; 11-02 H vs Volos NFC 3-0 |
| Greek Super League | Iraklis | 7 | 11 | 1.40 | 2.20 | 1.036 | 1.627 | 12-06 A vs OFI Crete 0-2; 11-28 H vs Panetolikos 3-0; 11-22 A vs Olympiacos 2-6; 11-08 H vs Panathinaikos 1-2; 11-02 A vs Kalamata 1-1 |
| Greek Super League | Kalamata | 7 | 6 | 1.40 | 1.20 | 1.036 | 0.888 | 12-06 H vs Levadiakos 3-1; 11-28 A vs Kifisia 2-2; 11-21 H vs AEK Athens 0-1; 11-08 A vs Asteras Tripoli 1-1; 11-02 H vs Iraklis 1-1 |
| Greek Super League | Levadiakos | 6 | 7 | 1.20 | 1.40 | 0.888 | 1.036 | 12-06 A vs Kalamata 1-3; 11-29 A vs OFI Crete 0-1; 11-22 H vs Atromitos 1-1; 11-08 A vs AEK Athens 1-2; 11-01 H vs Aris 3-0 |
| Greek Super League | Olympiacos | 17 | 5 | 3.40 | 1.00 | 2.515 | 0.740 | 11-29 A vs Aris 2-0; 11-22 H vs Iraklis 6-2; 11-08 H vs PAOK 1-1; 10-31 A vs Kifisia 3-2; 10-25 H vs Kalamata 5-0 |
| Greek Super League | PAOK | 11 | 5 | 2.20 | 1.00 | 1.627 | 0.740 | 12-06 H vs Volos NFC 2-0; 11-29 A vs AEK Athens 2-3; 11-22 H vs Kifisia 4-0; 11-08 A vs Olympiacos 1-1; 11-01 H vs Asteras Tripoli 2-1 |
| Greek Super League | Panathinaikos | 12 | 1 | 2.40 | 0.20 | 1.775 | 0.148 | 12-06 H vs Aris 2-0; 11-29 A vs Atromitos 4-0; 11-22 H vs OFI Crete 2-0; 11-08 A vs Iraklis 2-1; 11-01 H vs AEK Athens 2-0 |
| Greek Super League | Panetolikos | 3 | 8 | 0.60 | 1.60 | 0.444 | 1.184 | 12-07 H vs Atromitos 2-1; 11-28 A vs Iraklis 0-3; 11-22 H vs Volos NFC 1-0; 11-07 A vs Aris 0-3; 11-01 H vs OFI Crete 0-1 |
| Greek Super League | Volos NFC | 1 | 9 | 0.20 | 1.80 | 0.148 | 1.332 | 12-06 A vs PAOK 0-2; 11-28 H vs Asteras Tripoli 0-0; 11-22 A vs Panetolikos 0-1; 11-07 H vs Kifisia 1-3; 11-02 A vs Atromitos 0-3 |
| Serie A | AC Milan | 12 | 3 | 2.40 | 0.60 | 1.768 | 0.442 | 12-06 H vs Parma 1-0; 11-30 A vs Cagliari 1-0; 11-22 H vs Frosinone 5-1; 11-08 A vs Genoa 2-1; 10-31 H vs Internazionale 3-1 |
| Serie A | AS Roma | 17 | 4 | 3.40 | 0.80 | 2.505 | 0.589 | 12-04 A vs Bologna 0-1; 11-29 H vs Monza 4-0; 11-21 A vs Parma 5-1; 11-07 H vs Sassuolo 3-0; 10-31 A vs Udinese 5-2 |
| Serie A | Bologna | 6 | 3 | 1.20 | 0.60 | 0.884 | 0.442 | 12-04 H vs AS Roma 1-0; 11-27 A vs Venezia 0-0; 11-22 H vs Udinese 1-1; 11-07 A vs Parma 2-1; 10-31 H vs Monza 2-1 |
| Serie A | Cagliari | 3 | 8 | 0.60 | 1.60 | 0.442 | 1.179 | 12-07 A vs Fiorentina 1-3; 11-30 H vs AC Milan 0-1; 11-21 A vs Como 0-2; 11-07 H vs Frosinone 1-0; 11-01 A vs Lazio 1-2 |
| Serie A | Como | 6 | 4 | 1.20 | 0.80 | 0.884 | 0.589 | 12-05 A vs Monza 0-2; 11-29 H vs Juventus 3-0; 11-21 H vs Cagliari 2-0; 11-08 A vs Internazionale 0-2; 11-01 H vs Venezia 1-0 |
| Serie A | Fiorentina | 9 | 9 | 1.80 | 1.80 | 1.326 | 1.326 | 12-07 H vs Cagliari 3-1; 11-29 A vs Udinese 0-1; 11-23 A vs Monza 0-3; 11-08 H vs Juventus 2-2; 11-02 A vs Sassuolo 4-2 |
| Serie A | Frosinone | 10 | 10 | 2.00 | 2.00 | 1.474 | 1.474 | 12-05 H vs Internazionale 4-4; 11-28 H vs Parma 3-0; 11-22 A vs AC Milan 1-5; 11-07 A vs Cagliari 0-1; 11-01 H vs Torino 2-0 |
| Serie A | Internazionale | 15 | 11 | 3.00 | 2.20 | 2.211 | 1.621 | 12-05 A vs Frosinone 4-4; 11-28 H vs Genoa 4-0; 11-22 A vs Atalanta 4-4; 11-08 H vs Como 2-0; 10-31 A vs AC Milan 1-3 |
| Serie A | Lazio | 10 | 5 | 2.00 | 1.00 | 1.474 | 0.737 | 12-06 H vs Atalanta 2-2; 11-28 A vs Torino 2-1; 11-21 H vs Lecce 3-0; 11-08 A vs Napoli 1-1; 11-01 H vs Cagliari 2-1 |
| Serie A | Lecce | 4 | 8 | 0.80 | 1.60 | 0.589 | 1.179 | 12-05 A vs Napoli 1-0; 11-30 H vs Atalanta 1-2; 11-21 A vs Lazio 0-3; 11-07 A vs Torino 1-1; 11-01 H vs Genoa 1-2 |
| Serie A | Napoli | 2 | 4 | 0.40 | 0.80 | 0.295 | 0.589 | 12-05 H vs Lecce 0-1; 11-29 A vs Sassuolo 0-0; 11-21 H vs Torino 1-0; 11-08 H vs Lazio 1-1; 11-01 A vs Juventus 0-2 |
| Serie A | Parma | 5 | 11 | 1.00 | 2.20 | 0.737 | 1.621 | 12-06 A vs AC Milan 0-1; 11-28 A vs Frosinone 0-3; 11-21 H vs AS Roma 1-5; 11-07 H vs Bologna 1-2; 11-02 A vs Atalanta 3-0 |
| Serie A | Sassuolo | 3 | 11 | 0.60 | 2.20 | 0.442 | 1.621 | 12-07 A vs Venezia 1-2; 11-29 H vs Napoli 0-0; 11-22 H vs Genoa 0-2; 11-07 A vs AS Roma 0-3; 11-02 H vs Fiorentina 2-4 |
| Serie A | Torino | 4 | 8 | 0.80 | 1.60 | 0.589 | 1.179 | 12-06 A vs Genoa 2-2; 11-28 H vs Lazio 1-2; 11-21 A vs Napoli 0-1; 11-07 H vs Lecce 1-1; 11-01 A vs Frosinone 0-2 |
| Serie A | Udinese | 5 | 12 | 1.00 | 2.40 | 0.737 | 1.768 | 12-06 A vs Juventus 0-4; 11-29 H vs Fiorentina 1-0; 11-22 A vs Bologna 1-1; 11-06 A vs Venezia 1-2; 10-31 H vs AS Roma 2-5 |
| Serie A | Venezia | 4 | 7 | 0.80 | 1.40 | 0.589 | 1.032 | 12-07 H vs Sassuolo 2-1; 11-27 H vs Bologna 0-0; 11-22 A vs Juventus 0-4; 11-06 H vs Udinese 2-1; 11-01 A vs Como 0-1 |
| Liga MX | Cruz Azul | 9 | 5 | 1.80 | 1.00 | 1.400 | 0.778 | 12-06 H vs Toluca 2-0; 12-03 A vs Toluca 1-2; 11-30 H vs León 2-2; 11-27 A vs León 4-0; 11-22 A vs Guadalajara 0-1 |
| Liga MX | Guadalajara | 7 | 4 | 1.40 | 0.80 | 1.089 | 0.622 | 12-07 H vs Monterrey 1-1; 12-04 A vs Monterrey 0-0; 11-30 H vs Pachuca 4-1; 11-27 A vs Pachuca 1-2; 11-22 H vs Cruz Azul 1-0 |
| Eredivisie | ADO Den Haag | 8 | 12 | 1.60 | 2.40 | 0.870 | 1.305 | 11-29 H vs FC Utrecht 3-4; 11-22 A vs Ajax Amsterdam 0-3; 11-07 H vs Sparta Rotterdam 3-1; 11-01 A vs PEC Zwolle 0-1; 10-24 H vs Heerenveen 2-3 |
| Eredivisie | AZ Alkmaar | 11 | 8 | 2.20 | 1.60 | 1.196 | 0.870 | 12-05 H vs PSV Eindhoven 1-2; 11-29 A vs PEC Zwolle 1-1; 11-22 A vs Sparta Rotterdam 5-1; 11-08 H vs FC Groningen 4-3; 10-31 A vs Ajax Amsterdam 0-1 |
| Eredivisie | Ajax Amsterdam | 11 | 3 | 2.20 | 0.60 | 1.196 | 0.326 | 12-06 H vs FC Utrecht 4-0; 11-29 A vs Feyenoord Rotterdam 1-1; 11-22 H vs ADO Den Haag 3-0; 11-08 A vs FC Twente 2-2; 10-31 H vs AZ Alkmaar 1-0 |
| Eredivisie | Excelsior | 4 | 13 | 0.80 | 2.60 | 0.435 | 1.414 | 11-28 H vs Telstar 1-0; 11-21 A vs Feyenoord Rotterdam 3-2; 11-07 H vs Go Ahead Eagles 0-1; 11-01 H vs FC Twente 0-9; 10-25 A vs Fortuna Sittard 0-1 |
| Eredivisie | FC Groningen | 8 | 12 | 1.60 | 2.40 | 0.870 | 1.305 | 12-04 A vs Telstar 1-1; 11-27 H vs Willem II 1-1; 11-21 H vs Heerenveen 1-3; 11-08 A vs AZ Alkmaar 3-4; 11-01 H vs Sparta Rotterdam 2-3 |
| Eredivisie | FC Utrecht | 10 | 17 | 2.00 | 3.40 | 1.088 | 1.849 | 12-06 A vs Ajax Amsterdam 0-4; 11-29 A vs ADO Den Haag 4-3; 11-21 H vs SC Cambuur 2-3; 11-08 H vs NEC Nijmegen 2-3; 11-01 A vs Telstar 2-4 |
| Eredivisie | Feyenoord Rotterdam | 7 | 11 | 1.40 | 2.20 | 0.761 | 1.196 | 12-05 A vs Willem II 0-1; 11-29 H vs Ajax Amsterdam 1-1; 11-21 H vs Excelsior 2-3; 11-08 A vs Heerenveen 3-5; 10-31 H vs Fortuna Sittard 1-1 |
| Eredivisie | Fortuna Sittard | 5 | 5 | 1.00 | 1.00 | 0.544 | 0.544 | 12-05 H vs PEC Zwolle 0-0; 11-29 H vs Heerenveen 1-2; 11-22 A vs Go Ahead Eagles 1-0; 11-07 H vs Telstar 2-2; 10-31 A vs Feyenoord Rotterdam 1-1 |
| Eredivisie | Go Ahead Eagles | 4 | 11 | 0.80 | 2.20 | 0.435 | 1.196 | 12-06 H vs FC Twente 3-2; 11-28 A vs PSV Eindhoven 0-4; 11-22 H vs Fortuna Sittard 0-1; 11-07 A vs Excelsior 1-0; 10-31 A vs SC Cambuur 0-4 |
| Eredivisie | Heerenveen | 13 | 6 | 2.60 | 1.20 | 1.414 | 0.653 | 12-06 H vs SC Cambuur 2-1; 11-29 A vs Fortuna Sittard 2-1; 11-21 A vs FC Groningen 3-1; 11-08 H vs Feyenoord Rotterdam 5-3; 10-31 H vs NEC Nijmegen 1-0 |
| Eredivisie | NEC Nijmegen | 7 | 8 | 1.40 | 1.60 | 0.761 | 0.870 | 12-05 A vs Sparta Rotterdam 3-0; 11-29 H vs FC Twente 0-1; 11-21 H vs PSV Eindhoven 1-4; 11-08 A vs FC Utrecht 3-2; 10-31 A vs Heerenveen 0-1 |
| Eredivisie | PEC Zwolle | 6 | 3 | 1.20 | 0.60 | 0.653 | 0.326 | 12-05 A vs Fortuna Sittard 0-0; 11-29 H vs AZ Alkmaar 1-1; 11-21 A vs Telstar 3-1; 11-06 A vs Willem II 1-1; 11-01 H vs ADO Den Haag 1-0 |
| Eredivisie | PSV Eindhoven | 22 | 4 | 4.40 | 0.80 | 2.393 | 0.435 | 12-05 A vs AZ Alkmaar 2-1; 11-28 H vs Go Ahead Eagles 4-0; 11-21 A vs NEC Nijmegen 4-1; 11-08 A vs SC Cambuur 5-2; 10-31 H vs Willem II 7-0 |
| Eredivisie | SC Cambuur | 12 | 11 | 2.40 | 2.20 | 1.305 | 1.196 | 12-06 A vs Heerenveen 1-2; 11-28 H vs Sparta Rotterdam 2-2; 11-21 A vs FC Utrecht 3-2; 11-08 H vs PSV Eindhoven 2-5; 10-31 H vs Go Ahead Eagles 4-0 |
| Eredivisie | Telstar | 8 | 9 | 1.60 | 1.80 | 0.870 | 0.979 | 12-04 H vs FC Groningen 1-1; 11-28 A vs Excelsior 0-1; 11-21 H vs PEC Zwolle 1-3; 11-07 A vs Fortuna Sittard 2-2; 11-01 H vs FC Utrecht 4-2 |
| Eredivisie | Willem II | 4 | 11 | 0.80 | 2.20 | 0.435 | 1.196 | 12-05 H vs Feyenoord Rotterdam 1-0; 11-27 A vs FC Groningen 1-1; 11-22 A vs FC Twente 1-2; 11-06 H vs PEC Zwolle 1-1; 10-31 A vs PSV Eindhoven 0-7 |
| Portuguese Primeira Liga | Académico de Viseu | 6 | 8 | 1.20 | 1.60 | 0.800 | 1.067 | 12-06 A vs FC Famalicao 1-3; 11-28 H vs Alverca 1-2; 11-08 A vs C.D. Nacional 0-1; 11-01 H vs Rio Ave 2-1; 10-25 A vs Sporting CP 2-1 |
| Portuguese Primeira Liga | Alverca | 7 | 6 | 1.40 | 1.20 | 0.933 | 0.800 | 12-07 H vs Moreirense 4-2; 11-28 A vs Académico de Viseu 2-1; 11-07 H vs Casa Pia 1-1; 11-02 A vs Benfica 0-1; 10-24 H vs Arouca 0-1 |
| Portuguese Primeira Liga | Arouca | 4 | 4 | 0.80 | 0.80 | 0.533 | 0.533 | 12-05 A vs Braga 2-3; 11-28 H vs Rio Ave 0-0; 11-06 A vs FC Famalicao 0-1; 11-01 H vs C.D. Nacional 1-0; 10-24 A vs Alverca 1-0 |
| Portuguese Primeira Liga | C.D. Nacional | 4 | 6 | 0.80 | 1.20 | 0.533 | 0.800 | 12-05 H vs Benfica 0-4; 11-27 A vs Maritimo 2-1; 11-08 H vs Académico de Viseu 1-0; 11-01 A vs Arouca 0-1; 10-25 H vs Braga 1-0 |
| Portuguese Primeira Liga | Casa Pia | 6 | 6 | 1.20 | 1.20 | 0.800 | 0.800 | 12-06 A vs Rio Ave 2-2; 11-30 H vs Braga 1-1; 11-07 A vs Alverca 1-1; 10-30 H vs Sporting CP 0-2; 10-24 A vs Estrela 2-0 |
| Portuguese Primeira Liga | Estoril | 3 | 13 | 0.60 | 2.60 | 0.400 | 1.733 | 12-06 H vs Vitória de Guimaraes 0-0; 11-29 A vs Gil Vicente 1-4; 10-31 A vs FC Porto 0-4; 10-25 H vs Moreirense 1-3; 10-10 A vs Académico de Viseu 1-2 |
| Portuguese Primeira Liga | Estrela | 5 | 8 | 1.00 | 1.60 | 0.667 | 1.067 | 12-06 H vs Gil Vicente 1-0; 11-28 A vs Vitória de Guimaraes 1-1; 11-08 H vs Benfica 2-3; 10-31 A vs Moreirense 1-2; 10-24 H vs Casa Pia 0-2 |
| Portuguese Primeira Liga | FC Famalicao | 8 | 8 | 1.60 | 1.60 | 1.067 | 1.067 | 12-06 H vs Académico de Viseu 3-1; 11-30 A vs Benfica 0-4; 11-06 H vs Arouca 1-0; 11-01 A vs Braga 0-3; 10-25 A vs Rio Ave 4-0 |
| Portuguese Primeira Liga | FC Porto | 11 | 3 | 2.20 | 0.60 | 1.467 | 0.400 | 12-05 A vs Santa Clara 2-2; 11-29 H vs Sporting CP 2-0; 11-08 A vs Vitória de Guimaraes 2-1; 10-31 H vs Estoril 4-0; 10-24 A vs Gil Vicente 1-0 |
| Portuguese Primeira Liga | Gil Vicente | 6 | 4 | 1.20 | 0.80 | 0.800 | 0.533 | 12-06 A vs Estrela 0-1; 11-29 H vs Estoril 4-1; 11-08 A vs Santa Clara 2-1; 11-02 H vs Vitória de Guimaraes 0-0; 10-24 H vs FC Porto 0-1 |
| Portuguese Primeira Liga | Maritimo | 4 | 14 | 0.80 | 2.80 | 0.533 | 1.867 | 12-04 A vs Sporting CP 2-3; 11-27 H vs C.D. Nacional 1-2; 11-01 H vs Santa Clara 0-2; 10-23 A vs Vitória de Guimaraes 0-5; 10-10 H vs FC Porto 1-2 |
| Portuguese Primeira Liga | Moreirense | 7 | 9 | 1.40 | 1.80 | 0.933 | 1.200 | 12-07 A vs Alverca 2-4; 11-28 H vs Santa Clara 0-2; 11-07 A vs Sporting CP 0-1; 10-31 H vs Estrela 2-1; 10-25 A vs Estoril 3-1 |
| Portuguese Primeira Liga | Rio Ave | 3 | 9 | 0.60 | 1.80 | 0.400 | 1.200 | 12-06 H vs Casa Pia 2-2; 11-28 A vs Arouca 0-0; 11-08 H vs Braga 0-1; 11-01 A vs Académico de Viseu 1-2; 10-25 H vs FC Famalicao 0-4 |
| Portuguese Primeira Liga | Santa Clara | 8 | 6 | 1.60 | 1.20 | 1.067 | 0.800 | 12-05 H vs FC Porto 2-2; 11-28 A vs Moreirense 2-0; 11-08 H vs Gil Vicente 1-2; 11-01 A vs Maritimo 2-0; 10-26 H vs Benfica 1-2 |
| Portuguese Primeira Liga | Sporting CP | 7 | 6 | 1.40 | 1.20 | 0.933 | 0.800 | 12-04 H vs Maritimo 3-2; 11-29 A vs FC Porto 0-2; 11-07 H vs Moreirense 1-0; 10-30 A vs Casa Pia 2-0; 10-25 H vs Académico de Viseu 1-2 |
| Portuguese Primeira Liga | Vitória de Guimaraes | 7 | 3 | 1.40 | 0.60 | 0.933 | 0.400 | 12-06 A vs Estoril 0-0; 11-28 H vs Estrela 1-1; 11-08 H vs FC Porto 1-2; 11-02 A vs Gil Vicente 0-0; 10-23 H vs Maritimo 5-0 |
| Turkish Super Lig | Alanyaspor | 3 | 12 | 0.60 | 2.40 | 0.356 | 1.425 | 12-05 A vs Amed SFK 1-1; 11-27 H vs Konyaspor 1-2; 11-22 A vs Kasimpasa 1-2; 11-08 H vs Trabzonspor 0-2; 11-02 A vs Genclerbirligi 0-5 |
| Turkish Super Lig | Amed SFK | 11 | 9 | 2.20 | 1.80 | 1.306 | 1.069 | 12-05 H vs Alanyaspor 1-1; 11-28 A vs Gaziantep FK 2-1; 11-21 H vs Caykur Rizespor 0-2; 11-07 A vs Galatasaray 3-4; 11-01 H vs Eyupspor 5-1 |
| Turkish Super Lig | Caykur Rizespor | 9 | 6 | 1.80 | 1.20 | 1.069 | 0.713 | 12-04 A vs Galatasaray 2-3; 11-27 H vs Kasimpasa 3-2; 11-21 A vs Amed SFK 2-0; 11-08 H vs Erzurum BB 2-1; 10-31 A vs Kocaelispor 0-0 |
| Turkish Super Lig | Erzurum BB | 4 | 11 | 0.80 | 2.20 | 0.475 | 1.306 | 12-06 H vs Kocaelispor 2-2; 11-29 A vs Fenerbahce 0-3; 11-22 H vs Goztepe 0-1; 11-08 A vs Caykur Rizespor 1-2; 10-31 H vs Çorum FK 1-3 |
| Turkish Super Lig | Eyupspor | 2 | 13 | 0.40 | 2.60 | 0.238 | 1.544 | 12-06 A vs Genclerbirligi 0-0; 11-29 H vs Istanbul Basaksehir 1-5; 11-22 A vs Trabzonspor 0-1; 11-07 H vs Kocaelispor 0-2; 11-01 A vs Amed SFK 1-5 |
| Turkish Super Lig | Fenerbahce | 13 | 6 | 2.60 | 1.20 | 1.544 | 0.713 | 12-05 A vs Istanbul Basaksehir 2-2; 11-29 H vs Erzurum BB 3-0; 11-21 A vs Kocaelispor 2-2; 11-08 A vs Çorum FK 5-0; 10-31 H vs Goztepe 1-2 |
| Turkish Super Lig | Galatasaray | 14 | 7 | 2.80 | 1.40 | 1.663 | 0.831 | 12-04 H vs Caykur Rizespor 3-2; 11-30 A vs Besiktas 1-1; 11-21 H vs Samsunspor 2-1; 11-07 H vs Amed SFK 4-3; 10-30 A vs Konyaspor 4-0 |
| Turkish Super Lig | Genclerbirligi | 7 | 6 | 1.40 | 1.20 | 0.831 | 0.713 | 12-06 H vs Eyupspor 0-0; 11-28 A vs Samsunspor 1-3; 11-21 H vs Gaziantep FK 1-0; 11-08 A vs Besiktas 0-3; 11-02 H vs Alanyaspor 5-0 |
| Turkish Super Lig | Goztepe | 5 | 5 | 1.00 | 1.00 | 0.594 | 0.594 | 12-07 A vs Kasimpasa 1-1; 11-30 H vs Trabzonspor 0-1; 11-22 A vs Erzurum BB 1-0; 11-07 H vs Istanbul Basaksehir 1-2; 10-31 A vs Fenerbahce 2-1 |
| Turkish Super Lig | Istanbul Basaksehir | 18 | 8 | 3.60 | 1.60 | 2.138 | 0.950 | 12-05 H vs Fenerbahce 2-2; 11-29 A vs Eyupspor 5-1; 11-23 H vs Çorum FK 4-2; 11-07 A vs Goztepe 2-1; 11-01 H vs Samsunspor 5-2 |
| Turkish Super Lig | Kasimpasa | 9 | 7 | 1.80 | 1.40 | 1.069 | 0.831 | 12-07 H vs Goztepe 1-1; 11-27 A vs Caykur Rizespor 2-3; 11-22 H vs Alanyaspor 2-1; 11-06 A vs Gaziantep FK 2-0; 11-01 H vs Besiktas 2-2 |
| Turkish Super Lig | Kocaelispor | 7 | 4 | 1.40 | 0.80 | 0.831 | 0.475 | 12-06 A vs Erzurum BB 2-2; 11-29 A vs Çorum FK 1-0; 11-21 H vs Fenerbahce 2-2; 11-07 A vs Eyupspor 2-0; 10-31 H vs Caykur Rizespor 0-0 |
| Turkish Super Lig | Konyaspor | 6 | 10 | 1.20 | 2.00 | 0.713 | 1.188 | 12-05 H vs Gaziantep FK 2-0; 11-27 A vs Alanyaspor 2-1; 11-22 H vs Besiktas 2-4; 11-07 A vs Samsunspor 0-1; 10-30 H vs Galatasaray 0-4 |
| Turkish Super Lig | Samsunspor | 9 | 14 | 1.80 | 2.80 | 1.069 | 1.663 | 12-06 A vs Besiktas 2-6; 11-28 H vs Genclerbirligi 3-1; 11-21 A vs Galatasaray 1-2; 11-07 H vs Konyaspor 1-0; 11-01 A vs Istanbul Basaksehir 2-5 |
| Turkish Super Lig | Trabzonspor | 9 | 0 | 1.80 | 0.00 | 1.069 | 0.000 | 12-06 H vs Çorum FK 3-0; 11-30 A vs Goztepe 1-0; 11-22 H vs Eyupspor 1-0; 11-08 A vs Alanyaspor 2-0; 11-01 H vs Gaziantep FK 2-0 |
| Turkish Super Lig | Çorum FK | 5 | 14 | 1.00 | 2.80 | 0.594 | 1.663 | 12-06 A vs Trabzonspor 0-3; 11-29 H vs Kocaelispor 0-1; 11-23 A vs Istanbul Basaksehir 2-4; 11-08 H vs Fenerbahce 0-5; 10-31 A vs Erzurum BB 3-1 |
| MLS | Charlotte FC | 14 | 6 | 2.80 | 1.20 | 1.987 | 0.852 | 12-06 H vs FC Cincinnati 3-1; 11-28 H vs Chicago Fire FC 2-1; 11-22 A vs Chicago Fire FC 2-1; 11-07 A vs Inter Miami CF 3-3; 10-31 H vs Orlando City SC 4-0 |
| MLS | New England Revolution | 6 | 4 | 1.20 | 0.80 | 0.852 | 0.568 | 12-06 H vs Columbus Crew 2-1; 12-03 H vs Philadelphia Union 2-1; 11-28 A vs Philadelphia Union 0-1; 11-21 H vs Philadelphia Union 2-0; 11-07 A vs Orlando City SC 0-1 |
| MLS | St. Louis CITY SC | 8 | 6 | 1.60 | 1.20 | 1.135 | 0.852 | 12-06 A vs FC Dallas 2-0; 12-03 H vs LAFC 1-0; 11-29 A vs LAFC 1-4; 11-24 H vs LAFC 3-2; 11-08 A vs Houston Dynamo FC 1-0 |
| MLS | Vancouver Whitecaps | 14 | 3 | 2.80 | 0.60 | 1.987 | 0.426 | 12-06 H vs San Jose Earthquakes 4-2; 11-28 A vs Real Salt Lake 1-0; 11-23 H vs Real Salt Lake 2-0; 11-07 A vs CF Montréal 2-0; 11-01 H vs Seattle Sounders FC 5-1 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261108, 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206 | 10 | 20 | 9 | 2.900 | 2.000 | 0.900 | 1.450 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261127, 20261128, 20261129, 20261201, 20261202, 20261205, 20261206, 20261208, 20261209 | 16 | 22 | 15 | 2.312 | 1.375 | 0.938 | 1.156 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261123, 20261127, 20261128, 20261129, 20261201, 20261202, 20261203, 20261205, 20261206 | 31 | 48 | 38 | 2.774 | 1.548 | 1.226 | 1.387 |
| LaLiga | 20261128, 20261129, 20261130, 20261202, 20261204, 20261205, 20261206, 20261207, 20261209 | 22 | 39 | 50 | 4.045 | 1.773 | 2.273 | 2.023 |
| Ligue 1 | 20261120, 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206 | 27 | 39 | 41 | 2.963 | 1.444 | 1.519 | 1.481 |
| Bundesliga | 20261120, 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206 | 27 | 53 | 35 | 3.259 | 1.963 | 1.296 | 1.630 |
| Greek Super League | 20261107, 20261108, 20261121, 20261122, 20261123, 20261128, 20261129, 20261206, 20261207 | 27 | 44 | 29 | 2.704 | 1.630 | 1.074 | 1.352 |
| Serie A | 20261123, 20261127, 20261128, 20261129, 20261130, 20261204, 20261205, 20261206, 20261207 | 21 | 41 | 16 | 2.714 | 1.952 | 0.762 | 1.357 |
| Liga MX | 20261122, 20261125, 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206 | 14 | 20 | 16 | 2.571 | 1.429 | 1.143 | 1.286 |
| Eredivisie | 20261108, 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206 | 31 | 54 | 60 | 3.677 | 1.742 | 1.935 | 1.839 |
| Portuguese Primeira Liga | 20261108, 20261127, 20261128, 20261129, 20261130, 20261204, 20261205, 20261206, 20261207 | 23 | 37 | 32 | 3.000 | 1.609 | 1.391 | 1.500 |
| Turkish Super Lig | 20261123, 20261127, 20261128, 20261129, 20261130, 20261204, 20261205, 20261206, 20261207 | 19 | 37 | 27 | 3.368 | 1.947 | 1.421 | 1.684 |
| MLS | 20261121, 20261122, 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206 | 22 | 40 | 22 | 2.818 | 1.818 | 1.000 | 1.409 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-11 al 2026-12-13: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 158 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 79 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
