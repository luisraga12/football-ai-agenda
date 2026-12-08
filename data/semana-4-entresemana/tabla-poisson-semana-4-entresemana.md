# Tabla de probabilidades Poisson — Semana 4 entre semana (Football AI Agenda)

**Partidos:** 2026-12-08 al 2026-12-10, horas de Monterrey (CST). **Fuente de datos:** ESPN, API pública sin clave.
**Método:** modelo Poisson con goles esperados (xG) por equipo, distribución completa (0–20 goles), P(1)/P(X)/P(2) suman 100%.
**Fecha de cálculo:** 2026-12-07. Últimos 5 partidos por equipo: partidos de liga completados hasta el 2026-12-07.

## (a) Tabla de los 42 partidos

| Fecha | Hora (CST) | Liga | Local | Visitante | xG local | xG visit. | P(1) | P(X) | P(2) | P(+2.5) | P(ambos anotan) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-08 | 11:45 | Champions League | Viking FK | Feyenoord Rotterdam | 2.66 | 0.99 | 72.9% | 15.5% | 11.6% | 70.6% | 58.4% |
| 2026-12-08 | 11:45 | Champions League | Villarreal | Sabah FK | 3.10 | 1.44 | 70.6% | 14.7% | 14.8% | 83.2% | 72.9% |
| 2026-12-08 | 14:00 | Champions League | AEK Athens | Galatasaray | 1.11 | 2.23 | 17.8% | 19.5% | 62.6% | 64.7% | 59.8% |
| 2026-12-08 | 14:00 | Champions League | AS Roma | Sporting CP | 1.77 | 2.06 | 33.9% | 21.0% | 45.1% | 73.7% | 72.4% |
| 2026-12-08 | 14:00 | Champions League | Aston Villa | Paris Saint-Germain | 2.07 | 3.17 | 23.8% | 16.1% | 60.1% | 89.4% | 83.7% |
| 2026-12-08 | 14:00 | Champions League | Barcelona | Manchester City | 3.99 | 2.02 | 72.6% | 12.3% | 15.1% | 93.8% | 85.1% |
| 2026-12-08 | 14:00 | Champions League | Bayern Munich | Slavia Prague | 3.20 | 0.72 | 84.9% | 10.0% | 5.1% | 75.0% | 49.3% |
| 2026-12-08 | 14:00 | Champions League | Manchester United | RB Leipzig | 2.96 | 1.65 | 64.4% | 16.2% | 19.4% | 83.8% | 76.6% |
| 2026-12-08 | 14:00 | Champions League | Napoli | Club Brugge | 1.97 | 2.95 | 24.9% | 17.0% | 58.2% | 86.8% | 81.5% |
| 2026-12-08 | 19:15 | Colombian Primera A | América de Cali | Atlético Bucaramanga | 2.18 | 1.09 | 62.2% | 19.8% | 18.0% | 63.5% | 58.9% |
| 2026-12-08 | 19:15 | Colombian Primera A | Millonarios | Deportivo Cali | 2.04 | 0.20 | 81.7% | 15.4% | 2.9% | 39.0% | 15.9% |
| 2026-12-09 | 11:45 | Champions League | Real Betis | Como | 1.48 | 2.47 | 22.0% | 18.7% | 59.4% | 75.5% | 70.7% |
| 2026-12-09 | 11:45 | Champions League | Slovan Bratislava | Shakhtar Donetsk | 0.12 | 1.57 | 2.7% | 22.2% | 75.1% | 24.0% | 9.2% |
| 2026-12-09 | 13:00 | LaLiga | Rayo Vallecano | Athletic Club | 0.75 | 0.59 | 35.4% | 39.1% | 25.5% | 15.2% | 23.5% |
| 2026-12-09 | 14:00 | Champions League | Arsenal | Real Madrid | 1.77 | 1.48 | 44.7% | 22.9% | 32.4% | 63.2% | 64.2% |
| 2026-12-09 | 14:00 | Champions League | Borussia Dortmund | Internazionale | 1.18 | 1.24 | 34.9% | 27.5% | 37.5% | 43.5% | 49.2% |
| 2026-12-09 | 14:00 | Champions League | LASK Linz | Fenerbahce | 2.71 | 1.44 | 64.3% | 17.1% | 18.6% | 78.3% | 71.3% |
| 2026-12-09 | 14:00 | Champions League | Lens | Bodo/Glimt | 1.11 | 1.96 | 21.1% | 21.8% | 57.1% | 59.1% | 57.5% |
| 2026-12-09 | 14:00 | Champions League | Liverpool | FC Porto | 2.93 | 1.44 | 67.9% | 15.7% | 16.3% | 81.2% | 72.3% |
| 2026-12-09 | 14:00 | Champions League | PSV Eindhoven | Atlético Madrid | 0.49 | 1.11 | 16.3% | 32.7% | 51.0% | 21.8% | 26.1% |
| 2026-12-09 | 14:00 | Champions League | VfB Stuttgart | Lille | 1.90 | 0.74 | 64.8% | 21.3% | 13.9% | 49.1% | 44.5% |
| 2026-12-09 | 18:30 | Colombian Primera A | Atlético Nacional | Once Caldas | 1.36 | 0.20 | 67.6% | 27.1% | 5.3% | 20.8% | 13.6% |
| 2026-12-09 | 18:30 | Colombian Primera A | Independiente Santa Fe | Independiente Medellín | 1.36 | 0.36 | 62.5% | 27.8% | 9.8% | 25.0% | 22.7% |
| 2026-12-10 | 11:45 | Europa League | AZ Alkmaar | SK Sturm Graz | 2.53 | 0.62 | 78.9% | 14.2% | 7.0% | 60.8% | 42.4% |
| 2026-12-10 | 11:45 | Europa League | Anderlecht | TSG Hoffenheim | 1.61 | 0.93 | 53.4% | 25.0% | 21.7% | 46.5% | 48.3% |
| 2026-12-10 | 11:45 | Europa League | Ararat-Armenia | NEC Nijmegen | 1.02 | 4.53 | 3.4% | 5.7% | 90.9% | 91.4% | 63.3% |
| 2026-12-10 | 11:45 | Europa League | Hapoel Be'er | Juventus | 0.26 | 3.86 | 0.7% | 3.7% | 95.6% | 77.8% | 22.0% |
| 2026-12-10 | 11:45 | Europa League | Jagiellonia Bialystok | Crystal Palace | 0.89 | 2.26 | 13.4% | 18.3% | 68.3% | 61.1% | 52.9% |
| 2026-12-10 | 11:45 | Europa League | Marseille | Celta Vigo | 0.61 | 0.77 | 26.0% | 38.4% | 35.6% | 16.3% | 24.6% |
| 2026-12-10 | 11:45 | Europa League | NK Celje | Olympiacos | 0.64 | 1.39 | 17.1% | 27.7% | 55.2% | 33.0% | 35.4% |
| 2026-12-10 | 11:45 | Europa League | Omonia Nicosia | Celtic | 2.14 | 2.26 | 38.0% | 19.6% | 42.4% | 81.6% | 79.1% |
| 2026-12-10 | 11:45 | Europa League | Stade Rennais | Dinamo Zagreb | 0.77 | 0.77 | 31.7% | 36.2% | 32.1% | 20.0% | 28.8% |
| 2026-12-10 | 14:00 | Europa League | AC Milan | Sunderland | 1.02 | 1.16 | 31.9% | 29.2% | 38.8% | 37.1% | 43.8% |
| 2026-12-10 | 14:00 | Europa League | AFC Bournemouth | Viktoria Plzen | 2.32 | 0.54 | 77.6% | 15.5% | 6.9% | 54.5% | 37.6% |
| 2026-12-10 | 14:00 | Europa League | Bayer Leverkusen | Besiktas | 2.30 | 0.33 | 82.1% | 13.9% | 4.0% | 48.9% | 25.6% |
| 2026-12-10 | 14:00 | Europa League | Benfica | OFI Crete | 2.32 | 1.08 | 65.1% | 18.6% | 16.3% | 66.1% | 59.6% |
| 2026-12-10 | 14:00 | Europa League | Lech Poznan | Ferencvaros | 0.31 | 3.96 | 0.9% | 3.7% | 95.4% | 79.8% | 25.9% |
| 2026-12-10 | 14:00 | Europa League | Levski Sofia | Lillestrom | 1.02 | 0.21 | 56.8% | 35.8% | 7.4% | 12.6% | 11.9% |
| 2026-12-10 | 14:00 | Europa League | Lyon | Union St.-Gilloise | 0.61 | 2.16 | 9.1% | 17.7% | 73.2% | 52.4% | 40.5% |
| 2026-12-10 | 14:00 | Europa League | RB Salzburg | Sparta Prague | 1.28 | 1.65 | 29.7% | 24.2% | 46.1% | 55.9% | 58.2% |
| 2026-12-10 | 14:00 | Europa League | Real Sociedad | Torreense | 2.81 | 1.23 | 70.1% | 15.7% | 14.2% | 76.8% | 66.6% |
| 2026-12-10 | 20:00 | Liga MX | Cruz Azul | Guadalajara | 1.24 | 0.97 | 42.6% | 28.7% | 28.7% | 38.1% | 44.1% |

Promedios de la tabla: xG local 1.66, xG visitante 1.52; P(1) media 43.9%, P(X) media 20.6%, P(2) media 35.6%.

## (b) Tabla de cálculo por equipo (últimos 5 partidos de liga)

GF = goles a favor, GA = goles en contra en los últimos 5. Ataque = (GF/5) / prom. por equipo de la liga; defensa = (GA/5) / prom. por equipo de la liga.

| Liga | Equipo | GF (5) | GA (5) | GF/partido | GA/partido | Ataque | Defensa | Últimos 5 (fecha, H/A, rival, marcador desde el equipo) |
|---|---|---|---|---|---|---|---|---|
| Colombian Primera A | América de Cali | 6 | 6 | 1.20 | 1.20 | 0.985 | 0.985 | 12-06 A vs Deportivo Cali 2-2; 12-02 H vs Millonarios 0-1; 11-28 A vs Millonarios 0-0; 11-25 H vs Deportivo Cali 2-1; 11-20 A vs Atlético Bucaramanga 2-2 |
| Colombian Primera A | Atlético Bucaramanga | 9 | 8 | 1.80 | 1.60 | 1.477 | 1.313 | 12-06 H vs Millonarios 1-0; 12-01 H vs Deportivo Cali 4-1; 11-27 A vs Deportivo Cali 1-1; 11-24 A vs Millonarios 1-4; 11-20 H vs América de Cali 2-2 |
| Colombian Primera A | Atlético Nacional | 5 | 5 | 1.00 | 1.00 | 0.821 | 0.821 | 12-06 A vs Independiente Medellín 0-2; 12-03 H vs Independiente Santa Fe 1-1; 11-29 A vs Independiente Santa Fe 1-1; 11-26 H vs Independiente Medellín 3-1; 11-22 A vs Once Caldas 0-0 |
| Colombian Primera A | Deportivo Cali | 5 | 9 | 1.00 | 1.80 | 0.821 | 1.477 | 12-06 H vs América de Cali 2-2; 12-01 A vs Atlético Bucaramanga 1-4; 11-27 H vs Atlético Bucaramanga 1-1; 11-25 A vs América de Cali 1-2; 11-21 H vs Millonarios 0-0 |
| Colombian Primera A | Independiente Medellín | 6 | 5 | 1.20 | 1.00 | 0.985 | 0.821 | 12-06 H vs Atlético Nacional 2-0; 12-02 A vs Once Caldas 1-2; 11-29 H vs Once Caldas 1-0; 11-26 A vs Atlético Nacional 1-3; 11-20 H vs Independiente Santa Fe 1-0 |
| Colombian Primera A | Independiente Santa Fe | 6 | 3 | 1.20 | 0.60 | 0.985 | 0.492 | 12-07 A vs Once Caldas 1-0; 12-03 A vs Atlético Nacional 1-1; 11-29 H vs Atlético Nacional 1-1; 11-25 H vs Once Caldas 3-0; 11-20 A vs Independiente Medellín 0-1 |
| Colombian Primera A | Millonarios | 5 | 2 | 1.00 | 0.40 | 0.821 | 0.328 | 12-06 A vs Atlético Bucaramanga 0-1; 12-02 A vs América de Cali 1-0; 11-28 H vs América de Cali 0-0; 11-24 H vs Atlético Bucaramanga 4-1; 11-21 A vs Deportivo Cali 0-0 |
| Colombian Primera A | Once Caldas | 2 | 6 | 0.40 | 1.20 | 0.328 | 0.985 | 12-07 H vs Independiente Santa Fe 0-1; 12-02 H vs Independiente Medellín 2-1; 11-29 A vs Independiente Medellín 0-1; 11-25 A vs Independiente Santa Fe 0-3; 11-22 H vs Atlético Nacional 0-0 |
| LaLiga | Athletic Club | 8 | 7 | 1.60 | 1.40 | 0.848 | 0.742 | 12-06 H vs Real Madrid 1-1; 11-28 A vs Málaga 4-3; 11-20 H vs Espanyol 0-1; 11-07 A vs Osasuna 1-1; 11-01 H vs Real Sociedad 2-1 |
| LaLiga | Rayo Vallecano | 6 | 3 | 1.20 | 0.60 | 0.636 | 0.318 | 12-05 H vs Levante 2-1; 11-28 A vs Real Betis 1-0; 11-21 H vs Valencia 0-1; 11-08 A vs Real Sociedad 0-1; 10-31 H vs Celta Vigo 3-0 |
| Liga MX | Cruz Azul | 9 | 5 | 1.80 | 1.00 | 1.400 | 0.778 | 12-06 H vs Toluca 2-0; 12-03 A vs Toluca 1-2; 11-30 H vs León 2-2; 11-27 A vs León 4-0; 11-22 A vs Guadalajara 0-1 |
| Liga MX | Guadalajara | 7 | 4 | 1.40 | 0.80 | 1.089 | 0.622 | 12-07 H vs Monterrey 1-1; 12-04 A vs Monterrey 0-0; 11-30 H vs Pachuca 4-1; 11-27 A vs Pachuca 1-2; 11-22 H vs Cruz Azul 1-0 |
| Champions League | AEK Athens | 5 | 12 | 1.00 | 2.40 | 0.565 | 1.357 | 11-24 A vs Como 0-1; 11-04 H vs Real Madrid 2-3; 10-20 A vs Manchester City 1-5; 10-14 A vs Shakhtar Donetsk 1-3; 09-08 H vs LASK Linz 1-0 |
| Champions League | AS Roma | 12 | 10 | 2.40 | 2.00 | 1.357 | 1.131 | 11-25 A vs Paris Saint-Germain 2-2; 11-03 A vs Manchester United 2-3; 10-20 H vs Slovan Bratislava 4-0; 10-14 H vs Real Madrid 3-4; 09-10 A vs Fenerbahce 1-1 |
| Champions League | Arsenal | 9 | 4 | 1.80 | 0.80 | 1.018 | 0.452 | 11-24 H vs Borussia Dortmund 1-1; 11-04 A vs Slavia Prague 2-1; 10-21 A vs Bayern Munich 2-2; 10-13 H vs Lille 3-0; 09-09 A vs Napoli 1-0 |
| Champions League | Aston Villa | 12 | 7 | 2.40 | 1.40 | 1.357 | 0.792 | 11-24 A vs Galatasaray 0-1; 11-03 A vs Barcelona 0-3; 10-21 H vs Viking FK 3-1; 10-14 H vs Fenerbahce 6-0; 09-08 A vs Club Brugge 3-2 |
| Champions League | Atlético Madrid | 6 | 5 | 1.20 | 1.00 | 0.679 | 0.565 | 11-25 H vs Viking FK 2-0; 11-03 H vs Bayern Munich 0-2; 10-20 A vs VfB Stuttgart 1-1; 10-13 H vs Manchester United 2-0; 09-09 A vs Liverpool 1-2 |
| Champions League | Barcelona | 18 | 7 | 3.60 | 1.40 | 2.036 | 0.792 | 11-25 A vs Sabah FK 4-1; 11-03 H vs Aston Villa 3-0; 10-20 A vs Paris Saint-Germain 2-4; 10-13 A vs Galatasaray 4-1; 09-09 H vs Feyenoord Rotterdam 5-1 |
| Champions League | Bayern Munich | 13 | 7 | 2.60 | 1.40 | 1.470 | 0.792 | 11-25 A vs Lille 1-2; 11-03 A vs Atlético Madrid 2-0; 10-21 H vs Arsenal 2-2; 10-13 A vs Viking FK 3-3; 09-10 H vs Bodo/Glimt 5-0 |
| Champions League | Bodo/Glimt | 5 | 9 | 1.00 | 1.80 | 0.565 | 1.018 | 11-24 H vs LASK Linz 1-0; 11-03 H vs Lille 0-0; 10-20 A vs Napoli 3-4; 10-14 H vs Borussia Dortmund 1-0; 09-10 A vs Bayern Munich 0-5 |
| Champions League | Borussia Dortmund | 8 | 6 | 1.60 | 1.20 | 0.905 | 0.679 | 11-24 A vs Arsenal 1-1; 11-04 H vs Real Betis 2-1; 10-20 A vs Sabah FK 2-1; 10-14 A vs Bodo/Glimt 0-1; 09-08 H vs Villarreal 3-2 |
| Champions League | Club Brugge | 11 | 10 | 2.20 | 2.00 | 1.244 | 1.131 | 11-25 H vs Liverpool 0-3; 11-04 A vs PSV Eindhoven 2-1; 10-21 H vs Lens 3-0; 10-13 A vs Internazionale 4-3; 09-08 H vs Aston Villa 2-3 |
| Champions League | Como | 20 | 6 | 4.00 | 1.20 | 2.262 | 0.679 | 11-24 H vs AEK Athens 1-0; 11-04 A vs Lens 9-1; 10-21 H vs Manchester United 4-1; 10-14 A vs Feyenoord Rotterdam 2-3; 09-10 H vs RB Leipzig 4-1 |
| Champions League | FC Porto | 7 | 7 | 1.40 | 1.40 | 0.792 | 0.792 | 11-24 A vs Feyenoord Rotterdam 1-0; 11-04 H vs Napoli 4-1; 10-20 H vs PSV Eindhoven 0-1; 10-14 A vs Real Betis 2-3; 09-08 H vs Manchester City 0-2 |
| Champions League | Fenerbahce | 7 | 11 | 1.40 | 2.20 | 0.792 | 1.244 | 11-25 A vs Shakhtar Donetsk 1-0; 11-04 H vs Liverpool 3-2; 10-20 H vs Slavia Prague 2-2; 10-14 A vs Aston Villa 0-6; 09-10 H vs AS Roma 1-1 |
| Champions League | Feyenoord Rotterdam | 4 | 12 | 0.80 | 2.40 | 0.452 | 1.357 | 11-24 H vs FC Porto 0-1; 11-03 H vs Internazionale 0-3; 10-21 A vs Real Betis 0-1; 10-14 H vs Como 3-2; 09-09 A vs Barcelona 1-5 |
| Champions League | Galatasaray | 9 | 9 | 1.80 | 1.80 | 1.018 | 1.018 | 11-24 H vs Aston Villa 1-0; 11-03 H vs VfB Stuttgart 2-0; 10-21 A vs Lille 4-2; 10-13 H vs Barcelona 1-4; 09-09 A vs Sporting CP 1-3 |
| Champions League | Internazionale | 10 | 6 | 2.00 | 1.20 | 1.131 | 0.679 | 11-25 H vs VfB Stuttgart 2-0; 11-03 A vs Feyenoord Rotterdam 3-0; 10-21 H vs Shakhtar Donetsk 1-0; 10-13 H vs Club Brugge 3-4; 09-08 A vs Real Madrid 1-2 |
| Champions League | LASK Linz | 10 | 10 | 2.00 | 2.00 | 1.131 | 1.131 | 11-24 A vs Bodo/Glimt 0-1; 11-03 H vs Slovan Bratislava 4-0; 10-21 A vs Sporting CP 3-2; 10-14 H vs Liverpool 3-6; 09-08 A vs AEK Athens 0-1 |
| Champions League | Lens | 5 | 19 | 1.00 | 3.80 | 0.565 | 2.149 | 11-24 A vs RB Leipzig 1-3; 11-04 H vs Como 1-9; 10-21 A vs Club Brugge 0-3; 10-13 H vs Sporting CP 0-2; 09-10 A vs Slavia Prague 3-2 |
| Champions League | Lille | 6 | 11 | 1.20 | 2.20 | 0.679 | 1.244 | 11-25 H vs Bayern Munich 2-1; 11-03 A vs Bodo/Glimt 0-0; 10-21 H vs Galatasaray 2-4; 10-13 A vs Arsenal 0-3; 09-08 H vs Real Betis 2-3 |
| Champions League | Liverpool | 17 | 10 | 3.40 | 2.00 | 1.923 | 1.131 | 11-25 A vs Club Brugge 3-0; 11-04 A vs Fenerbahce 2-3; 10-20 H vs Villarreal 4-3; 10-14 A vs LASK Linz 6-3; 09-09 H vs Atlético Madrid 2-1 |
| Champions League | Manchester City | 14 | 9 | 2.80 | 1.80 | 1.583 | 1.018 | 11-24 H vs Napoli 2-2; 11-04 A vs RB Leipzig 3-2; 10-20 H vs AEK Athens 5-1; 10-14 H vs Paris Saint-Germain 2-4; 09-08 A vs FC Porto 2-0 |
| Champions League | Manchester United | 10 | 10 | 2.00 | 2.00 | 1.131 | 1.131 | 11-25 A vs Sporting CP 2-2; 11-03 H vs AS Roma 3-2; 10-21 A vs Como 1-4; 10-13 A vs Atlético Madrid 0-2; 09-10 H vs Sabah FK 4-0 |
| Champions League | Napoli | 8 | 13 | 1.60 | 2.60 | 0.905 | 1.470 | 11-24 A vs Manchester City 2-2; 11-04 A vs FC Porto 1-4; 10-20 H vs Bodo/Glimt 4-3; 10-13 A vs Villarreal 1-3; 09-09 H vs Arsenal 0-1 |
| Champions League | PSV Eindhoven | 4 | 9 | 0.80 | 1.80 | 0.452 | 1.018 | 11-24 A vs Real Madrid 1-5; 11-04 H vs Club Brugge 1-2; 10-20 A vs FC Porto 1-0; 10-13 A vs RB Leipzig 0-1; 09-10 H vs Shakhtar Donetsk 1-1 |
| Champions League | Paris Saint-Germain | 22 | 7 | 4.40 | 1.40 | 2.488 | 0.792 | 11-25 H vs AS Roma 2-2; 11-03 A vs Villarreal 6-0; 10-20 H vs Barcelona 4-2; 10-14 A vs Manchester City 4-2; 09-09 H vs Slovan Bratislava 6-1 |
| Champions League | RB Leipzig | 8 | 12 | 1.60 | 2.40 | 0.905 | 1.357 | 11-24 H vs Lens 3-1; 11-04 H vs Manchester City 2-3; 10-21 A vs Real Madrid 1-4; 10-13 H vs PSV Eindhoven 1-0; 09-10 A vs Como 1-4 |
| Champions League | Real Betis | 10 | 6 | 2.00 | 1.20 | 1.131 | 0.679 | 11-24 A vs Slovan Bratislava 2-0; 11-04 A vs Borussia Dortmund 1-2; 10-21 H vs Feyenoord Rotterdam 1-0; 10-14 H vs FC Porto 3-2; 09-08 A vs Lille 3-2 |
| Champions League | Real Madrid | 18 | 8 | 3.60 | 1.60 | 2.036 | 0.905 | 11-24 H vs PSV Eindhoven 5-1; 11-04 A vs AEK Athens 3-2; 10-21 H vs RB Leipzig 4-1; 10-14 A vs AS Roma 4-3; 09-08 H vs Internazionale 2-1 |
| Champions League | Sabah FK | 5 | 14 | 1.00 | 2.80 | 0.565 | 1.583 | 11-25 H vs Barcelona 1-4; 11-04 A vs Viking FK 1-4; 10-20 H vs Borussia Dortmund 1-2; 10-13 H vs Slavia Prague 2-0; 09-10 A vs Manchester United 0-4 |
| Champions League | Shakhtar Donetsk | 4 | 5 | 0.80 | 1.00 | 0.452 | 0.565 | 11-25 H vs Fenerbahce 0-1; 11-03 H vs Sporting CP 0-1; 10-21 A vs Internazionale 0-1; 10-14 H vs AEK Athens 3-1; 09-10 A vs PSV Eindhoven 1-1 |
| Champions League | Slavia Prague | 5 | 10 | 1.00 | 2.00 | 0.565 | 1.131 | 11-25 H vs Villarreal 0-1; 11-04 H vs Arsenal 1-2; 10-20 A vs Fenerbahce 2-2; 10-13 A vs Sabah FK 0-2; 09-10 H vs Lens 2-3 |
| Champions League | Slovan Bratislava | 1 | 19 | 0.20 | 3.80 | 0.113 | 2.149 | 11-24 H vs Real Betis 0-2; 11-03 A vs LASK Linz 0-4; 10-20 A vs AS Roma 0-4; 10-14 H vs VfB Stuttgart 0-3; 09-09 A vs Paris Saint-Germain 1-6 |
| Champions League | Sporting CP | 10 | 6 | 2.00 | 1.20 | 1.131 | 0.679 | 11-25 H vs Manchester United 2-2; 11-03 A vs Shakhtar Donetsk 1-0; 10-21 H vs LASK Linz 2-3; 10-13 A vs Lens 2-0; 09-09 H vs Galatasaray 3-1 |
| Champions League | VfB Stuttgart | 7 | 6 | 1.40 | 1.20 | 0.792 | 0.679 | 11-25 A vs Internazionale 0-2; 11-03 A vs Galatasaray 0-2; 10-20 H vs Atlético Madrid 1-1; 10-14 A vs Slovan Bratislava 3-0; 09-09 H vs Viking FK 3-1 |
| Champions League | Viking FK | 9 | 12 | 1.80 | 2.40 | 1.018 | 1.357 | 11-25 A vs Atlético Madrid 0-2; 11-04 H vs Sabah FK 4-1; 10-21 A vs Aston Villa 1-3; 10-13 H vs Bayern Munich 3-3; 09-09 A vs VfB Stuttgart 1-3 |
| Champions League | Villarreal | 9 | 14 | 1.80 | 2.80 | 1.018 | 1.583 | 11-25 A vs Slavia Prague 1-0; 11-03 H vs Paris Saint-Germain 0-6; 10-20 A vs Liverpool 3-4; 10-13 H vs Napoli 3-1; 09-08 A vs Borussia Dortmund 2-3 |
| Europa League | AC Milan | 8 | 9 | 1.60 | 1.80 | 1.025 | 1.153 | 11-26 A vs Olympiacos 4-2; 11-05 H vs Ferencvaros 0-2; 10-22 A vs AFC Bournemouth 0-3; 10-15 A vs RB Salzburg 4-0; 09-16 H vs Benfica 0-2 |
| Europa League | AFC Bournemouth | 13 | 3 | 2.60 | 0.60 | 1.665 | 0.384 | 11-26 A vs Celta Vigo 2-1; 11-05 A vs Sparta Prague 3-1; 10-22 H vs AC Milan 3-0; 10-15 H vs SK Sturm Graz 3-0; 09-17 A vs Real Sociedad 2-1 |
| Europa League | AZ Alkmaar | 11 | 6 | 2.20 | 1.20 | 1.409 | 0.768 | 11-26 A vs Sparta Prague 4-2; 11-05 H vs Juventus 1-2; 10-22 A vs Ararat-Armenia 4-0; 10-15 H vs Hapoel Be'er 2-1; 09-16 A vs Sunderland 0-1 |
| Europa League | Anderlecht | 9 | 4 | 1.80 | 0.80 | 1.153 | 0.512 | 11-26 A vs OFI Crete 3-1; 11-05 H vs RB Salzburg 2-0; 10-22 A vs Jagiellonia Bialystok 3-0; 10-15 A vs Dinamo Zagreb 0-1; 09-16 H vs Lyon 1-2 |
| Europa League | Ararat-Armenia | 4 | 16 | 0.80 | 3.20 | 0.512 | 2.049 | 11-26 A vs RB Salzburg 0-2; 11-05 A vs Torreense 2-3; 10-22 H vs AZ Alkmaar 0-4; 10-15 A vs Jagiellonia Bialystok 1-3; 09-16 H vs Sparta Prague 1-4 |
| Europa League | Bayer Leverkusen | 10 | 1 | 2.00 | 0.20 | 1.281 | 0.128 | 11-26 A vs Dinamo Zagreb 2-0; 11-05 H vs Marseille 0-1; 10-22 A vs OFI Crete 2-0; 10-15 A vs Lech Poznan 4-0; 09-16 H vs NK Celje 2-0 |
| Europa League | Benfica | 13 | 7 | 2.60 | 1.40 | 1.665 | 0.896 | 11-26 A vs Viktoria Plzen 0-4; 11-05 H vs Lech Poznan 3-1; 10-22 A vs Omonia Nicosia 4-1; 10-15 H vs Celtic 4-1; 09-16 A vs AC Milan 2-0 |
| Europa League | Besiktas | 13 | 9 | 2.60 | 1.80 | 1.665 | 1.153 | 11-26 H vs Hapoel Be'er 2-1; 11-05 A vs Celtic 2-3; 10-22 H vs Crystal Palace 2-2; 10-15 A vs TSG Hoffenheim 3-2; 09-17 H vs Marseille 4-1 |
| Europa League | Celta Vigo | 5 | 8 | 1.00 | 1.60 | 0.640 | 1.025 | 11-26 H vs AFC Bournemouth 1-2; 11-05 H vs Union St.-Gilloise 1-2; 10-22 A vs Celtic 2-1; 10-15 H vs Juventus 1-2; 09-16 A vs Omonia Nicosia 0-1 |
| Europa League | Celtic | 8 | 12 | 1.60 | 2.40 | 1.025 | 1.537 | 11-26 A vs Torreense 2-1; 11-05 H vs Besiktas 3-2; 10-22 H vs Celta Vigo 1-2; 10-15 A vs Benfica 1-4; 09-17 H vs Ferencvaros 1-3 |
| Europa League | Crystal Palace | 11 | 7 | 2.20 | 1.40 | 1.409 | 0.896 | 11-26 H vs Real Sociedad 2-1; 11-05 H vs TSG Hoffenheim 1-1; 10-22 A vs Besiktas 2-2; 10-15 A vs Lyon 2-3; 09-17 H vs Lech Poznan 4-0 |
| Europa League | Dinamo Zagreb | 5 | 6 | 1.00 | 1.20 | 0.640 | 0.768 | 11-26 H vs Bayer Leverkusen 0-2; 11-05 A vs Sunderland 2-0; 10-22 H vs NEC Nijmegen 2-4; 10-15 H vs Anderlecht 1-0; 09-16 A vs Hapoel Be'er 0-0 |
| Europa League | Ferencvaros | 11 | 3 | 2.20 | 0.60 | 1.409 | 0.384 | 11-26 H vs NK Celje 0-0; 11-05 A vs AC Milan 2-0; 10-22 H vs Torreense 4-1; 10-15 H vs Viktoria Plzen 2-1; 09-17 A vs Celtic 3-1 |
| Europa League | Hapoel Be'er | 2 | 10 | 0.40 | 2.00 | 0.256 | 1.281 | 11-26 A vs Besiktas 1-2; 11-05 H vs OFI Crete 0-2; 10-22 A vs Union St.-Gilloise 0-4; 10-15 A vs AZ Alkmaar 1-2; 09-16 H vs Dinamo Zagreb 0-0 |
| Europa League | Jagiellonia Bialystok | 5 | 8 | 1.00 | 1.60 | 0.640 | 1.025 | 11-26 A vs Sunderland 1-1; 11-05 A vs Levski Sofia 0-1; 10-22 H vs Anderlecht 0-3; 10-15 H vs Ararat-Armenia 3-1; 09-16 A vs Olympiacos 1-2 |
| Europa League | Juventus | 15 | 5 | 3.00 | 1.00 | 1.921 | 0.640 | 11-26 H vs Omonia Nicosia 4-1; 11-05 A vs AZ Alkmaar 2-1; 10-22 H vs Stade Rennais 2-2; 10-15 A vs Celta Vigo 2-1; 09-17 H vs NEC Nijmegen 5-0 |
| Europa League | Lech Poznan | 4 | 14 | 0.80 | 2.80 | 0.512 | 1.793 | 11-26 A vs Union St.-Gilloise 2-2; 11-05 A vs Benfica 1-3; 10-22 H vs Sunderland 1-1; 10-15 H vs Bayer Leverkusen 0-4; 09-17 A vs Crystal Palace 0-4 |
| Europa League | Levski Sofia | 4 | 4 | 0.80 | 0.80 | 0.512 | 0.512 | 11-26 A vs Marseille 0-1; 11-05 H vs Jagiellonia Bialystok 1-0; 10-22 A vs Viktoria Plzen 2-1; 10-15 A vs NEC Nijmegen 1-1; 09-17 H vs RB Salzburg 0-1 |
| Europa League | Lillestrom | 2 | 10 | 0.40 | 2.00 | 0.256 | 1.281 | 11-26 A vs Lyon 0-0; 11-05 H vs Viktoria Plzen 0-1; 10-22 H vs Real Sociedad 0-6; 10-15 A vs Sparta Prague 1-1; 09-17 H vs Torreense 1-2 |
| Europa League | Lyon | 6 | 7 | 1.20 | 1.40 | 0.768 | 0.896 | 11-26 H vs Lillestrom 0-0; 11-05 A vs Real Sociedad 1-1; 10-22 A vs TSG Hoffenheim 0-3; 10-15 H vs Crystal Palace 3-2; 09-16 A vs Anderlecht 2-1 |
| Europa League | Marseille | 3 | 6 | 0.60 | 1.20 | 0.384 | 0.768 | 11-26 H vs Levski Sofia 1-0; 11-05 A vs Bayer Leverkusen 1-0; 10-22 A vs SK Sturm Graz 0-1; 10-15 H vs Olympiacos 0-1; 09-17 A vs Besiktas 1-4 |
| Europa League | NEC Nijmegen | 11 | 10 | 2.20 | 2.00 | 1.409 | 1.281 | 11-26 H vs Stade Rennais 3-1; 11-05 H vs Omonia Nicosia 3-1; 10-22 A vs Dinamo Zagreb 4-2; 10-15 H vs Levski Sofia 1-1; 09-17 A vs Juventus 0-5 |
| Europa League | NK Celje | 5 | 9 | 1.00 | 1.80 | 0.640 | 1.153 | 11-26 A vs Ferencvaros 0-0; 11-05 A vs SK Sturm Graz 3-2; 10-22 H vs RB Salzburg 2-2; 10-15 H vs Omonia Nicosia 0-3; 09-16 A vs Bayer Leverkusen 0-2 |
| Europa League | OFI Crete | 6 | 7 | 1.20 | 1.40 | 0.768 | 0.896 | 11-26 H vs Anderlecht 1-3; 11-05 A vs Hapoel Be'er 2-0; 10-22 H vs Bayer Leverkusen 0-2; 10-15 A vs Stade Rennais 1-2; 09-17 H vs TSG Hoffenheim 2-0 |
| Europa League | Olympiacos | 6 | 5 | 1.20 | 1.00 | 0.768 | 0.640 | 11-26 H vs AC Milan 2-4; 11-04 A vs Stade Rennais 0-0; 10-22 H vs Sparta Prague 1-0; 10-15 A vs Marseille 1-0; 09-16 H vs Jagiellonia Bialystok 2-1 |
| Europa League | Omonia Nicosia | 7 | 11 | 1.40 | 2.20 | 0.896 | 1.409 | 11-26 A vs Juventus 1-4; 11-05 A vs NEC Nijmegen 1-3; 10-22 H vs Benfica 1-4; 10-15 A vs NK Celje 3-0; 09-16 H vs Celta Vigo 1-0 |
| Europa League | RB Salzburg | 5 | 8 | 1.00 | 1.60 | 0.640 | 1.025 | 11-26 H vs Ararat-Armenia 2-0; 11-05 A vs Anderlecht 0-2; 10-22 A vs NK Celje 2-2; 10-15 H vs AC Milan 0-4; 09-17 A vs Levski Sofia 1-0 |
| Europa League | Real Sociedad | 10 | 6 | 2.00 | 1.20 | 1.281 | 0.768 | 11-26 A vs Crystal Palace 1-2; 11-05 H vs Lyon 1-1; 10-22 A vs Lillestrom 6-0; 10-15 A vs Union St.-Gilloise 1-1; 09-17 H vs AFC Bournemouth 1-2 |
| Europa League | SK Sturm Graz | 4 | 9 | 0.80 | 1.80 | 0.512 | 1.153 | 11-26 A vs TSG Hoffenheim 1-3; 11-05 H vs NK Celje 2-3; 10-22 H vs Marseille 1-0; 10-15 A vs AFC Bournemouth 0-3; 09-16 H vs Stade Rennais 0-0 |
| Europa League | Sparta Prague | 8 | 10 | 1.60 | 2.00 | 1.025 | 1.281 | 11-26 H vs AZ Alkmaar 2-4; 11-05 H vs AFC Bournemouth 1-3; 10-22 A vs Olympiacos 0-1; 10-15 H vs Lillestrom 1-1; 09-16 A vs Ararat-Armenia 4-1 |
| Europa League | Stade Rennais | 5 | 6 | 1.00 | 1.20 | 0.640 | 0.768 | 11-26 A vs NEC Nijmegen 1-3; 11-04 H vs Olympiacos 0-0; 10-22 A vs Juventus 2-2; 10-15 H vs OFI Crete 2-1; 09-16 A vs SK Sturm Graz 0-0 |
| Europa League | Sunderland | 5 | 5 | 1.00 | 1.00 | 0.640 | 0.640 | 11-26 H vs Jagiellonia Bialystok 1-1; 11-05 H vs Dinamo Zagreb 0-2; 10-22 A vs Lech Poznan 1-1; 10-15 A vs Torreense 2-1; 09-16 H vs AZ Alkmaar 1-0 |
| Europa League | TSG Hoffenheim | 9 | 7 | 1.80 | 1.40 | 1.153 | 0.896 | 11-26 H vs SK Sturm Graz 3-1; 11-05 A vs Crystal Palace 1-1; 10-22 H vs Lyon 3-0; 10-15 H vs Besiktas 2-3; 09-17 A vs OFI Crete 0-2 |
| Europa League | Torreense | 8 | 11 | 1.60 | 2.20 | 1.025 | 1.409 | 11-26 H vs Celtic 1-2; 11-05 H vs Ararat-Armenia 3-2; 10-22 A vs Ferencvaros 1-4; 10-15 H vs Sunderland 1-2; 09-17 A vs Lillestrom 2-1 |
| Europa League | Union St.-Gilloise | 12 | 4 | 2.40 | 0.80 | 1.537 | 0.512 | 11-26 H vs Lech Poznan 2-2; 11-05 A vs Celta Vigo 2-1; 10-22 H vs Hapoel Be'er 4-0; 10-15 H vs Real Sociedad 1-1; 09-17 A vs Viktoria Plzen 3-0 |
| Europa League | Viktoria Plzen | 7 | 7 | 1.40 | 1.40 | 0.896 | 0.896 | 11-26 H vs Benfica 4-0; 11-05 A vs Lillestrom 1-0; 10-22 H vs Levski Sofia 1-2; 10-15 A vs Ferencvaros 1-2; 09-17 H vs Union St.-Gilloise 0-3 |

## (c) Promedios de liga usados y cómo se calcularon

Los promedios se calcularon desde los scoreboards de las últimas ~3 jornadas completadas antes del cutoff (partidos con STATUS_FULL_TIME). El endpoint de posiciones (standings) de ESPN devuelve 404, por eso se usan scoreboards.

| Liga | Jornadas usadas (fechas) | Partidos | Goles local | Goles visitante | Prom. goles/partido | Prom. local | Prom. visitante | Prom. por equipo |
|---|---|---|---|---|---|---|---|---|
| Argentine Liga Profesional de Fútbol | 20261108, 20261120, 20261121, 20261122, 20261123, 20261125, 20261128, 20261129, 20261206 | 10 | 20 | 9 | 2.900 | 2.000 | 0.900 | 1.450 |
| Brazilian Serie A | 20261122, 20261123, 20261124, 20261125, 20261126, 20261127, 20261128, 20261129, 20261202 | 27 | 45 | 32 | 2.852 | 1.667 | 1.185 | 1.426 |
| Colombian Primera A | 20261124, 20261125, 20261127, 20261128, 20261129, 20261201, 20261202, 20261205, 20261206 | 16 | 27 | 12 | 2.438 | 1.688 | 0.750 | 1.219 |
| Danish Superliga | 20261108, 20261120, 20261122, 20261123, 20261127, 20261129, 20261130, 20261205, 20261206 | 21 | 32 | 30 | 2.952 | 1.524 | 1.429 | 1.476 |
| Premier League | 20261123, 20261127, 20261128, 20261129, 20261201, 20261202, 20261203, 20261205, 20261206 | 31 | 48 | 38 | 2.774 | 1.548 | 1.226 | 1.387 |
| LaLiga | 20261123, 20261127, 20261128, 20261129, 20261130, 20261202, 20261204, 20261205, 20261206 | 22 | 35 | 48 | 3.773 | 1.591 | 2.182 | 1.886 |
| Ligue 1 | 20261120, 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206 | 27 | 39 | 41 | 2.963 | 1.444 | 1.519 | 1.481 |
| Bundesliga | 20261120, 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206 | 27 | 53 | 35 | 3.259 | 1.963 | 1.296 | 1.630 |
| Greek Super League | 20261102, 20261107, 20261108, 20261121, 20261122, 20261123, 20261128, 20261129, 20261206 | 28 | 46 | 29 | 2.679 | 1.643 | 1.036 | 1.339 |
| Serie A | 20261122, 20261123, 20261127, 20261128, 20261129, 20261130, 20261204, 20261205, 20261206 | 24 | 50 | 22 | 3.000 | 2.083 | 0.917 | 1.500 |
| Liga MX | 20261122, 20261125, 20261126, 20261128, 20261129, 20261202, 20261203, 20261205, 20261206 | 14 | 20 | 16 | 2.571 | 1.429 | 1.143 | 1.286 |
| Eredivisie | 20261108, 20261121, 20261122, 20261127, 20261128, 20261129, 20261204, 20261205, 20261206 | 31 | 54 | 60 | 3.677 | 1.742 | 1.935 | 1.839 |
| Portuguese Primeira Liga | 20261107, 20261108, 20261127, 20261128, 20261129, 20261130, 20261204, 20261205, 20261206 | 24 | 35 | 31 | 2.750 | 1.458 | 1.292 | 1.375 |
| Turkish Super Lig | 20261122, 20261123, 20261127, 20261128, 20261129, 20261130, 20261204, 20261205, 20261206 | 22 | 41 | 32 | 3.318 | 1.864 | 1.455 | 1.659 |
| Champions League | 20261020, 20261021, 20261103, 20261104, 20261124, 20261125 | 54 | 104 | 87 | 3.537 | 1.926 | 1.611 | 1.769 |
| Europa League | 20260917, 20261015, 20261022, 20261104, 20261105, 20261126 | 81 | 126 | 127 | 3.123 | 1.556 | 1.568 | 1.562 |
| MLS | 20261121, 20261122, 20261123, 20261124, 20261127, 20261128, 20261202, 20261205, 20261206 | 22 | 40 | 22 | 2.818 | 1.818 | 1.000 | 1.409 |

**Fórmulas aplicadas:**

- Prom. por equipo = prom. goles/partido / 2 (cada partido reparte sus goles entre dos equipos).
- Ataque = (GF/5) / prom. por equipo; defensa = (GA/5) / prom. por equipo.
- xG local = prom. local de la liga × ataque local × defensa visitante; xG visitante = prom. visitante de la liga × ataque visitante × defensa local.
- Poisson: P(k;λ) = e^-λ × λ^k / k!, k = 0..20 por equipo (distribución completa; la cola fuera de la rejilla es < 1e-6). P(1), P(X) y P(2) suman 100% sin renormalizar; el BTTS y el +2.5 también se calculan con la distribución completa.

## (d) Fuentes ESPN consultadas (API pública, sin clave)

- Scoreboard por liga y día, 2026-12-08 al 2026-12-10: `site.api.espn.com/apis/site/v2/sports/soccer/{{liga}}/scoreboard?dates={{AAAAMMDD}}` — los {n_partidos} partidos aparecen como STATUS_SCHEDULED con la fecha y hora exactas de la configuración (horas convertidas de UTC a CST, UTC-6).
- Schedule por equipo (últimos partidos completados): `site.api.espn.com/apis/site/v2/sports/soccer/{liga}/teams/{id}/schedule` — 84 equipos, 5 partidos completados cada uno, todos de liga, hasta el cutoff.
- Scoreboards de jornadas pasadas para promedios de liga: 9 fechas por liga (ver tabla c).
- Los archivos JSON crudos de todas estas consultas están en `raw/` dentro de esta misma carpeta.

## (e) Datos no verificados y partidos excluidos

- **Ningún partido quedó fuera:** los 42 partidos de la lista se verificaron en el scoreboard de ESPN con fecha, hora y equipos exactos antes de calcular.
- **Valores extremos por muestra corta (5 partidos, sin tope aplicado):** son correctos según los datos, pero una muestra de 5 partidos exagera rachas; conviene leer los favoritos más extremos con cautela.
- **Últimos 5 = solo liga:** el schedule de ESPN por liga devuelve partidos de esa liga; no se mezclaron otras competiciones.
- **Sin momios ni cuotas en esta tabla:** solo probabilidades propias (Poisson). Los momios y el EV están en la tabla de momios de la misma semana.
