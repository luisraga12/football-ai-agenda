# Tabla de probabilidades Poisson — Semana 3 (Football AI Agenda)

**Partidos:** 2026-12-04 al 2026-12-06, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-03. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-03.

## (a) Tabla de los 92 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Vie 4 dic | 11:00 | Turkish Super Lig | Galatasaray | Caykur Rizespor | 2.19 | 1.64 | 50.6% | 20.5% | 28.9% | 73.6% | 71.5% |
| Vie 4 dic | 13:00 | Eredivisie | Telstar | FC Groningen | 2.04 | 2.20 | 37.1% | 20.0% | 42.9% | 79.5% | 77.4% |
| Vie 4 dic | 13:30 | Bundesliga | Bayern Munich | SC Paderborn 07 | 1.64 | 1.00 | 52.1% | 24.6% | 23.2% | 49.2% | 51.0% |
| Vie 4 dic | 13:45 | Serie A | Bologna | AS Roma | 1.73 | 2.06 | 33.0% | 21.1% | 45.9% | 72.9% | 71.7% |
| Vie 4 dic | 13:45 | Ligue 1 | Toulouse | Paris Saint-Germain | 0.57 | 2.16 | 8.4% | 17.4% | 74.3% | 51.3% | 38.3% |
| Vie 4 dic | 14:00 | LaLiga | Alavés | Espanyol | 0.27 | 0.81 | 11.8% | 41.7% | 46.4% | 9.6% | 13.3% |
| Vie 4 dic | 14:15 | Portuguese Primeira Liga | Sporting CP | Maritimo | 3.59 | 0.46 | 91.8% | 6.1% | 2.1% | 76.9% | 36.1% |
| Sáb 5 dic | 04:30 | Turkish Super Lig | Konyaspor | Gaziantep FK | 1.45 | 0.55 | 59.3% | 26.7% | 13.9% | 32.1% | 32.1% |
| Sáb 5 dic | 06:30 | Premier League | Chelsea | Liverpool | 0.87 | 2.06 | 14.8% | 20.1% | 65.1% | 56.1% | 50.6% |
| Sáb 5 dic | 07:00 | LaLiga | Racing Santander | Deportivo | 1.96 | 0.96 | 60.6% | 21.5% | 18.0% | 55.8% | 53.0% |
| Sáb 5 dic | 07:00 | Turkish Super Lig | Amed SFK | Alanyaspor | 3.76 | 0.74 | 89.4% | 7.1% | 3.5% | 82.6% | 50.9% |
| Sáb 5 dic | 08:00 | Serie A | Monza | Como | 0.58 | 1.94 | 10.1% | 20.0% | 69.9% | 46.0% | 37.5% |
| Sáb 5 dic | 08:30 | Bundesliga | 1. FC Union Berlin | Hamburg SV | 1.05 | 0.80 | 40.7% | 31.9% | 27.4% | 28.4% | 35.9% |
| Sáb 5 dic | 08:30 | Bundesliga | Bayer Leverkusen | Borussia Mönchengladbach | 2.63 | 1.15 | 69.0% | 16.5% | 14.5% | 72.8% | 63.4% |
| Sáb 5 dic | 08:30 | Bundesliga | FC Augsburg | FC Cologne | 1.29 | 1.31 | 36.1% | 26.4% | 37.5% | 48.2% | 52.9% |
| Sáb 5 dic | 08:30 | Bundesliga | RB Leipzig | Mainz | 6.84 | 0.64 | 99.0% | 0.7% | 0.2% | 97.9% | 47.2% |
| Sáb 5 dic | 08:30 | Bundesliga | SC Freiburg | TSG Hoffenheim | 1.87 | 0.55 | 69.3% | 20.7% | 10.1% | 43.5% | 35.7% |
| Sáb 5 dic | 09:00 | Premier League | AFC Bournemouth | Hull City | 1.48 | 0.37 | 65.6% | 25.5% | 8.9% | 28.3% | 23.8% |
| Sáb 5 dic | 09:00 | Premier League | Aston Villa | Crystal Palace | 3.62 | 1.10 | 82.9% | 10.0% | 7.1% | 85.0% | 64.9% |
| Sáb 5 dic | 09:00 | Premier League | Leeds United | Ipswich Town | 2.47 | 0.57 | 79.1% | 14.3% | 6.6% | 58.7% | 40.0% |
| Sáb 5 dic | 09:00 | Premier League | Manchester United | Coventry City | 1.39 | 3.30 | 12.5% | 13.3% | 74.3% | 84.7% | 72.4% |
| Sáb 5 dic | 09:15 | LaLiga | Rayo Vallecano | Levante | 0.63 | 0.45 | 33.6% | 44.4% | 22.0% | 9.5% | 16.9% |
| Sáb 5 dic | 09:30 | Eredivisie | Willem II | Feyenoord Rotterdam | 0.77 | 3.02 | 6.4% | 11.5% | 82.1% | 73.0% | 51.0% |
| Sáb 5 dic | 09:30 | Portuguese Primeira Liga | C.D. Nacional | Benfica | 0.77 | 1.85 | 14.9% | 21.9% | 63.2% | 48.7% | 45.2% |
| Sáb 5 dic | 10:00 | Turkish Super Lig | Istanbul Basaksehir | Fenerbahce | 2.31 | 2.62 | 35.5% | 18.3% | 46.1% | 86.9% | 83.5% |
| Sáb 5 dic | 10:00 | Danish Superliga | AGF | Randers FC | 2.85 | 0.46 | 86.0% | 10.3% | 3.7% | 64.3% | 34.8% |
| Sáb 5 dic | 10:15 | Ligue 1 | Lille | AJ Auxerre | 1.35 | 0.42 | 60.5% | 28.1% | 11.3% | 26.0% | 25.2% |
| Sáb 5 dic | 11:00 | Serie A | Frosinone | Internazionale | 2.96 | 1.78 | 61.9% | 16.6% | 21.5% | 85.2% | 78.8% |
| Sáb 5 dic | 11:30 | Premier League | Nottingham Forest | Brighton & Hove Albion | 0.65 | 0.55 | 32.2% | 41.9% | 25.9% | 12.0% | 20.2% |
| Sáb 5 dic | 11:30 | LaLiga | Villarreal | Real Sociedad | 2.03 | 1.08 | 59.4% | 21.1% | 19.6% | 60.2% | 57.4% |
| Sáb 5 dic | 11:30 | Bundesliga | Eintracht Frankfurt | Werder Bremen | 1.40 | 1.31 | 39.2% | 25.7% | 35.1% | 51.1% | 55.1% |
| Sáb 5 dic | 11:45 | Eredivisie | Sparta Rotterdam | NEC Nijmegen | 1.40 | 1.87 | 28.9% | 22.5% | 48.6% | 63.3% | 63.6% |
| Sáb 5 dic | 12:00 | Portuguese Primeira Liga | Santa Clara | FC Porto | 0.60 | 1.36 | 16.4% | 28.1% | 55.5% | 31.2% | 33.4% |
| Sáb 5 dic | 13:00 | Eredivisie | AZ Alkmaar | PSV Eindhoven | 0.70 | 3.73 | 3.3% | 7.0% | 89.7% | 81.9% | 49.1% |
| Sáb 5 dic | 13:45 | Serie A | Napoli | Lecce | 3.00 | 0.31 | 90.0% | 8.0% | 2.0% | 64.3% | 25.5% |
| Sáb 5 dic | 13:45 | Ligue 1 | AS Monaco | Angers | 2.46 | 0.39 | 83.0% | 12.8% | 4.2% | 54.1% | 29.4% |
| Sáb 5 dic | 13:45 | Ligue 1 | Lens | Le Havre AC | 4.13 | 1.16 | 86.5% | 7.9% | 5.5% | 89.8% | 67.6% |
| Sáb 5 dic | 13:45 | Ligue 1 | Paris FC | Le Mans | 1.70 | 0.78 | 59.5% | 23.7% | 16.8% | 45.0% | 44.1% |
| Sáb 5 dic | 13:45 | Ligue 1 | Strasbourg | Lorient | 1.21 | 0.75 | 47.2% | 30.0% | 22.8% | 31.3% | 37.0% |
| Sáb 5 dic | 14:00 | Premier League | Brentford | Manchester City | 2.38 | 0.41 | 81.4% | 13.8% | 4.8% | 52.9% | 30.7% |
| Sáb 5 dic | 14:00 | LaLiga | Barcelona | Celta Vigo | 2.46 | 0.36 | 83.7% | 12.5% | 3.8% | 53.6% | 27.7% |
| Sáb 5 dic | 14:00 | Eredivisie | Fortuna Sittard | PEC Zwolle | 0.42 | 0.78 | 18.2% | 40.9% | 40.9% | 12.0% | 18.5% |
| Sáb 5 dic | 14:30 | Portuguese Primeira Liga | Braga | Arouca | 0.26 | 0.37 | 16.3% | 58.6% | 25.1% | 2.6% | 7.0% |
| Sáb 5 dic | 18:00 | Colombian Primera A | Atlético Bucaramanga | Millonarios | 0.44 | 1.22 | 13.5% | 30.7% | 55.7% | 23.3% | 25.3% |
| Sáb 5 dic | 18:00 | Colombian Primera A | Deportivo Cali | América de Cali | 0.99 | 1.17 | 30.7% | 29.3% | 40.1% | 36.7% | 43.3% |
| Sáb 5 dic | 18:30 | MLS | New England Revolution | Columbus Crew | 0.50 | 1.53 | 11.7% | 25.2% | 63.1% | 33.2% | 30.7% |
| Sáb 5 dic | 21:00 | Liga MX | Cruz Azul | Toluca | 1.58 | 2.04 | 30.1% | 21.3% | 48.6% | 70.1% | 69.1% |
| Dom 6 dic | 04:30 | Turkish Super Lig | Erzurum BB | Kocaelispor | 0.36 | 1.91 | 6.1% | 18.8% | 75.1% | 39.6% | 25.8% |
| Dom 6 dic | 05:15 | Eredivisie | Heerenveen | SC Cambuur | 2.44 | 2.64 | 37.5% | 18.1% | 44.4% | 88.3% | 84.8% |
| Dom 6 dic | 05:30 | Serie A | Genoa | Torino | 2.42 | 0.41 | 82.0% | 13.4% | 4.6% | 53.8% | 30.7% |
| Dom 6 dic | 07:00 | LaLiga | Osasuna | Elche | 0.55 | 1.08 | 18.5% | 33.1% | 48.4% | 22.4% | 27.9% |
| Dom 6 dic | 07:00 | Turkish Super Lig | Besiktas | Samsunspor | 2.89 | 1.09 | 74.2% | 14.4% | 11.4% | 75.9% | 62.7% |
| Dom 6 dic | 07:00 | Turkish Super Lig | Genclerbirligi | Eyupspor | 2.36 | 0.44 | 80.6% | 14.2% | 5.2% | 53.0% | 32.0% |
| Dom 6 dic | 07:00 | Danish Superliga | FC Midtjylland | Silkeborg IF | 3.17 | 0.69 | 85.1% | 10.0% | 5.0% | 74.1% | 47.8% |
| Dom 6 dic | 07:00 | Danish Superliga | FC Nordsjælland | Lyngby Boldklub | 4.75 | 1.41 | 88.1% | 6.7% | 5.2% | 94.5% | 75.0% |
| Dom 6 dic | 07:00 | Greek Super League | Kalamata | Levadiakos | 0.62 | 1.18 | 19.6% | 31.0% | 49.4% | 27.0% | 32.2% |
| Dom 6 dic | 07:30 | Eredivisie | Ajax Amsterdam | FC Utrecht | 2.20 | 0.98 | 65.1% | 19.3% | 15.6% | 61.5% | 55.5% |
| Dom 6 dic | 07:30 | Eredivisie | Go Ahead Eagles | FC Twente | 0.21 | 3.91 | 0.5% | 3.3% | 96.2% | 77.9% | 18.5% |
| Dom 6 dic | 08:00 | Premier League | Everton | Fulham | 1.11 | 0.92 | 39.9% | 30.4% | 29.7% | 33.2% | 40.3% |
| Dom 6 dic | 08:00 | Premier League | Newcastle United | Sunderland | 1.30 | 0.34 | 61.3% | 29.0% | 9.7% | 22.8% | 21.2% |
| Dom 6 dic | 08:00 | Serie A | Lazio | Atalanta | 5.38 | 0.88 | 95.7% | 2.9% | 1.4% | 94.9% | 58.3% |
| Dom 6 dic | 08:00 | Ligue 1 | Troyes | Lyon | 1.13 | 0.66 | 46.9% | 31.6% | 21.5% | 26.9% | 32.9% |
| Dom 6 dic | 08:00 | Greek Super League | Asteras Tripoli | Kifisia | 0.94 | 0.94 | 33.8% | 32.0% | 34.2% | 29.1% | 37.1% |
| Dom 6 dic | 08:30 | Bundesliga | Schalke 04 | Borussia Dortmund | 0.29 | 1.53 | 6.7% | 24.2% | 69.1% | 27.6% | 19.9% |
| Dom 6 dic | 09:00 | Danish Superliga | Brøndby IF | Odense Boldklub | 1.04 | 1.44 | 27.2% | 26.5% | 46.3% | 45.0% | 49.2% |
| Dom 6 dic | 09:15 | LaLiga | Athletic Club | Real Madrid | 0.65 | 2.34 | 8.5% | 16.1% | 75.4% | 57.4% | 43.0% |
| Dom 6 dic | 09:30 | Portuguese Primeira Liga | Estrela | Gil Vicente | 0.68 | 2.23 | 9.9% | 17.5% | 72.6% | 55.6% | 44.1% |
| Dom 6 dic | 09:30 | Portuguese Primeira Liga | Rio Ave | Casa Pia | 0.85 | 1.11 | 27.8% | 30.8% | 41.4% | 31.4% | 38.5% |
| Dom 6 dic | 09:30 | Greek Super League | Panathinaikos | Aris | 2.58 | 0.17 | 89.1% | 9.5% | 1.4% | 51.6% | 14.1% |
| Dom 6 dic | 09:45 | Eredivisie | ADO Den Haag | Excelsior | 1.82 | 1.07 | 54.9% | 23.0% | 22.1% | 55.0% | 54.9% |
| Dom 6 dic | 10:00 | Turkish Super Lig | Trabzonspor | Çorum FK | 3.13 | 0.41 | 89.5% | 8.0% | 2.5% | 68.7% | 32.1% |
| Dom 6 dic | 10:00 | Greek Super League | OFI Crete | Iraklis | 1.87 | 0.64 | 67.0% | 21.1% | 11.9% | 45.9% | 39.9% |
| Dom 6 dic | 10:15 | Ligue 1 | Stade Rennais | Brest | 0.49 | 2.13 | 7.1% | 17.1% | 75.8% | 48.6% | 33.9% |
| Dom 6 dic | 10:30 | Premier League | Tottenham Hotspur | Arsenal | 1.08 | 0.32 | 55.2% | 33.9% | 10.9% | 16.7% | 18.2% |
| Dom 6 dic | 10:30 | Bundesliga | SV Elversberg | VfB Stuttgart | 1.02 | 2.14 | 17.1% | 20.0% | 62.8% | 61.1% | 56.5% |
| Dom 6 dic | 11:00 | Serie A | Juventus | Udinese | 2.46 | 0.69 | 76.4% | 15.3% | 8.4% | 60.8% | 45.4% |
| Dom 6 dic | 11:00 | Danish Superliga | AC Horsens | F.C. København | 1.38 | 0.69 | 53.5% | 27.8% | 18.7% | 34.3% | 37.4% |
| Dom 6 dic | 11:00 | MLS | Charlotte FC | FC Cincinnati | 1.49 | 0.71 | 55.9% | 26.3% | 17.8% | 37.6% | 39.3% |
| Dom 6 dic | 11:30 | LaLiga | Getafe | Valencia | 0.35 | 1.20 | 10.8% | 31.1% | 58.1% | 20.5% | 20.7% |
| Dom 6 dic | 11:30 | Greek Super League | PAOK | Volos NFC | 3.12 | 0.17 | 93.2% | 5.9% | 0.9% | 63.8% | 14.6% |
| Dom 6 dic | 12:00 | Portuguese Primeira Liga | Estoril | Vitória de Guimaraes | 0.85 | 3.25 | 6.3% | 10.6% | 83.1% | 77.6% | 55.2% |
| Dom 6 dic | 13:45 | Serie A | AC Milan | Parma | 5.00 | 0.69 | 95.8% | 3.0% | 1.2% | 92.2% | 49.3% |
| Dom 6 dic | 13:45 | Ligue 1 | Marseille | Nice | 2.27 | 2.91 | 30.5% | 17.4% | 52.1% | 88.9% | 84.7% |
| Dom 6 dic | 14:00 | LaLiga | Atlético Madrid | Real Betis | 0.59 | 0.90 | 22.7% | 36.2% | 41.1% | 18.8% | 26.3% |
| Dom 6 dic | 14:30 | Portuguese Primeira Liga | FC Famalicao | Académico de Viseu | 1.54 | 2.38 | 24.3% | 19.4% | 56.4% | 74.9% | 71.2% |
| Dom 6 dic | 14:30 | MLS | FC Dallas | St. Louis CITY SC | 2.31 | 0.57 | 76.8% | 15.8% | 7.4% | 55.0% | 39.0% |
| Dom 6 dic | 16:00 | Argentine Liga Profesional de Fútbol | River Plate | Independiente | 1.37 | 0.35 | 63.2% | 27.6% | 9.2% | 24.6% | 21.8% |
| Dom 6 dic | 17:30 | MLS | Vancouver Whitecaps | San Jose Earthquakes | 4.16 | 0.47 | 94.6% | 4.0% | 1.3% | 84.1% | 37.1% |
| Dom 6 dic | 17:30 | Colombian Primera A | Independiente Medellín | Atlético Nacional | 0.99 | 0.65 | 42.4% | 34.1% | 23.5% | 22.7% | 30.1% |
| Dom 6 dic | 17:30 | Colombian Primera A | Once Caldas | Independiente Santa Fe | 0.44 | 0.91 | 17.3% | 37.3% | 45.4% | 15.6% | 21.5% |
| Dom 6 dic | 19:00 | Argentine Liga Profesional de Fútbol | Rosario Central | Boca Juniors | 0.47 | 0.81 | 19.8% | 39.5% | 40.6% | 13.7% | 20.7% |
| Dom 6 dic | 20:07 | Liga MX | Guadalajara | Monterrey | 1.39 | 0.88 | 49.0% | 27.4% | 23.6% | 39.5% | 43.8% |

Promedios de la tabla: xG local 1.75, xG visitante 1.21; P(1) media 47.1%, P(X) media 21.2%, P(2) media 31.7%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | Boca Juniors | 7 | 1 | 1.40 | 0.20 | 1.188 | 0.170 | 11-26 H vs Independiente Rivadavia 2-0; 11-07 H vs Defensa y Justicia 1-0; 11-01 H vs River Plate 1-0; 10-25 A vs Independiente 1-0; 10-17 H vs Talleres (Córdoba) 2-1 |
| Argentine Liga Profesional de Fútbol | Independiente | 6 | 5 | 1.20 | 1.00 | 1.018 | 0.848 | 11-21 A vs Argentinos Juniors 2-1; 11-06 H vs Deportivo Riestra 2-1; 11-02 A vs Defensa y Justicia 1-1; 10-25 H vs Boca Juniors 0-1; 10-18 A vs Racing Club 1-1 |
| Argentine Liga Profesional de Fútbol | River Plate | 7 | 2 | 1.40 | 0.40 | 1.188 | 0.339 | 11-29 A vs Instituto (Córdoba) 1-0; 11-22 H vs Lanús 3-1; 11-05 A vs Aldosivi 2-0; 11-01 A vs Boca Juniors 0-1; 10-25 H vs Racing Club 1-0 |
| Argentine Liga Profesional de Fútbol | Rosario Central | 12 | 4 | 2.40 | 0.80 | 2.036 | 0.679 | 11-22 H vs Gimnasia (Mendoza) 3-1; 11-07 H vs Estudiantes de Río Cuarto 2-0; 10-31 A vs Sarmiento (Junín) 2-1; 10-25 H vs Huracán 2-0; 10-17 A vs Atlético Tucumán 3-2 |
| Colombian Primera A | América de Cali | 6 | 4 | 1.20 | 0.80 | 1.067 | 0.711 | 12-02 H vs Millonarios 0-1; 11-28 A vs Millonarios 0-0; 11-25 H vs Deportivo Cali 2-1; 11-20 A vs Atlético Bucaramanga 2-2; 11-14 A vs Deportivo Pereira 2-0 |
| Colombian Primera A | Atlético Bucaramanga | 9 | 8 | 1.80 | 1.60 | 1.600 | 1.422 | 12-01 H vs Deportivo Cali 4-1; 11-27 A vs Deportivo Cali 1-1; 11-24 A vs Millonarios 1-4; 11-20 H vs América de Cali 2-2; 11-14 H vs Fortaleza CEIF 1-0 |
| Colombian Primera A | Atlético Nacional | 6 | 4 | 1.20 | 0.80 | 1.067 | 0.711 | 12-03 H vs Independiente Santa Fe 1-1; 11-29 A vs Independiente Santa Fe 1-1; 11-26 H vs Independiente Medellín 3-1; 11-22 A vs Once Caldas 0-0; 11-14 H vs Once Caldas 1-1 |
| Colombian Primera A | Deportivo Cali | 5 | 9 | 1.00 | 1.80 | 0.889 | 1.600 | 12-01 A vs Atlético Bucaramanga 1-4; 11-27 H vs Atlético Bucaramanga 1-1; 11-25 A vs América de Cali 1-2; 11-21 H vs Millonarios 0-0; 11-14 H vs Deportes Tolima 2-2 |
| Colombian Primera A | Independiente Medellín | 5 | 5 | 1.00 | 1.00 | 0.889 | 0.889 | 12-02 A vs Once Caldas 1-2; 11-29 H vs Once Caldas 1-0; 11-26 A vs Atlético Nacional 1-3; 11-20 H vs Independiente Santa Fe 1-0; 11-14 A vs Águilas Doradas 1-0 |
| Colombian Primera A | Independiente Santa Fe | 7 | 3 | 1.40 | 0.60 | 1.244 | 0.533 | 12-03 A vs Atlético Nacional 1-1; 11-29 H vs Atlético Nacional 1-1; 11-25 H vs Once Caldas 3-0; 11-20 A vs Independiente Medellín 0-1; 11-14 A vs Internacional de Bogotá 2-0 |
| Colombian Primera A | Millonarios | 7 | 1 | 1.40 | 0.20 | 1.244 | 0.178 | 12-02 A vs América de Cali 1-0; 11-28 H vs América de Cali 0-0; 11-24 H vs Atlético Bucaramanga 4-1; 11-21 A vs Deportivo Cali 0-0; 11-14 H vs Alianza FC 2-0 |
| Colombian Primera A | Once Caldas | 3 | 6 | 0.60 | 1.20 | 0.533 | 1.067 | 12-02 H vs Independiente Medellín 2-1; 11-29 A vs Independiente Medellín 0-1; 11-25 A vs Independiente Santa Fe 0-3; 11-22 H vs Atlético Nacional 0-0; 11-14 A vs Atlético Nacional 1-1 |
| Danish Superliga | AC Horsens | 8 | 6 | 1.60 | 1.20 | 1.152 | 0.864 | 11-29 A vs Randers FC 0-1; 11-22 H vs Silkeborg IF 3-1; 11-08 A vs AGF 0-2; 11-01 A vs Viborg FF 0-1; 10-25 H vs Sønderjyske Fodbold 5-1 |
| Danish Superliga | AGF | 9 | 4 | 1.80 | 0.80 | 1.296 | 0.576 | 11-29 A vs Silkeborg IF 3-0; 11-20 H vs Lyngby Boldklub 2-1; 11-08 H vs AC Horsens 2-0; 11-01 A vs Brøndby IF 0-2; 10-25 H vs Viborg FF 2-1 |
| Danish Superliga | Brøndby IF | 6 | 5 | 1.20 | 1.00 | 0.864 | 0.720 | 11-27 A vs Sønderjyske Fodbold 1-1; 11-23 H vs FC Midtjylland 0-2; 11-08 A vs F.C. København 0-1; 11-01 H vs AGF 2-0; 10-23 A vs Randers FC 3-1 |
| Danish Superliga | F.C. København | 4 | 6 | 0.80 | 1.20 | 0.576 | 0.864 | 11-29 H vs FC Midtjylland 0-0; 11-22 A vs FC Nordsjælland 0-5; 11-08 H vs Brøndby IF 1-0; 11-02 A vs Sønderjyske Fodbold 2-0; 10-26 H vs Odense Boldklub 1-1 |
| Danish Superliga | FC Midtjylland | 10 | 6 | 2.00 | 1.20 | 1.440 | 0.864 | 11-29 A vs F.C. København 0-0; 11-23 A vs Brøndby IF 2-0; 11-08 H vs Sønderjyske Fodbold 2-2; 11-01 A vs FC Nordsjælland 3-2; 10-25 H vs Lyngby Boldklub 3-2 |
| Danish Superliga | FC Nordsjælland | 15 | 7 | 3.00 | 1.40 | 2.160 | 1.008 | 11-30 A vs Odense Boldklub 1-2; 11-22 H vs F.C. København 5-0; 11-08 A vs Randers FC 6-1; 11-01 H vs FC Midtjylland 2-3; 10-25 A vs Silkeborg IF 1-1 |
| Danish Superliga | Lyngby Boldklub | 7 | 11 | 1.40 | 2.20 | 1.008 | 1.584 | 11-29 H vs Viborg FF 2-4; 11-20 A vs AGF 1-2; 11-06 A vs Silkeborg IF 0-1; 10-30 H vs Randers FC 2-1; 10-25 A vs FC Midtjylland 2-3 |
| Danish Superliga | Odense Boldklub | 10 | 6 | 2.00 | 1.20 | 1.440 | 0.864 | 11-30 H vs FC Nordsjælland 2-1; 11-22 A vs Sønderjyske Fodbold 2-1; 11-07 H vs Viborg FF 1-2; 11-01 H vs Silkeborg IF 4-1; 10-26 A vs F.C. København 1-1 |
| Danish Superliga | Randers FC | 4 | 11 | 0.80 | 2.20 | 0.576 | 1.584 | 11-29 H vs AC Horsens 1-0; 11-22 A vs Viborg FF 0-0; 11-08 H vs FC Nordsjælland 1-6; 10-30 A vs Lyngby Boldklub 1-2; 10-23 H vs Brøndby IF 1-3 |
| Danish Superliga | Silkeborg IF | 4 | 11 | 0.80 | 2.20 | 0.576 | 1.584 | 11-29 H vs AGF 0-3; 11-22 A vs AC Horsens 1-3; 11-06 H vs Lyngby Boldklub 1-0; 11-01 A vs Odense Boldklub 1-4; 10-25 H vs FC Nordsjælland 1-1 |
| Premier League | AFC Bournemouth | 8 | 2 | 1.60 | 0.40 | 1.077 | 0.269 | 12-02 H vs Brighton & Hove Albion 0-0; 11-29 A vs Fulham 2-1; 11-21 H vs Nottingham Forest 2-0; 11-08 A vs Ipswich Town 2-1; 10-31 H vs Leeds United 2-0 |
| Premier League | Arsenal | 7 | 5 | 1.40 | 1.00 | 0.943 | 0.673 | 12-02 A vs Brentford 1-1; 11-29 H vs Manchester City 2-2; 11-21 A vs Newcastle United 2-2; 11-07 H vs Hull City 1-0; 11-01 A vs Liverpool 1-0 |
| Premier League | Aston Villa | 9 | 8 | 1.80 | 1.60 | 1.212 | 1.077 | 12-02 H vs Everton 2-1; 11-28 A vs Ipswich Town 2-2; 11-21 H vs Sunderland 0-0; 11-08 A vs Manchester United 4-4; 10-31 H vs Fulham 1-1 |
| Premier League | Brentford | 11 | 3 | 2.20 | 0.60 | 1.481 | 0.404 | 12-02 H vs Arsenal 1-1; 11-28 A vs Manchester United 4-0; 11-23 H vs Everton 4-0; 11-08 A vs Brighton & Hove Albion 0-2; 10-31 H vs Nottingham Forest 2-0 |
| Premier League | Brighton & Hove Albion | 3 | 3 | 0.60 | 0.60 | 0.404 | 0.404 | 12-02 A vs AFC Bournemouth 0-0; 11-29 H vs Newcastle United 0-1; 11-22 A vs Hull City 0-2; 11-08 H vs Brentford 2-0; 10-31 A vs Manchester City 1-0 |
| Premier League | Chelsea | 7 | 9 | 1.40 | 1.80 | 0.943 | 1.212 | 12-02 H vs Crystal Palace 2-1; 11-27 A vs Nottingham Forest 2-3; 11-21 H vs Leeds United 1-4; 11-08 A vs Sunderland 0-1; 10-31 H vs Manchester United 2-0 |
| Premier League | Coventry City | 9 | 9 | 1.80 | 1.80 | 1.212 | 1.212 | 12-01 H vs Ipswich Town 2-0; 11-28 A vs Leeds United 0-3; 11-21 H vs Crystal Palace 3-2; 11-06 A vs Everton 1-3; 10-31 H vs Sunderland 3-1 |
| Premier League | Crystal Palace | 6 | 13 | 1.20 | 2.60 | 0.808 | 1.750 | 12-02 A vs Chelsea 1-2; 11-29 H vs Hull City 2-3; 11-21 A vs Coventry City 2-3; 11-08 H vs Liverpool 1-3; 10-31 A vs Tottenham Hotspur 0-2 |
| Premier League | Everton | 6 | 8 | 1.20 | 1.60 | 0.808 | 1.077 | 12-02 A vs Aston Villa 1-2; 11-29 H vs Liverpool 1-1; 11-23 A vs Brentford 0-4; 11-06 H vs Coventry City 3-1; 11-02 A vs Newcastle United 1-0 |
| Premier League | Fulham | 5 | 6 | 1.00 | 1.20 | 0.673 | 0.808 | 12-03 A vs Tottenham Hotspur 1-1; 11-29 H vs AFC Bournemouth 1-2; 11-21 A vs Manchester City 1-1; 11-07 H vs Newcastle United 1-1; 10-31 A vs Aston Villa 1-1 |
| Premier League | Hull City | 8 | 6 | 1.60 | 1.20 | 1.077 | 0.808 | 12-02 H vs Nottingham Forest 1-1; 11-29 A vs Crystal Palace 3-2; 11-22 H vs Brighton & Hove Albion 2-0; 11-07 A vs Arsenal 0-1; 10-31 H vs Ipswich Town 2-2 |
| Premier League | Ipswich Town | 5 | 10 | 1.00 | 2.00 | 0.673 | 1.347 | 12-01 A vs Coventry City 0-2; 11-28 H vs Aston Villa 2-2; 11-21 A vs Tottenham Hotspur 0-2; 11-08 H vs AFC Bournemouth 1-2; 10-31 A vs Hull City 2-2 |
| Premier League | Leeds United | 8 | 5 | 1.60 | 1.00 | 1.077 | 0.673 | 12-02 A vs Manchester City 0-2; 11-28 H vs Coventry City 3-0; 11-21 A vs Chelsea 4-1; 11-07 H vs Tottenham Hotspur 1-0; 10-31 A vs AFC Bournemouth 0-2 |
| Premier League | Liverpool | 10 | 4 | 2.00 | 0.80 | 1.347 | 0.539 | 12-02 H vs Sunderland 2-1; 11-29 A vs Everton 1-1; 11-22 H vs Manchester United 4-0; 11-08 A vs Crystal Palace 3-1; 11-01 H vs Arsenal 0-1 |
| Premier League | Manchester City | 6 | 7 | 1.20 | 1.40 | 0.808 | 0.943 | 12-02 H vs Leeds United 2-0; 11-29 A vs Arsenal 2-2; 11-21 H vs Fulham 1-1; 11-07 A vs Nottingham Forest 1-3; 10-31 H vs Brighton & Hove Albion 0-1 |
| Premier League | Manchester United | 5 | 16 | 1.00 | 3.20 | 0.673 | 2.154 | 12-02 A vs Newcastle United 1-2; 11-28 H vs Brentford 0-4; 11-22 A vs Liverpool 0-4; 11-08 H vs Aston Villa 4-4; 10-31 A vs Chelsea 0-2 |
| Premier League | Newcastle United | 6 | 5 | 1.20 | 1.00 | 0.808 | 0.673 | 12-02 H vs Manchester United 2-1; 11-29 A vs Brighton & Hove Albion 1-0; 11-21 H vs Arsenal 2-2; 11-07 A vs Fulham 1-1; 11-02 H vs Everton 0-1 |
| Premier League | Nottingham Forest | 7 | 8 | 1.40 | 1.60 | 0.943 | 1.077 | 12-02 A vs Hull City 1-1; 11-27 H vs Chelsea 3-2; 11-21 A vs AFC Bournemouth 0-2; 11-07 H vs Manchester City 3-1; 10-31 A vs Brentford 0-2 |
| Premier League | Sunderland | 3 | 7 | 0.60 | 1.40 | 0.404 | 0.943 | 12-02 A vs Liverpool 1-2; 11-29 H vs Tottenham Hotspur 0-2; 11-21 A vs Aston Villa 0-0; 11-08 H vs Chelsea 1-0; 10-31 A vs Coventry City 1-3 |
| Premier League | Tottenham Hotspur | 7 | 2 | 1.40 | 0.40 | 0.943 | 0.269 | 12-03 H vs Fulham 1-1; 11-29 A vs Sunderland 2-0; 11-21 H vs Ipswich Town 2-0; 11-07 A vs Leeds United 0-1; 10-31 H vs Crystal Palace 2-0 |
| LaLiga | Alavés | 7 | 9 | 1.40 | 1.80 | 0.868 | 1.115 | 11-28 A vs Real Madrid 2-1; 11-21 H vs Deportivo 3-1; 11-06 A vs Sevilla 0-0; 10-31 A vs Barcelona 1-6; 10-23 H vs Málaga 1-1 |
| LaLiga | Athletic Club | 11 | 6 | 2.20 | 1.20 | 1.363 | 0.744 | 11-28 A vs Málaga 4-3; 11-20 H vs Espanyol 0-1; 11-07 A vs Osasuna 1-1; 11-01 H vs Real Sociedad 2-1; 10-25 H vs Getafe 4-0 |
| LaLiga | Atlético Madrid | 10 | 6 | 2.00 | 1.20 | 1.239 | 0.744 | 12-02 A vs Barcelona 1-2; 11-28 A vs Elche 3-2; 11-22 A vs Getafe 3-0; 11-08 H vs Barcelona 1-2; 10-31 A vs Levante 2-0 |
| LaLiga | Barcelona | 18 | 6 | 3.60 | 1.20 | 2.231 | 0.744 | 12-02 H vs Atlético Madrid 2-1; 11-29 A vs Deportivo 5-1; 11-22 H vs Villarreal 3-2; 11-08 A vs Atlético Madrid 2-1; 10-31 H vs Alavés 6-1 |
| LaLiga | Celta Vigo | 2 | 7 | 0.40 | 1.40 | 0.248 | 0.868 | 11-29 H vs Villarreal 1-2; 11-21 A vs Real Madrid 1-2; 11-08 H vs Levante 0-0; 10-31 A vs Rayo Vallecano 0-3; 10-25 H vs Real Betis 0-0 |
| LaLiga | Deportivo | 4 | 10 | 0.80 | 2.00 | 0.496 | 1.239 | 11-29 H vs Barcelona 1-5; 11-21 A vs Alavés 1-3; 11-07 A vs Espanyol 0-0; 11-02 H vs Osasuna 2-1; 10-24 A vs Atlético Madrid 0-1 |
| LaLiga | Elche | 6 | 7 | 1.20 | 1.40 | 0.744 | 0.868 | 11-28 H vs Atlético Madrid 2-3; 11-23 A vs Levante 1-1; 11-08 H vs Real Betis 0-2; 11-01 H vs Valencia 0-1; 10-24 A vs Rayo Vallecano 3-0 |
| LaLiga | Espanyol | 3 | 2 | 0.60 | 0.40 | 0.372 | 0.248 | 11-30 H vs Getafe 0-0; 11-20 A vs Athletic Club 1-0; 11-07 H vs Deportivo 0-0; 10-30 A vs Villarreal 1-0; 10-24 A vs Racing Santander 1-2 |
| LaLiga | Getafe | 3 | 10 | 0.60 | 2.00 | 0.372 | 1.239 | 11-30 A vs Espanyol 0-0; 11-22 H vs Atlético Madrid 0-3; 11-08 A vs Villarreal 0-2; 11-01 H vs Sevilla 3-1; 10-25 A vs Athletic Club 0-4 |
| LaLiga | Levante | 3 | 8 | 0.60 | 1.60 | 0.372 | 0.992 | 11-27 H vs Racing Santander 1-3; 11-23 H vs Elche 1-1; 11-08 A vs Celta Vigo 0-0; 10-31 H vs Atlético Madrid 0-2; 10-25 A vs Real Sociedad 1-2 |
| LaLiga | Osasuna | 4 | 6 | 0.80 | 1.20 | 0.496 | 0.744 | 11-29 A vs Valencia 1-1; 11-22 H vs Málaga 1-0; 11-07 H vs Athletic Club 1-1; 11-02 A vs Deportivo 1-2; 10-26 A vs Sevilla 0-2 |
| LaLiga | Racing Santander | 10 | 8 | 2.00 | 1.60 | 1.239 | 0.992 | 11-27 A vs Levante 3-1; 11-22 H vs Real Sociedad 3-2; 11-07 A vs Málaga 2-1; 11-01 H vs Real Madrid 0-3; 10-24 H vs Espanyol 2-1 |
| LaLiga | Rayo Vallecano | 4 | 5 | 0.80 | 1.00 | 0.496 | 0.620 | 11-28 A vs Real Betis 1-0; 11-21 H vs Valencia 0-1; 11-08 A vs Real Sociedad 0-1; 10-31 H vs Celta Vigo 3-0; 10-24 H vs Elche 0-3 |
| LaLiga | Real Betis | 5 | 3 | 1.00 | 0.60 | 0.620 | 0.372 | 11-28 H vs Rayo Vallecano 0-1; 11-21 A vs Sevilla 1-1; 11-08 A vs Elche 2-0; 10-31 H vs Málaga 2-1; 10-25 A vs Celta Vigo 0-0 |
| LaLiga | Real Madrid | 13 | 3 | 2.60 | 0.60 | 1.611 | 0.372 | 12-02 A vs Real Sociedad 4-0; 11-28 H vs Alavés 1-2; 11-21 H vs Celta Vigo 2-1; 11-07 A vs Valencia 3-0; 11-01 A vs Racing Santander 3-0 |
| LaLiga | Real Sociedad | 6 | 13 | 1.20 | 2.60 | 0.744 | 1.611 | 12-02 H vs Real Madrid 0-4; 11-29 H vs Sevilla 2-4; 11-22 A vs Racing Santander 2-3; 11-08 H vs Rayo Vallecano 1-0; 11-01 A vs Athletic Club 1-2 |
| LaLiga | Valencia | 4 | 6 | 0.80 | 1.20 | 0.496 | 0.744 | 11-29 H vs Osasuna 1-1; 11-21 A vs Rayo Vallecano 1-0; 11-07 H vs Real Madrid 0-3; 11-01 A vs Elche 1-0; 10-24 H vs Villarreal 1-2 |
| LaLiga | Villarreal | 8 | 6 | 1.60 | 1.20 | 0.992 | 0.744 | 11-29 A vs Celta Vigo 2-1; 11-22 A vs Barcelona 2-3; 11-08 H vs Getafe 2-0; 10-30 H vs Espanyol 0-1; 10-24 A vs Valencia 2-1 |
| Ligue 1 | AJ Auxerre | 3 | 10 | 0.60 | 2.00 | 0.410 | 1.367 | 11-29 H vs Marseille 0-2; 11-21 A vs AS Monaco 1-1; 11-07 H vs Paris FC 0-1; 11-01 A vs Strasbourg 1-5; 10-25 H vs Le Mans 1-1 |
| Ligue 1 | AS Monaco | 7 | 7 | 1.40 | 1.40 | 0.957 | 0.957 | 11-29 A vs Lyon 3-1; 11-21 H vs AJ Auxerre 1-1; 11-08 A vs Le Mans 1-1; 11-01 A vs Paris FC 1-3; 10-25 H vs Lille 1-1 |
| Ligue 1 | Angers | 2 | 13 | 0.40 | 2.60 | 0.273 | 1.777 | 11-28 H vs Lens 2-5; 11-22 A vs Paris FC 0-4; 11-08 H vs Nice 0-2; 11-01 A vs Lyon 0-2; 10-25 H vs Lorient 0-0 |
| Ligue 1 | Brest | 7 | 2 | 1.40 | 0.40 | 0.957 | 0.273 | 11-27 H vs Paris FC 1-0; 11-21 A vs Strasbourg 1-0; 11-08 H vs Lyon 2-0; 11-02 A vs Lorient 2-0; 10-23 H vs Nice 1-2 |
| Ligue 1 | Le Havre AC | 6 | 17 | 1.20 | 3.40 | 0.820 | 2.324 | 11-28 H vs Strasbourg 1-3; 11-20 A vs Troyes 1-3; 11-08 H vs Lorient 0-2; 10-30 H vs Paris Saint-Germain 1-5; 10-25 A vs Marseille 3-4 |
| Ligue 1 | Le Mans | 7 | 7 | 1.40 | 1.40 | 0.957 | 0.957 | 11-28 H vs Lille 2-1; 11-22 A vs Marseille 3-2; 11-08 H vs AS Monaco 1-1; 10-31 A vs Troyes 0-2; 10-25 A vs AJ Auxerre 1-1 |
| Ligue 1 | Lens | 9 | 7 | 1.80 | 1.40 | 1.230 | 0.957 | 11-28 A vs Angers 5-2; 11-21 H vs Toulouse 1-1; 11-08 H vs Marseille 1-2; 10-30 A vs Lille 0-1; 10-24 H vs Paris FC 2-1 |
| Ligue 1 | Lille | 5 | 5 | 1.00 | 1.00 | 0.684 | 0.684 | 11-28 A vs Le Mans 1-2; 11-21 H vs Lyon 0-1; 11-08 A vs Stade Rennais 2-1; 10-30 H vs Lens 1-0; 10-25 A vs AS Monaco 1-1 |
| Ligue 1 | Lorient | 3 | 5 | 0.60 | 1.00 | 0.410 | 0.684 | 11-28 A vs Paris Saint-Germain 0-2; 11-22 H vs Stade Rennais 1-1; 11-08 A vs Le Havre AC 2-0; 11-02 H vs Brest 0-2; 10-25 A vs Angers 0-0 |
| Ligue 1 | Lyon | 4 | 7 | 0.80 | 1.40 | 0.547 | 0.957 | 11-29 H vs AS Monaco 1-3; 11-21 A vs Lille 1-0; 11-08 A vs Brest 0-2; 11-01 H vs Angers 2-0; 10-26 A vs Paris Saint-Germain 0-2 |
| Ligue 1 | Marseille | 12 | 7 | 2.40 | 1.40 | 1.641 | 0.957 | 11-29 A vs AJ Auxerre 2-0; 11-22 H vs Le Mans 2-3; 11-08 A vs Lens 2-1; 11-01 H vs Toulouse 2-0; 10-25 H vs Le Havre AC 4-3 |
| Ligue 1 | Nice | 15 | 7 | 3.00 | 1.40 | 2.051 | 0.957 | 11-28 H vs Troyes 4-1; 11-21 H vs Paris Saint-Germain 2-3; 11-08 A vs Angers 2-0; 10-30 H vs Stade Rennais 5-2; 10-23 A vs Brest 2-1 |
| Ligue 1 | Paris FC | 9 | 4 | 1.80 | 0.80 | 1.230 | 0.547 | 11-27 A vs Brest 0-1; 11-22 H vs Angers 4-0; 11-07 A vs AJ Auxerre 1-0; 11-01 H vs AS Monaco 3-1; 10-24 A vs Lens 1-2 |
| Ligue 1 | Paris Saint-Germain | 13 | 3 | 2.60 | 0.60 | 1.777 | 0.410 | 11-28 H vs Lorient 2-0; 11-21 A vs Nice 3-2; 11-07 H vs Troyes 1-0; 10-30 A vs Le Havre AC 5-1; 10-26 H vs Lyon 2-0 |
| Ligue 1 | Stade Rennais | 9 | 11 | 1.80 | 2.20 | 1.230 | 1.504 | 11-29 A vs Toulouse 2-3; 11-22 A vs Lorient 1-1; 11-08 H vs Lille 1-2; 10-30 A vs Nice 2-5; 10-25 H vs Strasbourg 3-0 |
| Ligue 1 | Strasbourg | 9 | 9 | 1.80 | 1.80 | 1.230 | 1.230 | 11-28 A vs Le Havre AC 3-1; 11-21 H vs Brest 0-1; 11-06 A vs Toulouse 1-3; 11-01 H vs AJ Auxerre 5-1; 10-25 A vs Stade Rennais 0-3 |
| Ligue 1 | Toulouse | 7 | 6 | 1.40 | 1.20 | 0.957 | 0.820 | 11-29 H vs Stade Rennais 3-2; 11-21 A vs Lens 1-1; 11-06 H vs Strasbourg 3-1; 11-01 A vs Marseille 0-2; 10-25 H vs Troyes 0-0 |
| Ligue 1 | Troyes | 6 | 6 | 1.20 | 1.20 | 0.820 | 0.820 | 11-28 A vs Nice 1-4; 11-20 H vs Le Havre AC 3-1; 11-07 A vs Paris Saint-Germain 0-1; 10-31 H vs Le Mans 2-0; 10-25 A vs Toulouse 0-0 |
| Bundesliga | 1. FC Union Berlin | 4 | 11 | 0.80 | 2.20 | 0.475 | 1.305 | 11-28 A vs Mainz 1-2; 11-21 H vs RB Leipzig 1-5; 11-08 A vs SC Freiburg 0-2; 11-01 H vs FC Cologne 1-1; 10-24 A vs FC Augsburg 1-1 |
| Bundesliga | Bayer Leverkusen | 10 | 9 | 2.00 | 1.80 | 1.187 | 1.068 | 11-29 A vs Borussia Dortmund 2-1; 11-21 H vs SC Paderborn 07 4-0; 11-08 A vs FC Cologne 2-1; 10-31 H vs VfB Stuttgart 2-4; 10-25 A vs TSG Hoffenheim 0-3 |
| Bundesliga | Bayern Munich | 8 | 5 | 1.60 | 1.00 | 0.949 | 0.593 | 11-28 A vs Hamburg SV 0-0; 11-20 H vs FC Cologne 1-1; 11-07 A vs Mainz 2-1; 10-31 H vs Borussia Dortmund 2-2; 10-25 A vs SC Freiburg 3-1 |
| Bundesliga | Borussia Dortmund | 7 | 5 | 1.40 | 1.00 | 0.831 | 0.593 | 11-29 H vs Bayer Leverkusen 1-2; 11-21 A vs Borussia Mönchengladbach 1-0; 11-07 H vs SV Elversberg 2-1; 10-31 A vs Bayern Munich 2-2; 10-24 H vs Eintracht Frankfurt 1-0 |
| Bundesliga | Borussia Mönchengladbach | 7 | 9 | 1.40 | 1.80 | 0.831 | 1.068 | 11-27 A vs Werder Bremen 3-3; 11-21 H vs Borussia Dortmund 0-1; 11-06 A vs Hamburg SV 1-3; 10-31 H vs SC Paderborn 07 0-0; 10-23 A vs VfB Stuttgart 3-2 |
| Bundesliga | Eintracht Frankfurt | 8 | 6 | 1.60 | 1.20 | 0.949 | 0.712 | 11-28 A vs VfB Stuttgart 2-2; 11-21 H vs TSG Hoffenheim 1-0; 11-07 A vs SC Paderborn 07 2-2; 11-01 H vs Hamburg SV 3-1; 10-24 A vs Borussia Dortmund 0-1 |
| Bundesliga | FC Augsburg | 11 | 9 | 2.20 | 1.80 | 1.305 | 1.068 | 11-29 A vs TSG Hoffenheim 4-0; 11-22 H vs Mainz 3-1; 11-07 A vs RB Leipzig 2-5; 10-31 H vs SC Freiburg 1-2; 10-24 H vs 1. FC Union Berlin 1-1 |
| Bundesliga | FC Cologne | 8 | 4 | 1.60 | 0.80 | 0.949 | 0.475 | 11-28 H vs SV Elversberg 5-0; 11-20 A vs Bayern Munich 1-1; 11-08 H vs Bayer Leverkusen 1-2; 11-01 A vs 1. FC Union Berlin 1-1; 10-24 H vs Schalke 04 0-0 |
| Bundesliga | Hamburg SV | 4 | 9 | 0.80 | 1.80 | 0.475 | 1.068 | 11-28 H vs Bayern Munich 0-0; 11-22 A vs Werder Bremen 0-4; 11-06 H vs Borussia Mönchengladbach 3-1; 11-01 A vs Eintracht Frankfurt 1-3; 10-24 A vs SC Paderborn 07 0-1 |
| Bundesliga | Mainz | 7 | 13 | 1.40 | 2.60 | 0.831 | 1.543 | 11-28 H vs 1. FC Union Berlin 2-1; 11-22 A vs FC Augsburg 1-3; 11-07 H vs Bayern Munich 1-2; 10-30 A vs SV Elversberg 1-4; 10-24 H vs Werder Bremen 2-3 |
| Bundesliga | RB Leipzig | 18 | 5 | 3.60 | 1.00 | 2.136 | 0.593 | 11-29 A vs SC Freiburg 2-2; 11-21 A vs 1. FC Union Berlin 5-1; 11-07 H vs FC Augsburg 5-2; 10-31 A vs Schalke 04 2-0; 10-24 H vs SV Elversberg 4-0 |
| Bundesliga | SC Freiburg | 8 | 6 | 1.60 | 1.20 | 0.949 | 0.712 | 11-29 H vs RB Leipzig 2-2; 11-21 A vs SV Elversberg 1-0; 11-08 H vs 1. FC Union Berlin 2-0; 10-31 A vs FC Augsburg 2-1; 10-25 H vs Bayern Munich 1-3 |
| Bundesliga | SC Paderborn 07 | 11 | 7 | 2.20 | 1.40 | 1.305 | 0.831 | 11-28 H vs Schalke 04 8-1; 11-21 A vs Bayer Leverkusen 0-4; 11-07 H vs Eintracht Frankfurt 2-2; 10-31 A vs Borussia Mönchengladbach 0-0; 10-24 H vs Hamburg SV 1-0 |
| Bundesliga | SV Elversberg | 5 | 13 | 1.00 | 2.60 | 0.593 | 1.543 | 11-28 A vs FC Cologne 0-5; 11-21 H vs SC Freiburg 0-1; 11-07 A vs Borussia Dortmund 1-2; 10-30 H vs Mainz 4-1; 10-24 A vs RB Leipzig 0-4 |
| Bundesliga | Schalke 04 | 2 | 12 | 0.40 | 2.40 | 0.237 | 1.424 | 11-28 A vs SC Paderborn 07 1-8; 11-21 H vs VfB Stuttgart 0-0; 11-08 A vs TSG Hoffenheim 1-2; 10-31 H vs RB Leipzig 0-2; 10-24 A vs FC Cologne 0-0 |
| Bundesliga | TSG Hoffenheim | 5 | 8 | 1.00 | 1.60 | 0.593 | 0.949 | 11-29 H vs FC Augsburg 0-4; 11-21 A vs Eintracht Frankfurt 0-1; 11-08 H vs Schalke 04 2-1; 10-31 A vs Werder Bremen 0-2; 10-25 H vs Bayer Leverkusen 3-0 |
| Bundesliga | VfB Stuttgart | 9 | 7 | 1.80 | 1.40 | 1.068 | 0.831 | 11-28 H vs Eintracht Frankfurt 2-2; 11-21 A vs Schalke 04 0-0; 11-07 H vs Werder Bremen 1-0; 10-31 A vs Bayer Leverkusen 4-2; 10-23 H vs Borussia Mönchengladbach 2-3 |
| Bundesliga | Werder Bremen | 12 | 6 | 2.40 | 1.20 | 1.424 | 0.712 | 11-27 H vs Borussia Mönchengladbach 3-3; 11-22 H vs Hamburg SV 4-0; 11-07 A vs VfB Stuttgart 0-1; 10-31 H vs TSG Hoffenheim 2-0; 10-24 A vs Mainz 3-2 |
| Greek Super League | Aris | 7 | 6 | 1.40 | 1.20 | 1.096 | 0.939 | 11-29 H vs Olympiacos 0-2; 11-23 A vs Asteras Tripoli 1-0; 11-07 H vs Panetolikos 3-0; 11-01 A vs Levadiakos 0-3; 10-25 H vs Atromitos 3-1 |
| Greek Super League | Asteras Tripoli | 2 | 4 | 0.40 | 0.80 | 0.313 | 0.626 | 11-28 A vs Volos NFC 0-0; 11-23 H vs Aris 0-1; 11-08 H vs Kalamata 1-1; 11-01 A vs PAOK 1-2; 10-24 H vs Levadiakos 0-0 |
| Greek Super League | Iraklis | 9 | 12 | 1.80 | 2.40 | 1.409 | 1.878 | 11-28 H vs Panetolikos 3-0; 11-22 A vs Olympiacos 2-6; 11-08 H vs Panathinaikos 1-2; 11-02 A vs Kalamata 1-1; 10-24 H vs Kifisia 2-3 |
| Greek Super League | Kalamata | 4 | 10 | 0.80 | 2.00 | 0.626 | 1.565 | 11-28 A vs Kifisia 2-2; 11-21 H vs AEK Athens 0-1; 11-08 A vs Asteras Tripoli 1-1; 11-02 H vs Iraklis 1-1; 10-25 A vs Olympiacos 0-5 |
| Greek Super League | Kifisia | 10 | 12 | 2.00 | 2.40 | 1.565 | 1.878 | 11-28 H vs Kalamata 2-2; 11-22 A vs PAOK 0-4; 11-07 A vs Volos NFC 3-1; 10-31 H vs Olympiacos 2-3; 10-24 A vs Iraklis 3-2 |
| Greek Super League | Levadiakos | 5 | 4 | 1.00 | 0.80 | 0.783 | 0.626 | 11-29 A vs OFI Crete 0-1; 11-22 H vs Atromitos 1-1; 11-08 A vs AEK Athens 1-2; 11-01 H vs Aris 3-0; 10-24 A vs Asteras Tripoli 0-0 |
| Greek Super League | OFI Crete | 4 | 3 | 0.80 | 0.60 | 0.626 | 0.470 | 11-29 H vs Levadiakos 1-0; 11-22 A vs Panathinaikos 0-2; 11-08 H vs Atromitos 0-0; 11-01 A vs Panetolikos 1-0; 10-25 H vs PAOK 2-1 |
| Greek Super League | PAOK | 10 | 7 | 2.00 | 1.40 | 1.565 | 1.096 | 11-29 A vs AEK Athens 2-3; 11-22 H vs Kifisia 4-0; 11-08 A vs Olympiacos 1-1; 11-01 H vs Asteras Tripoli 2-1; 10-25 A vs OFI Crete 1-2 |
| Greek Super League | Panathinaikos | 11 | 1 | 2.20 | 0.20 | 1.722 | 0.157 | 11-29 A vs Atromitos 4-0; 11-22 H vs OFI Crete 2-0; 11-08 A vs Iraklis 2-1; 11-01 H vs AEK Athens 2-0; 10-25 A vs Volos NFC 1-0 |
| Greek Super League | Volos NFC | 1 | 8 | 0.20 | 1.60 | 0.157 | 1.252 | 11-28 H vs Asteras Tripoli 0-0; 11-22 A vs Panetolikos 0-1; 11-07 H vs Kifisia 1-3; 11-02 A vs Atromitos 0-3; 10-25 H vs Panathinaikos 0-1 |
| Serie A | AC Milan | 13 | 7 | 2.60 | 1.40 | 1.885 | 1.015 | 11-30 A vs Cagliari 1-0; 11-22 H vs Frosinone 5-1; 11-08 A vs Genoa 2-1; 10-31 H vs Internazionale 3-1; 10-28 H vs Bologna 2-4 |
| Serie A | AS Roma | 21 | 5 | 4.20 | 1.00 | 3.045 | 0.725 | 11-29 H vs Monza 4-0; 11-21 A vs Parma 5-1; 11-07 H vs Sassuolo 3-0; 10-31 A vs Udinese 5-2; 10-27 H vs Cagliari 4-2 |
| Serie A | Atalanta | 9 | 10 | 1.80 | 2.00 | 1.305 | 1.450 | 11-30 A vs Lecce 2-1; 11-22 H vs Internazionale 4-4; 11-08 A vs Monza 1-0; 11-02 H vs Parma 0-3; 10-29 A vs Fiorentina 2-2 |
| Serie A | Bologna | 9 | 5 | 1.80 | 1.00 | 1.305 | 0.725 | 11-27 A vs Venezia 0-0; 11-22 H vs Udinese 1-1; 11-07 A vs Parma 2-1; 10-31 H vs Monza 2-1; 10-28 A vs AC Milan 4-2 |
| Serie A | Como | 9 | 3 | 1.80 | 0.60 | 1.305 | 0.435 | 11-29 H vs Juventus 3-0; 11-21 H vs Cagliari 2-0; 11-08 A vs Internazionale 0-2; 11-01 H vs Venezia 1-0; 10-27 A vs Torino 3-1 |
| Serie A | Frosinone | 11 | 7 | 2.20 | 1.40 | 1.595 | 1.015 | 11-28 H vs Parma 3-0; 11-22 A vs AC Milan 1-5; 11-07 A vs Cagliari 0-1; 11-01 H vs Torino 2-0; 10-29 H vs Lecce 5-1 |
| Serie A | Genoa | 7 | 7 | 1.40 | 1.40 | 1.015 | 1.015 | 11-28 A vs Internazionale 0-4; 11-22 A vs Sassuolo 2-0; 11-08 H vs AC Milan 1-2; 11-01 A vs Lecce 2-1; 10-28 H vs Juventus 2-0 |
| Serie A | Internazionale | 13 | 7 | 2.60 | 1.40 | 1.885 | 1.015 | 11-28 H vs Genoa 4-0; 11-22 A vs Atalanta 4-4; 11-08 H vs Como 2-0; 10-31 A vs AC Milan 1-3; 10-28 A vs Venezia 2-0 |
| Serie A | Juventus | 8 | 7 | 1.60 | 1.40 | 1.160 | 1.015 | 11-29 A vs Como 0-3; 11-22 H vs Venezia 4-0; 11-08 A vs Fiorentina 2-2; 11-01 H vs Napoli 2-0; 10-28 A vs Genoa 0-2 |
| Serie A | Lazio | 14 | 5 | 2.80 | 1.00 | 2.030 | 0.725 | 11-28 A vs Torino 2-1; 11-21 H vs Lecce 3-0; 11-08 A vs Napoli 1-1; 11-01 H vs Cagliari 2-1; 10-27 A vs Sassuolo 6-2 |
| Serie A | Lecce | 4 | 13 | 0.80 | 2.60 | 0.580 | 1.885 | 11-30 H vs Atalanta 1-2; 11-21 A vs Lazio 0-3; 11-07 A vs Torino 1-1; 11-01 H vs Genoa 1-2; 10-29 A vs Frosinone 1-5 |
| Serie A | Monza | 5 | 11 | 1.00 | 2.20 | 0.725 | 1.595 | 11-29 A vs AS Roma 0-4; 11-23 H vs Fiorentina 3-0; 11-08 H vs Atalanta 0-1; 10-31 A vs Bologna 1-2; 10-28 H vs Napoli 1-4 |
| Serie A | Napoli | 6 | 4 | 1.20 | 0.80 | 0.870 | 0.580 | 11-29 A vs Sassuolo 0-0; 11-21 H vs Torino 1-0; 11-08 H vs Lazio 1-1; 11-01 A vs Juventus 0-2; 10-28 A vs Monza 4-1 |
| Serie A | Parma | 5 | 10 | 1.00 | 2.00 | 0.725 | 1.450 | 11-28 A vs Frosinone 0-3; 11-21 H vs AS Roma 1-5; 11-07 H vs Bologna 1-2; 11-02 A vs Atalanta 3-0; 10-28 H vs Udinese 0-0 |
| Serie A | Torino | 3 | 9 | 0.60 | 1.80 | 0.435 | 1.305 | 11-28 H vs Lazio 1-2; 11-21 A vs Napoli 0-1; 11-07 H vs Lecce 1-1; 11-01 A vs Frosinone 0-2; 10-27 H vs Como 1-3 |
| Serie A | Udinese | 5 | 8 | 1.00 | 1.60 | 0.725 | 1.160 | 11-29 H vs Fiorentina 1-0; 11-22 A vs Bologna 1-1; 11-06 A vs Venezia 1-2; 10-31 H vs AS Roma 2-5; 10-28 A vs Parma 0-0 |
| Liga MX | Cruz Azul | 10 | 7 | 2.00 | 1.40 | 1.520 | 1.064 | 12-03 A vs Toluca 1-2; 11-30 H vs León 2-2; 11-27 A vs León 4-0; 11-22 A vs Guadalajara 0-1; 11-08 A vs Tigres UANL 3-2 |
| Liga MX | Guadalajara | 11 | 6 | 2.20 | 1.20 | 1.672 | 0.912 | 11-30 H vs Pachuca 4-1; 11-27 A vs Pachuca 1-2; 11-22 H vs Cruz Azul 1-0; 11-09 A vs León 1-1; 11-01 H vs Atlante 4-2 |
| Liga MX | Monterrey | 5 | 4 | 1.00 | 0.80 | 0.760 | 0.608 | 11-29 A vs América 2-0; 11-26 H vs América 0-0; 11-22 A vs Pumas UNAM 2-0; 11-14 A vs Querétaro 1-0; 11-08 A vs Toluca 0-4 |
| Liga MX | Toluca | 10 | 5 | 2.00 | 1.00 | 1.520 | 0.760 | 12-03 H vs Cruz Azul 2-1; 11-29 A vs Atlas 2-2; 11-26 H vs Atlas 2-0; 11-21 A vs Pachuca 0-2; 11-08 H vs Monterrey 4-0 |
| Eredivisie | ADO Den Haag | 8 | 12 | 1.60 | 2.40 | 0.794 | 1.190 | 11-29 H vs FC Utrecht 3-4; 11-22 A vs Ajax Amsterdam 0-3; 11-07 H vs Sparta Rotterdam 3-1; 11-01 A vs PEC Zwolle 0-1; 10-24 H vs Heerenveen 2-3 |
| Eredivisie | AZ Alkmaar | 10 | 8 | 2.00 | 1.60 | 0.992 | 0.794 | 11-29 A vs PEC Zwolle 1-1; 11-22 A vs Sparta Rotterdam 5-1; 11-08 H vs FC Groningen 4-3; 10-31 A vs Ajax Amsterdam 0-1; 10-25 H vs FC Twente 0-2 |
| Eredivisie | Ajax Amsterdam | 9 | 4 | 1.80 | 0.80 | 0.893 | 0.397 | 11-29 A vs Feyenoord Rotterdam 1-1; 11-22 H vs ADO Den Haag 3-0; 11-08 A vs FC Twente 2-2; 10-31 H vs AZ Alkmaar 1-0; 10-25 A vs Sparta Rotterdam 2-1 |
| Eredivisie | Excelsior | 4 | 13 | 0.80 | 2.60 | 0.397 | 1.290 | 11-28 H vs Telstar 1-0; 11-21 A vs Feyenoord Rotterdam 3-2; 11-07 H vs Go Ahead Eagles 0-1; 11-01 H vs FC Twente 0-9; 10-25 A vs Fortuna Sittard 0-1 |
| Eredivisie | FC Groningen | 9 | 13 | 1.80 | 2.60 | 0.893 | 1.290 | 11-27 H vs Willem II 1-1; 11-21 H vs Heerenveen 1-3; 11-08 A vs AZ Alkmaar 3-4; 11-01 H vs Sparta Rotterdam 2-3; 10-25 A vs NEC Nijmegen 2-2 |
| Eredivisie | FC Twente | 16 | 3 | 3.20 | 0.60 | 1.587 | 0.298 | 11-29 A vs NEC Nijmegen 1-0; 11-22 H vs Willem II 2-1; 11-08 H vs Ajax Amsterdam 2-2; 11-01 A vs Excelsior 9-0; 10-25 A vs AZ Alkmaar 2-0 |
| Eredivisie | FC Utrecht | 11 | 14 | 2.20 | 2.80 | 1.091 | 1.389 | 11-29 A vs ADO Den Haag 4-3; 11-21 H vs SC Cambuur 2-3; 11-08 H vs NEC Nijmegen 2-3; 11-01 A vs Telstar 2-4; 10-24 H vs PEC Zwolle 1-1 |
| Eredivisie | Feyenoord Rotterdam | 8 | 11 | 1.60 | 2.20 | 0.794 | 1.091 | 11-29 H vs Ajax Amsterdam 1-1; 11-21 H vs Excelsior 2-3; 11-08 A vs Heerenveen 3-5; 10-31 H vs Fortuna Sittard 1-1; 10-25 A vs PSV Eindhoven 1-1 |
| Eredivisie | Fortuna Sittard | 6 | 5 | 1.20 | 1.00 | 0.595 | 0.496 | 11-29 H vs Heerenveen 1-2; 11-22 A vs Go Ahead Eagles 1-0; 11-07 H vs Telstar 2-2; 10-31 A vs Feyenoord Rotterdam 1-1; 10-25 H vs Excelsior 1-0 |
| Eredivisie | Go Ahead Eagles | 4 | 11 | 0.80 | 2.20 | 0.397 | 1.091 | 11-28 A vs PSV Eindhoven 0-4; 11-22 H vs Fortuna Sittard 0-1; 11-07 A vs Excelsior 1-0; 10-31 A vs SC Cambuur 0-4; 10-23 H vs Telstar 3-2 |
| Eredivisie | Heerenveen | 14 | 7 | 2.80 | 1.40 | 1.389 | 0.694 | 11-29 A vs Fortuna Sittard 2-1; 11-21 A vs FC Groningen 3-1; 11-08 H vs Feyenoord Rotterdam 5-3; 10-31 H vs NEC Nijmegen 1-0; 10-24 A vs ADO Den Haag 3-2 |
| Eredivisie | NEC Nijmegen | 6 | 10 | 1.20 | 2.00 | 0.595 | 0.992 | 11-29 H vs FC Twente 0-1; 11-21 H vs PSV Eindhoven 1-4; 11-08 A vs FC Utrecht 3-2; 10-31 A vs Heerenveen 0-1; 10-25 H vs FC Groningen 2-2 |
| Eredivisie | PEC Zwolle | 7 | 4 | 1.40 | 0.80 | 0.694 | 0.397 | 11-29 H vs AZ Alkmaar 1-1; 11-21 A vs Telstar 3-1; 11-06 A vs Willem II 1-1; 11-01 H vs ADO Den Haag 1-0; 10-24 A vs FC Utrecht 1-1 |
| Eredivisie | PSV Eindhoven | 21 | 4 | 4.20 | 0.80 | 2.083 | 0.397 | 11-28 H vs Go Ahead Eagles 4-0; 11-21 A vs NEC Nijmegen 4-1; 11-08 A vs SC Cambuur 5-2; 10-31 H vs Willem II 7-0; 10-25 H vs Feyenoord Rotterdam 1-1 |
| Eredivisie | SC Cambuur | 17 | 10 | 3.40 | 2.00 | 1.686 | 0.992 | 11-28 H vs Sparta Rotterdam 2-2; 11-21 A vs FC Utrecht 3-2; 11-08 H vs PSV Eindhoven 2-5; 10-31 H vs Go Ahead Eagles 4-0; 10-24 A vs Willem II 6-1 |
| Eredivisie | Sparta Rotterdam | 8 | 14 | 1.60 | 2.80 | 0.794 | 1.389 | 11-28 A vs SC Cambuur 2-2; 11-22 H vs AZ Alkmaar 1-5; 11-07 A vs ADO Den Haag 1-3; 11-01 A vs FC Groningen 3-2; 10-25 H vs Ajax Amsterdam 1-2 |
| Eredivisie | Telstar | 9 | 11 | 1.80 | 2.20 | 0.893 | 1.091 | 11-28 A vs Excelsior 0-1; 11-21 H vs PEC Zwolle 1-3; 11-07 A vs Fortuna Sittard 2-2; 11-01 H vs FC Utrecht 4-2; 10-23 A vs Go Ahead Eagles 2-3 |
| Eredivisie | Willem II | 4 | 17 | 0.80 | 3.40 | 0.397 | 1.686 | 11-27 A vs FC Groningen 1-1; 11-22 A vs FC Twente 1-2; 11-06 H vs PEC Zwolle 1-1; 10-31 A vs PSV Eindhoven 0-7; 10-24 H vs SC Cambuur 1-6 |
| Portuguese Primeira Liga | Académico de Viseu | 7 | 6 | 1.40 | 1.20 | 1.288 | 1.104 | 11-28 H vs Alverca 1-2; 11-08 A vs C.D. Nacional 0-1; 11-01 H vs Rio Ave 2-1; 10-25 A vs Sporting CP 2-1; 10-10 H vs Estoril 2-1 |
| Portuguese Primeira Liga | Arouca | 3 | 1 | 0.60 | 0.20 | 0.552 | 0.184 | 11-28 H vs Rio Ave 0-0; 11-06 A vs FC Famalicao 0-1; 11-01 H vs C.D. Nacional 1-0; 10-24 A vs Alverca 1-0; 10-11 H vs Estrela 1-0 |
| Portuguese Primeira Liga | Benfica | 12 | 3 | 2.40 | 0.60 | 2.208 | 0.552 | 11-30 H vs FC Famalicao 4-0; 11-08 A vs Estrela 3-2; 11-02 H vs Alverca 1-0; 10-26 A vs Santa Clara 2-1; 10-11 H vs Vitória de Guimaraes 2-0 |
| Portuguese Primeira Liga | Braga | 6 | 4 | 1.20 | 0.80 | 1.104 | 0.736 | 11-30 A vs Casa Pia 1-1; 11-08 A vs Rio Ave 1-0; 11-01 H vs FC Famalicao 3-0; 10-25 A vs C.D. Nacional 0-1; 10-19 H vs Gil Vicente 1-2 |
| Portuguese Primeira Liga | C.D. Nacional | 6 | 5 | 1.20 | 1.00 | 1.104 | 0.920 | 11-27 A vs Maritimo 2-1; 11-08 H vs Académico de Viseu 1-0; 11-01 A vs Arouca 0-1; 10-25 H vs Braga 1-0; 10-11 A vs Rio Ave 2-3 |
| Portuguese Primeira Liga | Casa Pia | 4 | 5 | 0.80 | 1.00 | 0.736 | 0.920 | 11-30 H vs Braga 1-1; 11-07 A vs Alverca 1-1; 10-30 H vs Sporting CP 0-2; 10-24 A vs Estrela 2-0; 10-10 H vs Santa Clara 0-1 |
| Portuguese Primeira Liga | Estoril | 4 | 15 | 0.80 | 3.00 | 0.736 | 2.760 | 11-29 A vs Gil Vicente 1-4; 10-31 A vs FC Porto 0-4; 10-25 H vs Moreirense 1-3; 10-10 A vs Académico de Viseu 1-2; 09-20 H vs Casa Pia 1-2 |
| Portuguese Primeira Liga | Estrela | 4 | 9 | 0.80 | 1.80 | 0.736 | 1.656 | 11-28 A vs Vitória de Guimaraes 1-1; 11-08 H vs Benfica 2-3; 10-31 A vs Moreirense 1-2; 10-24 H vs Casa Pia 0-2; 10-11 A vs Arouca 0-1 |
| Portuguese Primeira Liga | FC Famalicao | 6 | 11 | 1.20 | 2.20 | 1.104 | 2.024 | 11-30 A vs Benfica 0-4; 11-06 H vs Arouca 1-0; 11-01 A vs Braga 0-3; 10-25 A vs Rio Ave 4-0; 10-12 H vs Alverca 1-4 |
| Portuguese Primeira Liga | FC Porto | 11 | 2 | 2.20 | 0.40 | 2.024 | 0.368 | 11-29 H vs Sporting CP 2-0; 11-08 A vs Vitória de Guimaraes 2-1; 10-31 H vs Estoril 4-0; 10-24 A vs Gil Vicente 1-0; 10-10 A vs Maritimo 2-1 |
| Portuguese Primeira Liga | Gil Vicente | 8 | 4 | 1.60 | 0.80 | 1.472 | 0.736 | 11-29 H vs Estoril 4-1; 11-08 A vs Santa Clara 2-1; 11-02 H vs Vitória de Guimaraes 0-0; 10-24 H vs FC Porto 0-1; 10-19 A vs Braga 2-1 |
| Portuguese Primeira Liga | Maritimo | 3 | 12 | 0.60 | 2.40 | 0.552 | 2.208 | 11-27 H vs C.D. Nacional 1-2; 11-01 H vs Santa Clara 0-2; 10-23 A vs Vitória de Guimaraes 0-5; 10-10 H vs FC Porto 1-2; 09-19 A vs Gil Vicente 1-1 |
| Portuguese Primeira Liga | Rio Ave | 4 | 9 | 0.80 | 1.80 | 0.736 | 1.656 | 11-28 A vs Arouca 0-0; 11-08 H vs Braga 0-1; 11-01 A vs Académico de Viseu 1-2; 10-25 H vs FC Famalicao 0-4; 10-11 H vs C.D. Nacional 3-2 |
| Portuguese Primeira Liga | Santa Clara | 7 | 4 | 1.40 | 0.80 | 1.288 | 0.736 | 11-28 A vs Moreirense 2-0; 11-08 H vs Gil Vicente 1-2; 11-01 A vs Maritimo 2-0; 10-26 H vs Benfica 1-2; 10-10 A vs Casa Pia 1-0 |
| Portuguese Primeira Liga | Sporting CP | 7 | 5 | 1.40 | 1.00 | 1.288 | 0.920 | 11-29 A vs FC Porto 0-2; 11-07 H vs Moreirense 1-0; 10-30 A vs Casa Pia 2-0; 10-25 H vs Académico de Viseu 1-2; 10-09 A vs Braga 3-1 |
| Portuguese Primeira Liga | Vitória de Guimaraes | 7 | 5 | 1.40 | 1.00 | 1.288 | 0.920 | 11-28 H vs Estrela 1-1; 11-08 H vs FC Porto 1-2; 11-02 A vs Gil Vicente 0-0; 10-23 H vs Maritimo 5-0; 10-11 A vs Benfica 0-2 |
| Turkish Super Lig | Alanyaspor | 3 | 13 | 0.60 | 2.60 | 0.385 | 1.669 | 11-27 H vs Konyaspor 1-2; 11-22 A vs Kasimpasa 1-2; 11-08 H vs Trabzonspor 0-2; 11-02 A vs Genclerbirligi 0-5; 10-23 H vs Kocaelispor 1-2 |
| Turkish Super Lig | Amed SFK | 12 | 9 | 2.40 | 1.80 | 1.541 | 1.156 | 11-28 A vs Gaziantep FK 2-1; 11-21 H vs Caykur Rizespor 0-2; 11-07 A vs Galatasaray 3-4; 11-01 H vs Eyupspor 5-1; 10-24 A vs Samsunspor 2-1 |
| Turkish Super Lig | Besiktas | 12 | 5 | 2.40 | 1.00 | 1.541 | 0.642 | 11-30 H vs Galatasaray 1-1; 11-22 A vs Konyaspor 4-2; 11-08 H vs Genclerbirligi 3-0; 11-01 A vs Kasimpasa 2-2; 10-26 H vs Istanbul Basaksehir 2-0 |
| Turkish Super Lig | Caykur Rizespor | 10 | 7 | 2.00 | 1.40 | 1.284 | 0.899 | 11-27 H vs Kasimpasa 3-2; 11-21 A vs Amed SFK 2-0; 11-08 H vs Erzurum BB 2-1; 10-31 A vs Kocaelispor 0-0; 10-26 H vs Trabzonspor 3-4 |
| Turkish Super Lig | Erzurum BB | 5 | 10 | 1.00 | 2.00 | 0.642 | 1.284 | 11-29 A vs Fenerbahce 0-3; 11-22 H vs Goztepe 0-1; 11-08 A vs Caykur Rizespor 1-2; 10-31 H vs Çorum FK 1-3; 10-24 A vs Gaziantep FK 3-1 |
| Turkish Super Lig | Eyupspor | 2 | 14 | 0.40 | 2.80 | 0.257 | 1.798 | 11-29 H vs Istanbul Basaksehir 1-5; 11-22 A vs Trabzonspor 0-1; 11-07 H vs Kocaelispor 0-2; 11-01 A vs Amed SFK 1-5; 10-24 H vs Kasimpasa 0-1 |
| Turkish Super Lig | Fenerbahce | 12 | 6 | 2.40 | 1.20 | 1.541 | 0.770 | 11-29 H vs Erzurum BB 3-0; 11-21 A vs Kocaelispor 2-2; 11-08 A vs Çorum FK 5-0; 10-31 H vs Goztepe 1-2; 10-26 A vs Galatasaray 1-2 |
| Turkish Super Lig | Galatasaray | 13 | 6 | 2.60 | 1.20 | 1.669 | 0.770 | 11-30 A vs Besiktas 1-1; 11-21 H vs Samsunspor 2-1; 11-07 H vs Amed SFK 4-3; 10-30 A vs Konyaspor 4-0; 10-26 H vs Fenerbahce 2-1 |
| Turkish Super Lig | Gaziantep FK | 2 | 10 | 0.40 | 2.00 | 0.257 | 1.284 | 11-28 H vs Amed SFK 1-2; 11-21 A vs Genclerbirligi 0-1; 11-06 H vs Kasimpasa 0-2; 11-01 A vs Trabzonspor 0-2; 10-24 H vs Erzurum BB 1-3 |
| Turkish Super Lig | Genclerbirligi | 7 | 8 | 1.40 | 1.60 | 0.899 | 1.027 | 11-28 A vs Samsunspor 1-3; 11-21 H vs Gaziantep FK 1-0; 11-08 A vs Besiktas 0-3; 11-02 H vs Alanyaspor 5-0; 10-25 A vs Konyaspor 0-2 |
| Turkish Super Lig | Istanbul Basaksehir | 16 | 8 | 3.20 | 1.60 | 2.054 | 1.027 | 11-29 A vs Eyupspor 5-1; 11-23 H vs Çorum FK 4-2; 11-07 A vs Goztepe 2-1; 11-01 H vs Samsunspor 5-2; 10-26 A vs Besiktas 0-2 |
| Turkish Super Lig | Kocaelispor | 7 | 3 | 1.40 | 0.60 | 0.899 | 0.385 | 11-29 A vs Çorum FK 1-0; 11-21 H vs Fenerbahce 2-2; 11-07 A vs Eyupspor 2-0; 10-31 H vs Caykur Rizespor 0-0; 10-23 A vs Alanyaspor 2-1 |
| Turkish Super Lig | Konyaspor | 6 | 10 | 1.20 | 2.00 | 0.770 | 1.284 | 11-27 A vs Alanyaspor 2-1; 11-22 H vs Besiktas 2-4; 11-07 A vs Samsunspor 0-1; 10-30 H vs Galatasaray 0-4; 10-25 H vs Genclerbirligi 2-0 |
| Turkish Super Lig | Samsunspor | 8 | 10 | 1.60 | 2.00 | 1.027 | 1.284 | 11-28 H vs Genclerbirligi 3-1; 11-21 A vs Galatasaray 1-2; 11-07 H vs Konyaspor 1-0; 11-01 A vs Istanbul Basaksehir 2-5; 10-24 H vs Amed SFK 1-2 |
| Turkish Super Lig | Trabzonspor | 10 | 3 | 2.00 | 0.60 | 1.284 | 0.385 | 11-30 A vs Goztepe 1-0; 11-22 H vs Eyupspor 1-0; 11-08 A vs Alanyaspor 2-0; 11-01 H vs Gaziantep FK 2-0; 10-26 A vs Caykur Rizespor 4-3 |
| Turkish Super Lig | Çorum FK | 5 | 13 | 1.00 | 2.60 | 0.642 | 1.669 | 11-29 H vs Kocaelispor 0-1; 11-23 A vs Istanbul Basaksehir 2-4; 11-08 H vs Fenerbahce 0-5; 10-31 A vs Erzurum BB 3-1; 10-25 A vs Goztepe 0-2 |
| MLS | Charlotte FC | 15 | 5 | 3.00 | 1.00 | 2.125 | 0.708 | 11-28 H vs Chicago Fire FC 2-1; 11-22 A vs Chicago Fire FC 2-1; 11-07 A vs Inter Miami CF 3-3; 10-31 H vs Orlando City SC 4-0; 10-28 H vs CF Montréal 4-0 |
| MLS | Columbus Crew | 13 | 3 | 2.60 | 0.60 | 1.842 | 0.425 | 11-28 H vs Inter Miami CF 1-0; 11-21 A vs Inter Miami CF 3-0; 11-07 A vs Chicago Fire FC 4-3; 10-31 H vs D.C. United 3-0; 10-29 A vs FC Dallas 2-0 |
| MLS | FC Cincinnati | 6 | 3 | 1.20 | 0.60 | 0.850 | 0.425 | 11-28 H vs Nashville SC 1-0; 11-22 A vs Nashville SC 1-0; 11-20 A vs Orlando City SC 3-1; 11-07 H vs Nashville SC 0-2; 10-31 H vs Philadelphia Union 1-0 |
| MLS | FC Dallas | 10 | 4 | 2.00 | 0.80 | 1.417 | 0.567 | 11-21 H vs Portland Timbers 3-0; 11-08 H vs Colorado Rapids 3-1; 10-31 A vs Sporting Kansas City 1-1; 10-29 H vs Columbus Crew 0-2; 10-25 H vs San Jose Earthquakes 3-0 |
| MLS | New England Revolution | 5 | 5 | 1.00 | 1.00 | 0.708 | 0.708 | 12-03 H vs Philadelphia Union 2-1; 11-28 A vs Philadelphia Union 0-1; 11-21 H vs Philadelphia Union 2-0; 11-07 A vs Orlando City SC 0-1; 11-02 H vs Inter Miami CF 1-2 |
| MLS | San Jose Earthquakes | 10 | 9 | 2.00 | 1.80 | 1.417 | 1.275 | 12-03 H vs Houston Dynamo FC 3-1; 11-28 A vs Houston Dynamo FC 2-3; 11-25 H vs Houston Dynamo FC 2-1; 11-08 A vs Minnesota United FC 1-3; 10-31 H vs Real Salt Lake 2-1 |
| MLS | St. Louis CITY SC | 6 | 7 | 1.20 | 1.40 | 0.850 | 0.992 | 12-03 H vs LAFC 1-0; 11-29 A vs LAFC 1-4; 11-24 H vs LAFC 3-2; 11-08 A vs Houston Dynamo FC 1-0; 10-31 H vs San Diego FC 0-1 |
| MLS | Vancouver Whitecaps | 14 | 2 | 2.80 | 0.40 | 1.983 | 0.283 | 11-28 A vs Real Salt Lake 1-0; 11-23 H vs Real Salt Lake 2-0; 11-07 A vs CF Montréal 2-0; 11-01 H vs Seattle Sounders FC 5-1; 10-29 H vs San Diego FC 4-1 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261107, 20261108, 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129 | 14 | 19 | 14 | 2.357 | 1.357 | 1.000 | 1.179 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261120, 20261121, 20261124, 20261125, 20261127, 20261128, 20261129, 20261201, 20261202 | 16 | 25 | 11 | 2.250 | 1.562 | 0.688 | 1.125 |
| Danish Superliga | 20261106, 20261107, 20261108, 20261120, 20261122, 20261123, 20261127, 20261129, 20261130 | 18 | 25 | 25 | 2.778 | 1.389 | 1.389 | 1.389 |
| Premier League | 20261108, 20261121, 20261122, 20261123, 20261127, 20261128, 20261129, 20261201, 20261202 | 34 | 58 | 43 | 2.971 | 1.706 | 1.265 | 1.485 |
| LaLiga | 20261120, 20261121, 20261122, 20261123, 20261127, 20261128, 20261129, 20261130, 20261202 | 22 | 28 | 43 | 3.227 | 1.273 | 1.955 | 1.614 |
| Ligue 1 | 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261127, 20261128, 20261129 | 27 | 39 | 40 | 2.926 | 1.444 | 1.481 | 1.463 |
| Bundesliga | 20261106, 20261107, 20261108, 20261120, 20261121, 20261122, 20261127, 20261128, 20261129 | 27 | 56 | 35 | 3.370 | 2.074 | 1.296 | 1.685 |
| Greek Super League | 20261101, 20261102, 20261107, 20261108, 20261121, 20261122, 20261123, 20261128, 20261129 | 27 | 43 | 26 | 2.556 | 1.593 | 0.963 | 1.278 |
| Serie A | 20261107, 20261108, 20261121, 20261122, 20261123, 20261127, 20261128, 20261129, 20261130 | 29 | 53 | 27 | 2.759 | 1.828 | 0.931 | 1.379 |
| Liga MX | 20261114, 20261120, 20261121, 20261122, 20261125, 20261126, 20261128, 20261129, 20261202 | 19 | 26 | 24 | 2.632 | 1.368 | 1.263 | 1.316 |
| Eredivisie | 20261101, 20261106, 20261107, 20261108, 20261121, 20261122, 20261127, 20261128, 20261129 | 31 | 55 | 70 | 4.032 | 1.774 | 2.258 | 2.016 |
| Portuguese Primeira Liga | 20261101, 20261102, 20261106, 20261107, 20261108, 20261127, 20261128, 20261129, 20261130 | 23 | 29 | 21 | 2.174 | 1.261 | 0.913 | 1.087 |
| Turkish Super Lig | 20261107, 20261108, 20261121, 20261122, 20261123, 20261127, 20261128, 20261129, 20261130 | 26 | 38 | 43 | 3.115 | 1.462 | 1.654 | 1.558 |
| MLS | 20261107, 20261119, 20261121, 20261122, 20261123, 20261124, 20261127, 20261128, 20261202 | 34 | 56 | 40 | 2.824 | 1.647 | 1.176 | 1.412 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-04 al 2026-12-06: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 184 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 92 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
