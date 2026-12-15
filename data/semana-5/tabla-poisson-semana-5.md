# Tabla de probabilidades Poisson — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-17. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-17.

## (a) Tabla de los 67 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | 11:00 | Turkish Super Lig | Amed SFK | Goztepe | 1.37 | 1.16 | 41.8% | 26.6% | 31.6% | 46.4% | 51.2% |
| 2026-12-18 | 11:00 | Turkish Super Lig | Kasimpasa | Fenerbahce | 1.10 | 1.81 | 22.9% | 23.0% | 54.0% | 55.6% | 55.8% |
| 2026-12-18 | 11:30 | Serie A | Frosinone | Lazio | 1.80 | 2.77 | 24.2% | 17.6% | 58.2% | 83.4% | 78.3% |
| 2026-12-18 | 13:00 | Eredivisie | Telstar | Willem II | 0.60 | 1.05 | 20.8% | 33.4% | 45.8% | 23.0% | 29.4% |
| 2026-12-18 | 13:30 | Bundesliga | Bayern Munich | Werder Bremen | 1.02 | 0.75 | 41.1% | 32.7% | 26.2% | 26.3% | 33.8% |
| 2026-12-18 | 13:45 | Serie A | Lecce | Internazionale | 1.08 | 2.74 | 12.4% | 15.4% | 72.2% | 73.5% | 61.9% |
| 2026-12-18 | 20:00 | MLS | Vancouver Whitecaps | New England Revolution | 1.29 | 0.30 | 62.1% | 29.2% | 8.7% | 21.4% | 18.9% |
| 2026-12-19 | 04:30 | Turkish Super Lig | Konyaspor | Eyupspor | 2.31 | 0.22 | 85.0% | 12.6% | 2.5% | 46.3% | 17.6% |
| 2026-12-19 | 06:30 | Premier League | Brentford | Newcastle United | 1.41 | 0.45 | 61.1% | 27.1% | 11.8% | 28.6% | 27.5% |
| 2026-12-19 | 07:00 | LaLiga | Sevilla | Racing Santander | 1.74 | 0.78 | 60.3% | 23.3% | 16.4% | 46.0% | 44.5% |
| 2026-12-19 | 07:00 | Turkish Super Lig | Istanbul Basaksehir | Erzurum BB | 3.21 | 0.58 | 87.4% | 8.9% | 3.8% | 73.0% | 42.2% |
| 2026-12-19 | 08:00 | Serie A | Sassuolo | Parma | 0.72 | 0.48 | 36.8% | 41.4% | 21.8% | 12.2% | 19.7% |
| 2026-12-19 | 08:30 | Bundesliga | Bayer Leverkusen | Eintracht Frankfurt | 2.23 | 0.51 | 76.9% | 16.1% | 6.9% | 51.6% | 35.5% |
| 2026-12-19 | 08:30 | Bundesliga | FC Augsburg | SC Paderborn 07 | 3.55 | 2.06 | 66.0% | 14.4% | 19.6% | 91.9% | 84.8% |
| 2026-12-19 | 08:30 | Bundesliga | Mainz | FC Cologne | 1.09 | 2.27 | 17.0% | 19.1% | 63.9% | 65.3% | 59.6% |
| 2026-12-19 | 08:30 | Bundesliga | SV Elversberg | Hamburg SV | 2.05 | 1.24 | 56.1% | 21.2% | 22.7% | 63.8% | 61.9% |
| 2026-12-19 | 09:00 | Premier League | AFC Bournemouth | Coventry City | 2.06 | 1.19 | 57.4% | 21.1% | 21.5% | 62.9% | 60.6% |
| 2026-12-19 | 09:00 | Premier League | Leeds United | Fulham | 2.12 | 0.56 | 73.6% | 17.8% | 8.6% | 50.1% | 37.9% |
| 2026-12-19 | 09:00 | Premier League | Manchester City | Hull City | 0.79 | 1.98 | 14.2% | 20.7% | 65.1% | 52.3% | 47.2% |
| 2026-12-19 | 09:00 | Greek Super League | Volos NFC | Levadiakos | 0.25 | 1.01 | 9.0% | 36.1% | 55.0% | 13.3% | 13.9% |
| 2026-12-19 | 09:15 | LaLiga | Valencia | Espanyol | 0.47 | 0.47 | 26.2% | 48.2% | 25.6% | 7.0% | 14.1% |
| 2026-12-19 | 09:30 | Eredivisie | Excelsior | AZ Alkmaar | 1.45 | 3.15 | 14.4% | 14.4% | 71.1% | 83.7% | 73.2% |
| 2026-12-19 | 10:00 | Turkish Super Lig | Galatasaray | Alanyaspor | 3.46 | 0.68 | 88.0% | 8.2% | 3.9% | 78.1% | 47.6% |
| 2026-12-19 | 11:00 | Serie A | AC Milan | Como | 1.64 | 0.48 | 66.0% | 23.5% | 10.5% | 35.7% | 30.9% |
| 2026-12-19 | 11:30 | Premier League | Liverpool | Tottenham Hotspur | 0.82 | 0.85 | 32.1% | 34.4% | 33.5% | 23.5% | 32.0% |
| 2026-12-19 | 11:30 | LaLiga | Osasuna | Villarreal | 0.56 | 1.50 | 13.9% | 26.0% | 60.1% | 34.0% | 33.5% |
| 2026-12-19 | 11:30 | Bundesliga | RB Leipzig | Borussia Dortmund | 1.59 | 2.03 | 30.6% | 21.4% | 48.0% | 70.1% | 69.2% |
| 2026-12-19 | 11:30 | Greek Super League | Asteras Tripoli | PAOK | 0.55 | 1.76 | 11.1% | 22.1% | 66.8% | 40.9% | 35.3% |
| 2026-12-19 | 11:45 | Eredivisie | Fortuna Sittard | Sparta Rotterdam | 1.81 | 0.83 | 60.4% | 22.7% | 16.9% | 49.2% | 47.3% |
| 2026-12-19 | 12:00 | Greek Super League | Kifisia | Atromitos | 3.05 | 0.76 | 82.7% | 11.2% | 6.1% | 73.2% | 50.5% |
| 2026-12-19 | 12:00 | Portuguese Primeira Liga | Alverca | Gil Vicente | 1.43 | 0.90 | 49.5% | 26.9% | 23.7% | 41.3% | 45.2% |
| 2026-12-19 | 13:45 | Serie A | AS Roma | Juventus | 2.99 | 1.01 | 77.0% | 13.3% | 9.7% | 76.2% | 60.5% |
| 2026-12-19 | 14:00 | LaLiga | Barcelona | Real Sociedad | 6.32 | 0.68 | 98.4% | 1.2% | 0.4% | 97.0% | 49.2% |
| 2026-12-19 | 14:00 | Eredivisie | FC Utrecht | Heerenveen | 1.63 | 4.65 | 7.2% | 8.0% | 84.8% | 94.9% | 79.6% |
| 2026-12-19 | 14:30 | Portuguese Primeira Liga | Arouca | Casa Pia | 0.72 | 0.43 | 38.1% | 42.3% | 19.6% | 10.9% | 17.9% |
| 2026-12-20 | 04:30 | Turkish Super Lig | Genclerbirligi | Çorum FK | 1.40 | 0.39 | 62.8% | 27.1% | 10.1% | 26.6% | 24.1% |
| 2026-12-20 | 05:15 | Eredivisie | NEC Nijmegen | ADO Den Haag | 2.17 | 1.00 | 64.0% | 19.6% | 16.4% | 61.4% | 56.0% |
| 2026-12-20 | 05:30 | Serie A | Fiorentina | Bologna | 0.66 | 0.92 | 24.8% | 35.1% | 40.1% | 21.1% | 29.0% |
| 2026-12-20 | 07:00 | LaLiga | Rayo Vallecano | Málaga | 1.29 | 0.87 | 46.1% | 28.6% | 25.3% | 36.7% | 42.2% |
| 2026-12-20 | 07:00 | Turkish Super Lig | Samsunspor | Gaziantep FK | 2.47 | 0.48 | 81.1% | 13.5% | 5.4% | 56.7% | 35.1% |
| 2026-12-20 | 07:30 | Eredivisie | Feyenoord Rotterdam | FC Twente | 1.99 | 6.10 | 4.5% | 5.0% | 90.5% | 98.7% | 86.1% |
| 2026-12-20 | 07:30 | Eredivisie | SC Cambuur | FC Groningen | 3.79 | 3.72 | 43.7% | 14.8% | 41.5% | 98.0% | 95.4% |
| 2026-12-20 | 08:00 | Premier League | Brighton & Hove Albion | Ipswich Town | 0.65 | 0.34 | 37.4% | 46.0% | 16.7% | 7.8% | 13.7% |
| 2026-12-20 | 08:00 | Premier League | Nottingham Forest | Everton | 1.94 | 0.99 | 59.5% | 21.7% | 18.7% | 56.0% | 53.7% |
| 2026-12-20 | 08:00 | Premier League | Sunderland | Crystal Palace | 1.41 | 1.69 | 32.1% | 23.6% | 44.3% | 60.0% | 61.7% |
| 2026-12-20 | 08:00 | Serie A | Torino | Cagliari | 1.38 | 0.42 | 61.3% | 27.6% | 11.1% | 26.8% | 25.4% |
| 2026-12-20 | 08:00 | Serie A | Venezia | Monza | 0.79 | 0.97 | 28.4% | 33.2% | 38.4% | 25.8% | 33.8% |
| 2026-12-20 | 08:30 | Bundesliga | SC Freiburg | VfB Stuttgart | 1.82 | 0.53 | 68.9% | 21.2% | 10.0% | 41.6% | 34.3% |
| 2026-12-20 | 09:00 | Greek Super League | Olympiacos | Panetolikos | 3.88 | 0.60 | 91.8% | 5.8% | 2.4% | 82.5% | 44.4% |
| 2026-12-20 | 09:15 | LaLiga | Celta Vigo | Atlético Madrid | 1.08 | 2.45 | 15.1% | 17.6% | 67.3% | 68.5% | 60.4% |
| 2026-12-20 | 09:30 | Greek Super League | Panathinaikos | Iraklis | 4.44 | 0.35 | 96.6% | 2.7% | 0.7% | 85.6% | 29.4% |
| 2026-12-20 | 09:30 | Portuguese Primeira Liga | C.D. Nacional | Moreirense | 1.02 | 0.77 | 40.6% | 32.5% | 26.9% | 26.8% | 34.5% |
| 2026-12-20 | 09:45 | Eredivisie | Go Ahead Eagles | Ajax Amsterdam | 0.48 | 2.86 | 3.9% | 10.4% | 85.7% | 64.9% | 36.0% |
| 2026-12-20 | 10:00 | Turkish Super Lig | Besiktas | Caykur Rizespor | 2.80 | 1.59 | 62.9% | 17.0% | 20.2% | 81.4% | 74.8% |
| 2026-12-20 | 10:30 | Premier League | Arsenal | Manchester United | 3.82 | 0.99 | 86.4% | 8.4% | 5.3% | 85.8% | 61.4% |
| 2026-12-20 | 10:30 | Bundesliga | 1. FC Union Berlin | TSG Hoffenheim | 0.73 | 1.46 | 18.6% | 26.6% | 54.8% | 37.5% | 39.8% |
| 2026-12-20 | 10:30 | Greek Super League | OFI Crete | Kalamata | 0.92 | 0.81 | 36.5% | 33.6% | 29.9% | 25.1% | 33.4% |
| 2026-12-20 | 11:00 | Serie A | Genoa | Udinese | 1.64 | 1.27 | 46.1% | 24.3% | 29.6% | 55.6% | 57.9% |
| 2026-12-20 | 11:30 | LaLiga | Alavés | Elche | 1.81 | 0.41 | 71.8% | 20.6% | 7.6% | 38.1% | 28.0% |
| 2026-12-20 | 11:30 | LaLiga | Getafe | Levante | 0.00 | 1.17 | 0.0% | 31.2% | 68.8% | 11.3% | 0.0% |
| 2026-12-20 | 11:30 | Greek Super League | Aris | AEK Athens | 0.92 | 1.26 | 27.2% | 28.7% | 44.1% | 37.3% | 43.2% |
| 2026-12-20 | 12:00 | Portuguese Primeira Liga | Estrela | Maritimo | 2.51 | 0.77 | 75.2% | 15.4% | 9.4% | 63.7% | 49.4% |
| 2026-12-20 | 12:30 | Bundesliga | Schalke 04 | Borussia Mönchengladbach | 1.37 | 1.58 | 33.1% | 24.4% | 42.5% | 56.4% | 59.1% |
| 2026-12-20 | 13:00 | Eredivisie | PSV Eindhoven | PEC Zwolle | 2.86 | 0.60 | 83.5% | 11.3% | 5.2% | 67.1% | 42.3% |
| 2026-12-20 | 13:45 | Serie A | Atalanta | Napoli | 1.18 | 0.48 | 53.5% | 31.4% | 15.2% | 23.4% | 26.6% |
| 2026-12-20 | 14:00 | LaLiga | Deportivo | Real Madrid | 0.45 | 2.53 | 4.7% | 12.8% | 82.5% | 57.2% | 33.4% |
| 2026-12-20 | 14:30 | Portuguese Primeira Liga | Santa Clara | Vitória de Guimaraes | 0.72 | 0.51 | 35.9% | 41.0% | 23.2% | 12.7% | 20.6% |

Promedios de la tabla: xG local 1.71, xG visitante 1.27; P(1) media 46.6%, P(X) media 22.3%, P(2) media 31.1%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Premier League | AFC Bournemouth | 5 | 7 | 1.00 | 1.40 | 0.720 | 1.008 | 12-13 A vs Arsenal 1-4; 12-05 H vs Hull City 0-2; 12-02 H vs Brighton & Hove Albion 0-0; 11-29 A vs Fulham 2-1; 11-21 H vs Nottingham Forest 2-0 |
| Premier League | Arsenal | 10 | 7 | 2.00 | 1.40 | 1.440 | 1.008 | 12-13 H vs AFC Bournemouth 4-1; 12-06 A vs Tottenham Hotspur 1-1; 12-02 A vs Brentford 1-1; 11-29 H vs Manchester City 2-2; 11-21 A vs Newcastle United 2-2 |
| Premier League | Brentford | 12 | 2 | 2.40 | 0.40 | 1.728 | 0.288 | 12-12 A vs Fulham 2-0; 12-05 H vs Manchester City 1-1; 12-02 H vs Arsenal 1-1; 11-28 A vs Manchester United 4-0; 11-23 H vs Everton 4-0 |
| Premier League | Brighton & Hove Albion | 2 | 4 | 0.40 | 0.80 | 0.288 | 0.576 | 12-13 H vs Everton 2-1; 12-05 A vs Nottingham Forest 0-0; 12-02 A vs AFC Bournemouth 0-0; 11-29 H vs Newcastle United 0-1; 11-22 A vs Hull City 0-2 |
| Premier League | Coventry City | 6 | 14 | 1.20 | 2.80 | 0.864 | 2.016 | 12-13 H vs Aston Villa 0-6; 12-05 A vs Manchester United 1-3; 12-01 H vs Ipswich Town 2-0; 11-28 A vs Leeds United 0-3; 11-21 H vs Crystal Palace 3-2 |
| Premier League | Crystal Palace | 10 | 12 | 2.00 | 2.40 | 1.440 | 1.728 | 12-13 H vs Manchester United 2-1; 12-05 A vs Aston Villa 3-3; 12-02 A vs Chelsea 1-2; 11-29 H vs Hull City 2-3; 11-21 A vs Coventry City 2-3 |
| Premier League | Everton | 5 | 11 | 1.00 | 2.20 | 0.720 | 1.584 | 12-13 A vs Brighton & Hove Albion 1-2; 12-06 H vs Fulham 2-2; 12-02 A vs Aston Villa 1-2; 11-29 H vs Liverpool 1-1; 11-23 A vs Brentford 0-4 |
| Premier League | Fulham | 5 | 8 | 1.00 | 1.60 | 0.720 | 1.152 | 12-12 H vs Brentford 0-2; 12-06 A vs Everton 2-2; 12-03 A vs Tottenham Hotspur 1-1; 11-29 H vs AFC Bournemouth 1-2; 11-21 A vs Manchester City 1-1 |
| Premier League | Hull City | 10 | 3 | 2.00 | 0.60 | 1.440 | 0.432 | 12-14 H vs Tottenham Hotspur 2-0; 12-05 A vs AFC Bournemouth 2-0; 12-02 H vs Nottingham Forest 1-1; 11-29 A vs Crystal Palace 3-2; 11-22 H vs Brighton & Hove Albion 2-0 |
| Premier League | Ipswich Town | 3 | 11 | 0.60 | 2.20 | 0.432 | 1.584 | 12-12 H vs Newcastle United 0-3; 12-05 A vs Leeds United 1-2; 12-01 A vs Coventry City 0-2; 11-28 H vs Aston Villa 2-2; 11-21 A vs Tottenham Hotspur 0-2 |
| Premier League | Leeds United | 9 | 4 | 1.80 | 0.80 | 1.296 | 0.576 | 12-12 A vs Liverpool 0-0; 12-05 H vs Ipswich Town 2-1; 12-02 A vs Manchester City 0-2; 11-28 H vs Coventry City 3-0; 11-21 A vs Chelsea 4-1 |
| Premier League | Liverpool | 7 | 5 | 1.40 | 1.00 | 1.008 | 0.720 | 12-12 H vs Leeds United 0-0; 12-05 A vs Chelsea 0-3; 12-02 H vs Sunderland 2-1; 11-29 A vs Everton 1-1; 11-22 H vs Manchester United 4-0 |
| Premier League | Manchester City | 9 | 7 | 1.80 | 1.40 | 1.296 | 1.008 | 12-12 H vs Chelsea 3-3; 12-05 A vs Brentford 1-1; 12-02 H vs Leeds United 2-0; 11-29 A vs Arsenal 2-2; 11-21 H vs Fulham 1-1 |
| Premier League | Manchester United | 5 | 13 | 1.00 | 2.60 | 0.720 | 1.872 | 12-13 A vs Crystal Palace 1-2; 12-05 H vs Coventry City 3-1; 12-02 A vs Newcastle United 1-2; 11-28 H vs Brentford 0-4; 11-22 A vs Liverpool 0-4 |
| Premier League | Newcastle United | 8 | 4 | 1.60 | 0.80 | 1.152 | 0.576 | 12-12 A vs Ipswich Town 3-0; 12-06 H vs Sunderland 0-1; 12-02 H vs Manchester United 2-1; 11-29 A vs Brighton & Hove Albion 1-0; 11-21 H vs Arsenal 2-2 |
| Premier League | Nottingham Forest | 6 | 7 | 1.20 | 1.40 | 0.864 | 1.008 | 12-13 A vs Sunderland 2-2; 12-05 H vs Brighton & Hove Albion 0-0; 12-02 A vs Hull City 1-1; 11-27 H vs Chelsea 3-2; 11-21 A vs AFC Bournemouth 0-2 |
| Premier League | Sunderland | 4 | 6 | 0.80 | 1.20 | 0.576 | 0.864 | 12-13 H vs Nottingham Forest 2-2; 12-06 A vs Newcastle United 1-0; 12-02 A vs Liverpool 1-2; 11-29 H vs Tottenham Hotspur 0-2; 11-21 A vs Aston Villa 0-0 |
| Premier League | Tottenham Hotspur | 6 | 4 | 1.20 | 0.80 | 0.864 | 0.576 | 12-14 A vs Hull City 0-2; 12-06 H vs Arsenal 1-1; 12-03 H vs Fulham 1-1; 11-29 A vs Sunderland 2-0; 11-21 H vs Ipswich Town 2-0 |
| LaLiga | Alavés | 10 | 7 | 2.00 | 1.40 | 1.050 | 0.735 | 12-12 A vs Levante 3-3; 12-04 H vs Espanyol 2-2; 11-28 A vs Real Madrid 2-1; 11-21 H vs Deportivo 3-1; 11-06 A vs Sevilla 0-0 |
| LaLiga | Atlético Madrid | 14 | 12 | 2.80 | 2.40 | 1.470 | 1.260 | 12-13 H vs Valencia 2-2; 12-06 H vs Real Betis 5-6; 12-02 A vs Barcelona 1-2; 11-28 A vs Elche 3-2; 11-22 A vs Getafe 3-0 |
| LaLiga | Barcelona | 20 | 5 | 4.00 | 1.00 | 2.100 | 0.525 | 12-12 A vs Málaga 6-0; 12-05 H vs Celta Vigo 4-1; 12-02 H vs Atlético Madrid 2-1; 11-29 A vs Deportivo 5-1; 11-22 H vs Villarreal 3-2 |
| LaLiga | Celta Vigo | 4 | 9 | 0.80 | 1.80 | 0.420 | 0.945 | 12-14 A vs Espanyol 1-1; 12-05 A vs Barcelona 1-4; 11-29 H vs Villarreal 1-2; 11-21 A vs Real Madrid 1-2; 11-08 H vs Levante 0-0 |
| LaLiga | Deportivo | 5 | 10 | 1.00 | 2.00 | 0.525 | 1.050 | 12-13 H vs Athletic Club 1-1; 12-05 A vs Racing Santander 2-1; 11-29 H vs Barcelona 1-5; 11-21 A vs Alavés 1-3; 11-07 A vs Espanyol 0-0 |
| LaLiga | Elche | 3 | 8 | 0.60 | 1.60 | 0.315 | 0.840 | 12-11 H vs Sevilla 0-0; 12-06 A vs Osasuna 0-2; 11-28 H vs Atlético Madrid 2-3; 11-23 A vs Levante 1-1; 11-08 H vs Real Betis 0-2 |
| LaLiga | Espanyol | 4 | 3 | 0.80 | 0.60 | 0.420 | 0.315 | 12-14 H vs Celta Vigo 1-1; 12-04 A vs Alavés 2-2; 11-30 H vs Getafe 0-0; 11-20 A vs Athletic Club 1-0; 11-07 H vs Deportivo 0-0 |
| LaLiga | Getafe | 0 | 10 | 0.00 | 2.00 | 0.000 | 1.050 | 12-13 A vs Real Sociedad 0-2; 12-06 H vs Valencia 0-3; 11-30 A vs Espanyol 0-0; 11-22 H vs Atlético Madrid 0-3; 11-08 A vs Villarreal 0-2 |
| LaLiga | Levante | 6 | 9 | 1.20 | 1.80 | 0.630 | 0.945 | 12-12 H vs Alavés 3-3; 12-05 A vs Rayo Vallecano 1-2; 11-27 H vs Racing Santander 1-3; 11-23 H vs Elche 1-1; 11-08 A vs Celta Vigo 0-0 |
| LaLiga | Málaga | 5 | 19 | 1.00 | 3.80 | 0.525 | 1.995 | 12-12 H vs Barcelona 0-6; 12-07 A vs Sevilla 1-6; 11-28 H vs Athletic Club 3-4; 11-22 A vs Osasuna 0-1; 11-07 H vs Racing Santander 1-2 |
| LaLiga | Osasuna | 5 | 7 | 1.00 | 1.40 | 0.525 | 0.735 | 12-13 A vs Real Madrid 0-5; 12-06 H vs Elche 2-0; 11-29 A vs Valencia 1-1; 11-22 H vs Málaga 1-0; 11-07 H vs Athletic Club 1-1 |
| LaLiga | Racing Santander | 10 | 7 | 2.00 | 1.40 | 1.050 | 0.735 | 12-12 A vs Real Betis 1-1; 12-05 H vs Deportivo 1-2; 11-27 A vs Levante 3-1; 11-22 H vs Real Sociedad 3-2; 11-07 A vs Málaga 2-1 |
| LaLiga | Rayo Vallecano | 3 | 9 | 0.60 | 1.80 | 0.315 | 0.945 | 12-12 A vs Villarreal 0-2; 12-09 H vs Athletic Club 0-5; 12-05 H vs Levante 2-1; 11-28 A vs Real Betis 1-0; 11-21 H vs Valencia 0-1 |
| LaLiga | Real Madrid | 13 | 4 | 2.60 | 0.80 | 1.365 | 0.420 | 12-13 H vs Osasuna 5-0; 12-06 A vs Athletic Club 1-1; 12-02 A vs Real Sociedad 4-0; 11-28 H vs Alavés 1-2; 11-21 H vs Celta Vigo 2-1 |
| LaLiga | Real Sociedad | 7 | 14 | 1.40 | 2.80 | 0.735 | 1.470 | 12-13 H vs Getafe 2-0; 12-05 A vs Villarreal 1-3; 12-02 H vs Real Madrid 0-4; 11-29 H vs Sevilla 2-4; 11-22 A vs Racing Santander 2-3 |
| LaLiga | Sevilla | 11 | 4 | 2.20 | 0.80 | 1.155 | 0.420 | 12-11 A vs Elche 0-0; 12-07 H vs Málaga 6-1; 11-29 A vs Real Sociedad 4-2; 11-21 H vs Real Betis 1-1; 11-06 H vs Alavés 0-0 |
| LaLiga | Valencia | 7 | 6 | 1.40 | 1.20 | 0.735 | 0.630 | 12-13 A vs Atlético Madrid 2-2; 12-06 A vs Getafe 3-0; 11-29 H vs Osasuna 1-1; 11-21 A vs Rayo Vallecano 1-0; 11-07 H vs Real Madrid 0-3 |
| LaLiga | Villarreal | 11 | 5 | 2.20 | 1.00 | 1.155 | 0.525 | 12-12 H vs Rayo Vallecano 2-0; 12-05 H vs Real Sociedad 3-1; 11-29 A vs Celta Vigo 2-1; 11-22 A vs Barcelona 2-3; 11-08 H vs Getafe 2-0 |
| Bundesliga | 1. FC Union Berlin | 4 | 13 | 0.80 | 2.60 | 0.415 | 1.350 | 12-12 A vs VfB Stuttgart 1-2; 12-05 H vs Hamburg SV 1-2; 11-28 A vs Mainz 1-2; 11-21 H vs RB Leipzig 1-5; 11-08 A vs SC Freiburg 0-2 |
| Bundesliga | Bayer Leverkusen | 14 | 3 | 2.80 | 0.60 | 1.454 | 0.312 | 12-13 A vs Werder Bremen 3-0; 12-05 H vs Borussia Mönchengladbach 3-1; 11-29 A vs Borussia Dortmund 2-1; 11-21 H vs SC Paderborn 07 4-0; 11-08 A vs FC Cologne 2-1 |
| Bundesliga | Bayern Munich | 5 | 5 | 1.00 | 1.00 | 0.519 | 0.519 | 12-13 A vs TSG Hoffenheim 1-3; 12-04 H vs SC Paderborn 07 1-0; 11-28 A vs Hamburg SV 0-0; 11-20 H vs FC Cologne 1-1; 11-07 A vs Mainz 2-1 |
| Bundesliga | Borussia Dortmund | 9 | 5 | 1.80 | 1.00 | 0.935 | 0.519 | 12-12 H vs FC Augsburg 4-2; 12-06 A vs Schalke 04 1-0; 11-29 H vs Bayer Leverkusen 1-2; 11-21 A vs Borussia Mönchengladbach 1-0; 11-07 H vs SV Elversberg 2-1 |
| Bundesliga | Borussia Mönchengladbach | 7 | 12 | 1.40 | 2.40 | 0.727 | 1.246 | 12-12 H vs Eintracht Frankfurt 2-2; 12-05 A vs Bayer Leverkusen 1-3; 11-27 A vs Werder Bremen 3-3; 11-21 H vs Borussia Dortmund 0-1; 11-06 A vs Hamburg SV 1-3 |
| Bundesliga | Eintracht Frankfurt | 9 | 7 | 1.80 | 1.40 | 0.935 | 0.727 | 12-12 A vs Borussia Mönchengladbach 2-2; 12-05 H vs Werder Bremen 2-1; 11-28 A vs VfB Stuttgart 2-2; 11-21 H vs TSG Hoffenheim 1-0; 11-07 A vs SC Paderborn 07 2-2 |
| Bundesliga | FC Augsburg | 13 | 10 | 2.60 | 2.00 | 1.350 | 1.038 | 12-12 A vs Borussia Dortmund 2-4; 12-05 H vs FC Cologne 2-0; 11-29 A vs TSG Hoffenheim 4-0; 11-22 H vs Mainz 3-1; 11-07 A vs RB Leipzig 2-5 |
| Bundesliga | FC Cologne | 11 | 6 | 2.20 | 1.20 | 1.142 | 0.623 | 12-12 H vs RB Leipzig 4-1; 12-05 A vs FC Augsburg 0-2; 11-28 H vs SV Elversberg 5-0; 11-20 A vs Bayern Munich 1-1; 11-08 H vs Bayer Leverkusen 1-2 |
| Bundesliga | Hamburg SV | 6 | 9 | 1.20 | 1.80 | 0.623 | 0.935 | 12-11 H vs Schalke 04 1-3; 12-05 A vs 1. FC Union Berlin 2-1; 11-28 H vs Bayern Munich 0-0; 11-22 A vs Werder Bremen 0-4; 11-06 H vs Borussia Mönchengladbach 3-1 |
| Bundesliga | Mainz | 8 | 11 | 1.60 | 2.20 | 0.831 | 1.142 | 12-13 H vs SC Freiburg 1-4; 12-05 A vs RB Leipzig 3-1; 11-28 H vs 1. FC Union Berlin 2-1; 11-22 A vs FC Augsburg 1-3; 11-07 H vs Bayern Munich 1-2 |
| Bundesliga | RB Leipzig | 14 | 12 | 2.80 | 2.40 | 1.454 | 1.246 | 12-12 A vs FC Cologne 1-4; 12-05 H vs Mainz 1-3; 11-29 A vs SC Freiburg 2-2; 11-21 A vs 1. FC Union Berlin 5-1; 11-07 H vs FC Augsburg 5-2 |
| Bundesliga | SC Freiburg | 10 | 4 | 2.00 | 0.80 | 1.038 | 0.415 | 12-13 A vs Mainz 4-1; 12-05 H vs TSG Hoffenheim 1-1; 11-29 H vs RB Leipzig 2-2; 11-21 A vs SV Elversberg 1-0; 11-08 H vs 1. FC Union Berlin 2-0 |
| Bundesliga | SC Paderborn 07 | 11 | 12 | 2.20 | 2.40 | 1.142 | 1.246 | 12-12 H vs SV Elversberg 1-4; 12-04 A vs Bayern Munich 0-1; 11-28 H vs Schalke 04 8-1; 11-21 A vs Bayer Leverkusen 0-4; 11-07 H vs Eintracht Frankfurt 2-2 |
| Bundesliga | SV Elversberg | 10 | 11 | 2.00 | 2.20 | 1.038 | 1.142 | 12-12 A vs SC Paderborn 07 4-1; 12-06 H vs VfB Stuttgart 5-2; 11-28 A vs FC Cologne 0-5; 11-21 H vs SC Freiburg 0-1; 11-07 A vs Borussia Dortmund 1-2 |
| Bundesliga | Schalke 04 | 5 | 12 | 1.00 | 2.40 | 0.519 | 1.246 | 12-11 A vs Hamburg SV 3-1; 12-06 H vs Borussia Dortmund 0-1; 11-28 A vs SC Paderborn 07 1-8; 11-21 H vs VfB Stuttgart 0-0; 11-08 A vs TSG Hoffenheim 1-2 |
| Bundesliga | TSG Hoffenheim | 6 | 8 | 1.20 | 1.60 | 0.623 | 0.831 | 12-13 H vs Bayern Munich 3-1; 12-05 A vs SC Freiburg 1-1; 11-29 H vs FC Augsburg 0-4; 11-21 A vs Eintracht Frankfurt 0-1; 11-08 H vs Schalke 04 2-1 |
| Bundesliga | VfB Stuttgart | 7 | 8 | 1.40 | 1.60 | 0.727 | 0.831 | 12-12 H vs 1. FC Union Berlin 2-1; 12-06 A vs SV Elversberg 2-5; 11-28 H vs Eintracht Frankfurt 2-2; 11-21 A vs Schalke 04 0-0; 11-07 H vs Werder Bremen 1-0 |
| Bundesliga | Werder Bremen | 8 | 9 | 1.60 | 1.80 | 0.831 | 0.935 | 12-13 H vs Bayer Leverkusen 0-3; 12-05 A vs Eintracht Frankfurt 1-2; 11-27 H vs Borussia Mönchengladbach 3-3; 11-22 H vs Hamburg SV 4-0; 11-07 A vs VfB Stuttgart 0-1 |
| Greek Super League | AEK Athens | 10 | 5 | 2.00 | 1.00 | 1.400 | 0.700 | 12-13 H vs Volos NFC 4-0; 11-29 H vs PAOK 3-2; 11-21 A vs Kalamata 1-0; 11-08 H vs Levadiakos 2-1; 11-01 A vs Panathinaikos 0-2 |
| Greek Super League | Aris | 6 | 5 | 1.20 | 1.00 | 0.840 | 0.700 | 12-12 A vs Iraklis 2-1; 12-06 A vs Panathinaikos 0-2; 11-29 H vs Olympiacos 0-2; 11-23 A vs Asteras Tripoli 1-0; 11-07 H vs Panetolikos 3-0 |
| Greek Super League | Asteras Tripoli | 3 | 7 | 0.60 | 1.40 | 0.420 | 0.980 | 12-12 A vs Levadiakos 1-1; 12-06 H vs Kifisia 1-4; 11-28 A vs Volos NFC 0-0; 11-23 H vs Aris 0-1; 11-08 H vs Kalamata 1-1 |
| Greek Super League | Atromitos | 3 | 9 | 0.60 | 1.80 | 0.420 | 1.260 | 12-13 H vs Olympiacos 1-2; 12-07 A vs Panetolikos 1-2; 11-29 H vs Panathinaikos 0-4; 11-22 A vs Levadiakos 1-1; 11-08 A vs OFI Crete 0-0 |
| Greek Super League | Iraklis | 7 | 12 | 1.40 | 2.40 | 0.980 | 1.680 | 12-12 H vs Aris 1-2; 12-06 A vs OFI Crete 0-2; 11-28 H vs Panetolikos 3-0; 11-22 A vs Olympiacos 2-6; 11-08 H vs Panathinaikos 1-2 |
| Greek Super League | Kalamata | 8 | 6 | 1.60 | 1.20 | 1.120 | 0.840 | 12-12 H vs Panetolikos 2-1; 12-06 H vs Levadiakos 3-1; 11-28 A vs Kifisia 2-2; 11-21 H vs AEK Athens 0-1; 11-08 A vs Asteras Tripoli 1-1 |
| Greek Super League | Kifisia | 11 | 10 | 2.20 | 2.00 | 1.540 | 1.400 | 12-14 H vs OFI Crete 2-2; 12-06 A vs Asteras Tripoli 4-1; 11-28 H vs Kalamata 2-2; 11-22 A vs PAOK 0-4; 11-07 A vs Volos NFC 3-1 |
| Greek Super League | Levadiakos | 4 | 8 | 0.80 | 1.60 | 0.560 | 1.120 | 12-12 H vs Asteras Tripoli 1-1; 12-06 A vs Kalamata 1-3; 11-29 A vs OFI Crete 0-1; 11-22 H vs Atromitos 1-1; 11-08 A vs AEK Athens 1-2 |
| Greek Super League | OFI Crete | 5 | 4 | 1.00 | 0.80 | 0.700 | 0.560 | 12-14 A vs Kifisia 2-2; 12-06 H vs Iraklis 2-0; 11-29 H vs Levadiakos 1-0; 11-22 A vs Panathinaikos 0-2; 11-08 H vs Atromitos 0-0 |
| Greek Super League | Olympiacos | 14 | 6 | 2.80 | 1.20 | 1.960 | 0.840 | 12-13 A vs Atromitos 2-1; 11-29 A vs Aris 2-0; 11-22 H vs Iraklis 6-2; 11-08 H vs PAOK 1-1; 10-31 A vs Kifisia 3-2 |
| Greek Super League | PAOK | 10 | 6 | 2.00 | 1.20 | 1.400 | 0.840 | 12-13 H vs Panathinaikos 1-2; 12-06 H vs Volos NFC 2-0; 11-29 A vs AEK Athens 2-3; 11-22 H vs Kifisia 4-0; 11-08 A vs Olympiacos 1-1 |
| Greek Super League | Panathinaikos | 12 | 2 | 2.40 | 0.40 | 1.680 | 0.280 | 12-13 A vs PAOK 2-1; 12-06 H vs Aris 2-0; 11-29 A vs Atromitos 4-0; 11-22 H vs OFI Crete 2-0; 11-08 A vs Iraklis 2-1 |
| Greek Super League | Panetolikos | 4 | 9 | 0.80 | 1.80 | 0.560 | 1.260 | 12-12 A vs Kalamata 1-2; 12-07 H vs Atromitos 2-1; 11-28 A vs Iraklis 0-3; 11-22 H vs Volos NFC 1-0; 11-07 A vs Aris 0-3 |
| Greek Super League | Volos NFC | 1 | 10 | 0.20 | 2.00 | 0.140 | 1.400 | 12-13 A vs AEK Athens 0-4; 12-06 A vs PAOK 0-2; 11-28 H vs Asteras Tripoli 0-0; 11-22 A vs Panetolikos 0-1; 11-07 H vs Kifisia 1-3 |
| Serie A | AC Milan | 10 | 3 | 2.00 | 0.60 | 1.397 | 0.419 | 12-13 A vs Napoli 1-1; 12-06 H vs Parma 1-0; 11-30 A vs Cagliari 1-0; 11-22 H vs Frosinone 5-1; 11-08 A vs Genoa 2-1 |
| Serie A | AS Roma | 13 | 4 | 2.60 | 0.80 | 1.816 | 0.559 | 12-13 A vs Lazio 1-2; 12-04 A vs Bologna 0-1; 11-29 H vs Monza 4-0; 11-21 A vs Parma 5-1; 11-07 H vs Sassuolo 3-0 |
| Serie A | Atalanta | 12 | 7 | 2.40 | 1.40 | 1.676 | 0.978 | 12-14 H vs Genoa 3-0; 12-06 A vs Lazio 2-2; 11-30 A vs Lecce 2-1; 11-22 H vs Internazionale 4-4; 11-08 A vs Monza 1-0 |
| Serie A | Bologna | 5 | 4 | 1.00 | 0.80 | 0.698 | 0.559 | 12-12 A vs Como 1-2; 12-04 H vs AS Roma 1-0; 11-27 A vs Venezia 0-0; 11-22 H vs Udinese 1-1; 11-07 A vs Parma 2-1 |
| Serie A | Cagliari | 2 | 6 | 0.40 | 1.20 | 0.279 | 0.838 | 12-12 H vs Venezia 0-0; 12-07 A vs Fiorentina 1-3; 11-30 H vs AC Milan 0-1; 11-21 A vs Como 0-2; 11-07 H vs Frosinone 1-0 |
| Serie A | Como | 7 | 5 | 1.40 | 1.00 | 0.978 | 0.698 | 12-12 H vs Bologna 2-1; 12-05 A vs Monza 0-2; 11-29 H vs Juventus 3-0; 11-21 H vs Cagliari 2-0; 11-08 A vs Internazionale 0-2 |
| Serie A | Fiorentina | 5 | 8 | 1.00 | 1.60 | 0.698 | 1.117 | 12-13 A vs Parma 0-1; 12-07 H vs Cagliari 3-1; 11-29 A vs Udinese 0-1; 11-23 A vs Monza 0-3; 11-08 H vs Juventus 2-2 |
| Serie A | Frosinone | 11 | 12 | 2.20 | 2.40 | 1.537 | 1.676 | 12-11 A vs Udinese 3-2; 12-05 H vs Internazionale 4-4; 11-28 H vs Parma 3-0; 11-22 A vs AC Milan 1-5; 11-07 A vs Cagliari 0-1 |
| Serie A | Genoa | 5 | 11 | 1.00 | 2.20 | 0.698 | 1.537 | 12-14 A vs Atalanta 0-3; 12-06 H vs Torino 2-2; 11-28 A vs Internazionale 0-4; 11-22 A vs Sassuolo 2-0; 11-08 H vs AC Milan 1-2 |
| Serie A | Internazionale | 17 | 11 | 3.40 | 2.20 | 2.375 | 1.537 | 12-13 H vs Torino 3-3; 12-05 A vs Frosinone 4-4; 11-28 H vs Genoa 4-0; 11-22 A vs Atalanta 4-4; 11-08 H vs Como 2-0 |
| Serie A | Juventus | 11 | 7 | 2.20 | 1.40 | 1.537 | 0.978 | 12-14 H vs Monza 1-2; 12-06 H vs Udinese 4-0; 11-29 A vs Como 0-3; 11-22 H vs Venezia 4-0; 11-08 A vs Fiorentina 2-2 |
| Serie A | Lazio | 10 | 5 | 2.00 | 1.00 | 1.397 | 0.698 | 12-13 H vs AS Roma 2-1; 12-06 H vs Atalanta 2-2; 11-28 A vs Torino 2-1; 11-21 H vs Lecce 3-0; 11-08 A vs Napoli 1-1 |
| Serie A | Lecce | 3 | 7 | 0.60 | 1.40 | 0.419 | 0.978 | 12-12 H vs Sassuolo 0-1; 12-05 A vs Napoli 1-0; 11-30 H vs Atalanta 1-2; 11-21 A vs Lazio 0-3; 11-07 A vs Torino 1-1 |
| Serie A | Monza | 7 | 6 | 1.40 | 1.20 | 0.978 | 0.838 | 12-14 A vs Juventus 2-1; 12-05 H vs Como 2-0; 11-29 A vs AS Roma 0-4; 11-23 H vs Fiorentina 3-0; 11-08 H vs Atalanta 0-1 |
| Serie A | Napoli | 3 | 3 | 0.60 | 0.60 | 0.419 | 0.419 | 12-13 H vs AC Milan 1-1; 12-05 H vs Lecce 0-1; 11-29 A vs Sassuolo 0-0; 11-21 H vs Torino 1-0; 11-08 H vs Lazio 1-1 |
| Serie A | Parma | 3 | 11 | 0.60 | 2.20 | 0.419 | 1.537 | 12-13 H vs Fiorentina 1-0; 12-06 A vs AC Milan 0-1; 11-28 A vs Frosinone 0-3; 11-21 H vs AS Roma 1-5; 11-07 H vs Bologna 1-2 |
| Serie A | Sassuolo | 2 | 7 | 0.40 | 1.40 | 0.279 | 0.978 | 12-12 A vs Lecce 1-0; 12-07 A vs Venezia 1-2; 11-29 H vs Napoli 0-0; 11-22 H vs Genoa 0-2; 11-07 A vs AS Roma 0-3 |
| Serie A | Torino | 7 | 9 | 1.40 | 1.80 | 0.978 | 1.257 | 12-13 A vs Internazionale 3-3; 12-06 A vs Genoa 2-2; 11-28 H vs Lazio 1-2; 11-21 A vs Napoli 0-1; 11-07 H vs Lecce 1-1 |
| Serie A | Udinese | 5 | 10 | 1.00 | 2.00 | 0.698 | 1.397 | 12-11 H vs Frosinone 2-3; 12-06 A vs Juventus 0-4; 11-29 H vs Fiorentina 1-0; 11-22 A vs Bologna 1-1; 11-06 A vs Venezia 1-2 |
| Serie A | Venezia | 4 | 6 | 0.80 | 1.20 | 0.559 | 0.838 | 12-12 A vs Cagliari 0-0; 12-07 H vs Sassuolo 2-1; 11-27 H vs Bologna 0-0; 11-22 A vs Juventus 0-4; 11-06 H vs Udinese 2-1 |
| Eredivisie | ADO Den Haag | 6 | 9 | 1.20 | 1.80 | 0.809 | 1.214 | 12-13 A vs Willem II 0-0; 11-29 H vs FC Utrecht 3-4; 11-22 A vs Ajax Amsterdam 0-3; 11-07 H vs Sparta Rotterdam 3-1; 11-01 A vs PEC Zwolle 0-1 |
| Eredivisie | AZ Alkmaar | 11 | 8 | 2.20 | 1.60 | 1.484 | 1.079 | 12-13 H vs NEC Nijmegen 0-1; 12-05 H vs PSV Eindhoven 1-2; 11-29 A vs PEC Zwolle 1-1; 11-22 A vs Sparta Rotterdam 5-1; 11-08 H vs FC Groningen 4-3 |
| Eredivisie | Ajax Amsterdam | 12 | 4 | 2.40 | 0.80 | 1.619 | 0.540 | 12-13 H vs SC Cambuur 2-1; 12-06 H vs FC Utrecht 4-0; 11-29 A vs Feyenoord Rotterdam 1-1; 11-22 H vs ADO Den Haag 3-0; 11-08 A vs FC Twente 2-2 |
| Eredivisie | Excelsior | 6 | 12 | 1.20 | 2.40 | 0.809 | 1.619 | 12-12 A vs PEC Zwolle 2-0; 11-28 H vs Telstar 1-0; 11-21 A vs Feyenoord Rotterdam 3-2; 11-07 H vs Go Ahead Eagles 0-1; 11-01 H vs FC Twente 0-9 |
| Eredivisie | FC Groningen | 12 | 14 | 2.40 | 2.80 | 1.619 | 1.888 | 12-13 H vs Feyenoord Rotterdam 6-5; 12-04 A vs Telstar 1-1; 11-27 H vs Willem II 1-1; 11-21 H vs Heerenveen 1-3; 11-08 A vs AZ Alkmaar 3-4 |
| Eredivisie | FC Twente | 16 | 6 | 3.20 | 1.20 | 2.158 | 0.809 | 12-06 A vs Go Ahead Eagles 2-3; 11-29 A vs NEC Nijmegen 1-0; 11-22 H vs Willem II 2-1; 11-08 H vs Ajax Amsterdam 2-2; 11-01 A vs Excelsior 9-0 |
| Eredivisie | FC Utrecht | 9 | 13 | 1.80 | 2.60 | 1.214 | 1.753 | 12-12 H vs Fortuna Sittard 1-0; 12-06 A vs Ajax Amsterdam 0-4; 11-29 A vs ADO Den Haag 4-3; 11-21 H vs SC Cambuur 2-3; 11-08 H vs NEC Nijmegen 2-3 |
| Eredivisie | Feyenoord Rotterdam | 11 | 16 | 2.20 | 3.20 | 1.484 | 2.158 | 12-13 A vs FC Groningen 5-6; 12-05 A vs Willem II 0-1; 11-29 H vs Ajax Amsterdam 1-1; 11-21 H vs Excelsior 2-3; 11-08 A vs Heerenveen 3-5 |
| Eredivisie | Fortuna Sittard | 4 | 5 | 0.80 | 1.00 | 0.540 | 0.674 | 12-12 A vs FC Utrecht 0-1; 12-05 H vs PEC Zwolle 0-0; 11-29 H vs Heerenveen 1-2; 11-22 A vs Go Ahead Eagles 1-0; 11-07 H vs Telstar 2-2 |
| Eredivisie | Go Ahead Eagles | 4 | 10 | 0.80 | 2.00 | 0.540 | 1.349 | 12-12 A vs Heerenveen 0-3; 12-06 H vs FC Twente 3-2; 11-28 A vs PSV Eindhoven 0-4; 11-22 H vs Fortuna Sittard 0-1; 11-07 A vs Excelsior 1-0 |
| Eredivisie | Heerenveen | 15 | 6 | 3.00 | 1.20 | 2.023 | 0.809 | 12-12 H vs Go Ahead Eagles 3-0; 12-06 H vs SC Cambuur 2-1; 11-29 A vs Fortuna Sittard 2-1; 11-21 A vs FC Groningen 3-1; 11-08 H vs Feyenoord Rotterdam 5-3 |
| Eredivisie | NEC Nijmegen | 8 | 7 | 1.60 | 1.40 | 1.079 | 0.944 | 12-13 A vs AZ Alkmaar 1-0; 12-05 A vs Sparta Rotterdam 3-0; 11-29 H vs FC Twente 0-1; 11-21 H vs PSV Eindhoven 1-4; 11-08 A vs FC Utrecht 3-2 |
| Eredivisie | PEC Zwolle | 5 | 5 | 1.00 | 1.00 | 0.674 | 0.674 | 12-12 H vs Excelsior 0-2; 12-05 A vs Fortuna Sittard 0-0; 11-29 H vs AZ Alkmaar 1-1; 11-21 A vs Telstar 3-1; 11-06 A vs Willem II 1-1 |
| Eredivisie | PSV Eindhoven | 19 | 5 | 3.80 | 1.00 | 2.563 | 0.674 | 12-13 H vs Telstar 4-1; 12-05 A vs AZ Alkmaar 2-1; 11-28 H vs Go Ahead Eagles 4-0; 11-21 A vs NEC Nijmegen 4-1; 11-08 A vs SC Cambuur 5-2 |
| Eredivisie | SC Cambuur | 9 | 13 | 1.80 | 2.60 | 1.214 | 1.753 | 12-13 A vs Ajax Amsterdam 1-2; 12-06 A vs Heerenveen 1-2; 11-28 H vs Sparta Rotterdam 2-2; 11-21 A vs FC Utrecht 3-2; 11-08 H vs PSV Eindhoven 2-5 |
| Eredivisie | Sparta Rotterdam | 7 | 15 | 1.40 | 3.00 | 0.944 | 2.023 | 12-05 H vs NEC Nijmegen 0-3; 11-28 A vs SC Cambuur 2-2; 11-22 H vs AZ Alkmaar 1-5; 11-07 A vs ADO Den Haag 1-3; 11-01 A vs FC Groningen 3-2 |
| Eredivisie | Telstar | 5 | 11 | 1.00 | 2.20 | 0.674 | 1.484 | 12-13 A vs PSV Eindhoven 1-4; 12-04 H vs FC Groningen 1-1; 11-28 A vs Excelsior 0-1; 11-21 H vs PEC Zwolle 1-3; 11-07 A vs Fortuna Sittard 2-2 |
| Eredivisie | Willem II | 4 | 4 | 0.80 | 0.80 | 0.540 | 0.540 | 12-13 H vs ADO Den Haag 0-0; 12-05 H vs Feyenoord Rotterdam 1-0; 11-27 A vs FC Groningen 1-1; 11-22 A vs FC Twente 1-2; 11-06 H vs PEC Zwolle 1-1 |
| Portuguese Primeira Liga | Alverca | 8 | 7 | 1.60 | 1.40 | 0.941 | 0.824 | 12-13 A vs Vitória de Guimaraes 1-2; 12-07 H vs Moreirense 4-2; 11-28 A vs Académico de Viseu 2-1; 11-07 H vs Casa Pia 1-1; 11-02 A vs Benfica 0-1 |
| Portuguese Primeira Liga | Arouca | 4 | 5 | 0.80 | 1.00 | 0.471 | 0.588 | 12-11 A vs Académico de Viseu 1-1; 12-05 A vs Braga 2-3; 11-28 H vs Rio Ave 0-0; 11-06 A vs FC Famalicao 0-1; 11-01 H vs C.D. Nacional 1-0 |
| Portuguese Primeira Liga | C.D. Nacional | 4 | 6 | 0.80 | 1.20 | 0.471 | 0.706 | 12-13 A vs Casa Pia 1-0; 12-05 H vs Benfica 0-4; 11-27 A vs Maritimo 2-1; 11-08 H vs Académico de Viseu 1-0; 11-01 A vs Arouca 0-1 |
| Portuguese Primeira Liga | Casa Pia | 4 | 7 | 0.80 | 1.40 | 0.471 | 0.824 | 12-13 H vs C.D. Nacional 0-1; 12-06 A vs Rio Ave 2-2; 11-30 H vs Braga 1-1; 11-07 A vs Alverca 1-1; 10-30 H vs Sporting CP 0-2 |
| Portuguese Primeira Liga | Estrela | 7 | 9 | 1.40 | 1.80 | 0.824 | 1.059 | 12-13 A vs FC Porto 2-3; 12-06 H vs Gil Vicente 1-0; 11-28 A vs Vitória de Guimaraes 1-1; 11-08 H vs Benfica 2-3; 10-31 A vs Moreirense 1-2 |
| Portuguese Primeira Liga | Gil Vicente | 6 | 7 | 1.20 | 1.40 | 0.706 | 0.824 | 12-12 H vs Sporting CP 0-4; 12-06 A vs Estrela 0-1; 11-29 H vs Estoril 4-1; 11-08 A vs Santa Clara 2-1; 11-02 H vs Vitória de Guimaraes 0-0 |
| Portuguese Primeira Liga | Maritimo | 4 | 14 | 0.80 | 2.80 | 0.471 | 1.647 | 12-12 H vs Rio Ave 1-2; 12-04 A vs Sporting CP 2-3; 11-27 H vs C.D. Nacional 1-2; 11-01 H vs Santa Clara 0-2; 10-23 A vs Vitória de Guimaraes 0-5 |
| Portuguese Primeira Liga | Moreirense | 6 | 10 | 1.20 | 2.00 | 0.706 | 1.176 | 12-13 H vs FC Famalicao 2-2; 12-07 A vs Alverca 2-4; 11-28 H vs Santa Clara 0-2; 11-07 A vs Sporting CP 0-1; 10-31 H vs Estrela 2-1 |
| Portuguese Primeira Liga | Santa Clara | 7 | 6 | 1.40 | 1.20 | 0.824 | 0.706 | 12-12 A vs Estoril 0-2; 12-05 H vs FC Porto 2-2; 11-28 A vs Moreirense 2-0; 11-08 H vs Gil Vicente 1-2; 11-01 A vs Maritimo 2-0 |
| Portuguese Primeira Liga | Vitória de Guimaraes | 4 | 4 | 0.80 | 0.80 | 0.471 | 0.471 | 12-13 H vs Alverca 2-1; 12-06 A vs Estoril 0-0; 11-28 H vs Estrela 1-1; 11-08 H vs FC Porto 1-2; 11-02 A vs Gil Vicente 0-0 |
| Turkish Super Lig | Alanyaspor | 4 | 9 | 0.80 | 1.80 | 0.516 | 1.161 | 12-12 H vs Samsunspor 1-2; 12-05 A vs Amed SFK 1-1; 11-27 H vs Konyaspor 1-2; 11-22 A vs Kasimpasa 1-2; 11-08 H vs Trabzonspor 0-2 |
| Turkish Super Lig | Amed SFK | 10 | 8 | 2.00 | 1.60 | 1.290 | 1.032 | 12-11 A vs Çorum FK 4-0; 12-05 H vs Alanyaspor 1-1; 11-28 A vs Gaziantep FK 2-1; 11-21 H vs Caykur Rizespor 0-2; 11-07 A vs Galatasaray 3-4 |
| Turkish Super Lig | Besiktas | 17 | 6 | 3.40 | 1.20 | 2.194 | 0.774 | 12-14 A vs Gaziantep FK 3-1; 12-06 H vs Samsunspor 6-2; 11-30 H vs Galatasaray 1-1; 11-22 A vs Konyaspor 4-2; 11-08 H vs Genclerbirligi 3-0 |
| Turkish Super Lig | Caykur Rizespor | 11 | 6 | 2.20 | 1.20 | 1.419 | 0.774 | 12-13 H vs Istanbul Basaksehir 2-0; 12-04 A vs Galatasaray 2-3; 11-27 H vs Kasimpasa 3-2; 11-21 A vs Amed SFK 2-0; 11-08 H vs Erzurum BB 2-1 |
| Turkish Super Lig | Erzurum BB | 3 | 9 | 0.60 | 1.80 | 0.387 | 1.161 | 12-12 H vs Kasimpasa 0-1; 12-06 H vs Kocaelispor 2-2; 11-29 A vs Fenerbahce 0-3; 11-22 H vs Goztepe 0-1; 11-08 A vs Caykur Rizespor 1-2 |
| Turkish Super Lig | Eyupspor | 1 | 12 | 0.20 | 2.40 | 0.129 | 1.548 | 12-12 H vs Galatasaray 0-4; 12-06 A vs Genclerbirligi 0-0; 11-29 H vs Istanbul Basaksehir 1-5; 11-22 A vs Trabzonspor 0-1; 11-07 H vs Kocaelispor 0-2 |
| Turkish Super Lig | Fenerbahce | 15 | 5 | 3.00 | 1.00 | 1.935 | 0.645 | 12-13 H vs Trabzonspor 3-1; 12-05 A vs Istanbul Basaksehir 2-2; 11-29 H vs Erzurum BB 3-0; 11-21 A vs Kocaelispor 2-2; 11-08 A vs Çorum FK 5-0 |
| Turkish Super Lig | Galatasaray | 14 | 7 | 2.80 | 1.40 | 1.806 | 0.903 | 12-12 A vs Eyupspor 4-0; 12-04 H vs Caykur Rizespor 3-2; 11-30 A vs Besiktas 1-1; 11-21 H vs Samsunspor 2-1; 11-07 H vs Amed SFK 4-3 |
| Turkish Super Lig | Gaziantep FK | 2 | 10 | 0.40 | 2.00 | 0.258 | 1.290 | 12-14 H vs Besiktas 1-3; 12-05 A vs Konyaspor 0-2; 11-28 H vs Amed SFK 1-2; 11-21 A vs Genclerbirligi 0-1; 11-06 H vs Kasimpasa 0-2 |
| Turkish Super Lig | Genclerbirligi | 3 | 8 | 0.60 | 1.60 | 0.387 | 1.032 | 12-13 A vs Kocaelispor 1-2; 12-06 H vs Eyupspor 0-0; 11-28 A vs Samsunspor 1-3; 11-21 H vs Gaziantep FK 1-0; 11-08 A vs Besiktas 0-3 |
| Turkish Super Lig | Goztepe | 6 | 5 | 1.20 | 1.00 | 0.774 | 0.645 | 12-13 H vs Konyaspor 3-1; 12-07 A vs Kasimpasa 1-1; 11-30 H vs Trabzonspor 0-1; 11-22 A vs Erzurum BB 1-0; 11-07 H vs Istanbul Basaksehir 1-2 |
| Turkish Super Lig | Istanbul Basaksehir | 13 | 8 | 2.60 | 1.60 | 1.677 | 1.032 | 12-13 A vs Caykur Rizespor 0-2; 12-05 H vs Fenerbahce 2-2; 11-29 A vs Eyupspor 5-1; 11-23 H vs Çorum FK 4-2; 11-07 A vs Goztepe 2-1 |
| Turkish Super Lig | Kasimpasa | 8 | 5 | 1.60 | 1.00 | 1.032 | 0.645 | 12-12 A vs Erzurum BB 1-0; 12-07 H vs Goztepe 1-1; 11-27 A vs Caykur Rizespor 2-3; 11-22 H vs Alanyaspor 2-1; 11-06 A vs Gaziantep FK 2-0 |
| Turkish Super Lig | Konyaspor | 7 | 9 | 1.40 | 1.80 | 0.903 | 1.161 | 12-13 A vs Goztepe 1-3; 12-05 H vs Gaziantep FK 2-0; 11-27 A vs Alanyaspor 2-1; 11-22 H vs Besiktas 2-4; 11-07 A vs Samsunspor 0-1 |
| Turkish Super Lig | Samsunspor | 9 | 10 | 1.80 | 2.00 | 1.161 | 1.290 | 12-12 A vs Alanyaspor 2-1; 12-06 A vs Besiktas 2-6; 11-28 H vs Genclerbirligi 3-1; 11-21 A vs Galatasaray 1-2; 11-07 H vs Konyaspor 1-0 |
| Turkish Super Lig | Çorum FK | 2 | 17 | 0.40 | 3.40 | 0.258 | 2.194 | 12-11 H vs Amed SFK 0-4; 12-06 A vs Trabzonspor 0-3; 11-29 H vs Kocaelispor 0-1; 11-23 A vs Istanbul Basaksehir 2-4; 11-08 H vs Fenerbahce 0-5 |
| MLS | New England Revolution | 8 | 3 | 1.60 | 0.60 | 1.159 | 0.434 | 12-12 H vs Charlotte FC 2-0; 12-06 H vs Columbus Crew 2-1; 12-03 H vs Philadelphia Union 2-1; 11-28 A vs Philadelphia Union 0-1; 11-21 H vs Philadelphia Union 2-0 |
| MLS | Vancouver Whitecaps | 11 | 2 | 2.20 | 0.40 | 1.593 | 0.290 | 12-13 H vs St. Louis CITY SC 2-0; 12-06 H vs San Jose Earthquakes 4-2; 11-28 A vs Real Salt Lake 1-0; 11-23 H vs Real Salt Lake 2-0; 11-07 A vs CF Montréal 2-0 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206, 20261212 | 9 | 19 | 8 | 3.000 | 2.111 | 0.889 | 1.500 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261129, 20261201, 20261202, 20261205, 20261206, 20261208, 20261209, 20261213, 20261216 | 14 | 20 | 15 | 2.500 | 1.429 | 1.071 | 1.250 |
| Danish Superliga | 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206, 20261207 | 18 | 28 | 22 | 2.778 | 1.556 | 1.222 | 1.389 |
| Premier League | 20261129, 20261201, 20261202, 20261203, 20261205, 20261206, 20261212, 20261213, 20261214 | 36 | 51 | 49 | 2.778 | 1.417 | 1.361 | 1.389 |
| LaLiga | 20261204, 20261205, 20261206, 20261207, 20261209, 20261211, 20261212, 20261213, 20261214 | 21 | 43 | 37 | 3.810 | 2.048 | 1.762 | 1.905 |
| Ligue 1 | 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213 | 27 | 39 | 37 | 2.815 | 1.444 | 1.370 | 1.407 |
| Bundesliga | 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261211, 20261212, 20261213 | 27 | 57 | 47 | 3.852 | 2.111 | 1.741 | 1.926 |
| Greek Super League | 20261123, 20261128, 20261129, 20261206, 20261207, 20261212, 20261213, 20261214, 20261216 | 21 | 33 | 27 | 2.857 | 1.571 | 1.286 | 1.429 |
| Serie A | 20261130, 20261204, 20261205, 20261206, 20261207, 20261211, 20261212, 20261213, 20261214 | 22 | 37 | 26 | 2.864 | 1.682 | 1.182 | 1.432 |
| Liga MX | 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206, 20261210, 20261213 | 11 | 17 | 15 | 2.909 | 1.545 | 1.364 | 1.455 |
| Eredivisie | 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206, 20261212, 20261213 | 29 | 48 | 38 | 2.966 | 1.655 | 1.310 | 1.483 |
| Portuguese Primeira Liga | 20261130, 20261204, 20261205, 20261206, 20261207, 20261211, 20261212, 20261213, 20261214 | 20 | 37 | 31 | 3.400 | 1.850 | 1.550 | 1.700 |
| Turkish Super Lig | 20261130, 20261204, 20261205, 20261206, 20261207, 20261211, 20261212, 20261213, 20261214 | 20 | 33 | 29 | 3.100 | 1.650 | 1.450 | 1.550 |
| MLS | 20261122, 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206, 20261212 | 21 | 39 | 19 | 2.762 | 1.857 | 0.905 | 1.381 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-18 al 2026-12-20: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 134 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 67 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
