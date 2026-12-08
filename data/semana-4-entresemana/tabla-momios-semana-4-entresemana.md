# Tabla de momios y valor esperado — Semana 4 entre semana (Football AI Agenda)

**Partidos:** 2026-12-08 al 2026-12-10, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-08.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-4-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | Cruz Azul vs Guadalajara | 2.20 / 3.25 / 3.25 | -6.2% / -1.6% / -11.9% | 2.5 (2.05 / 1.69) | +5.0% / -17.6% | -0.5 (2.05 / 1.65) | -12.6% / -5.6% | 51.7% | Total 1.5 menos | +7.1% | 🟡 Amarillo |
| 2026-12-09 | Rayo Vallecano vs Athletic Club | 3.05 / 3.25 / 2.40 | +22.3% / +10.3% / -37.7% | 2.5 (2.10 / 1.74) | -9.2% / -1.2% | +0.5 (1.54 / 2.30) | +14.1% / -40.3% | 44.4% | Total 1.5 menos | +86.4% | 🟢 Verde |
| 2026-12-08 | AEK Athens vs Galatasaray | 2.55 / 3.45 / 2.75 | -13.4% / -6.6% / +7.2% | 2.5 (1.67 / 2.20) | +0.9% / -13.2% | -0.5 (2.35 / 1.53) | -20.2% / +0.8% | 57.1% | Córners más 9.5 | +11.9% | 🟡 Amarillo |
| 2026-12-08 | AS Roma vs Sporting CP | 1.43 / 5.00 / 6.50 | -43.2% / +37.9% / +113.5% | 3.5 (2.00 / 1.80) | +6.7% / -16.0% | -1.5 (2.10 / 1.65) | -34.7% / +13.3% | 61.6% | Visita | +113.5% | 🟡 Amarillo |
| 2026-12-08 | Aston Villa vs Paris Saint-Germain | 3.65 / 3.80 / 1.95 | +31.5% / -1.7% / -25.6% | 3.5 (2.05 / 1.77) | +57.3% / -58.8% | +0.5 (1.83 / 1.87) | +13.5% / -28.8% | 65.5% | Más 3.5 | +57.3% | 🟢 Verde |
| 2026-12-08 | Barcelona vs Manchester City | 2.10 / 4.00 / 3.10 | +11.6% / -1.8% / -30.8% | 3.5 (1.77 / 2.05) | +50.3% / -69.2% | -0.5 (2.00 / 1.71) | +6.3% / -19.6% | 66.0% | Más 3.5 | +50.3% | 🟡 Amarillo |
| 2026-12-08 | Bayern Munich vs Slavia Prague | 1.14 / 9.00 / 16.00 | -34.4% / +113.5% / +201.5% | 4.5 (2.25 / 1.65) | -19.9% / +5.9% | -2.5 (1.87 / 1.83) | -22.2% / +7.0% | 53.5% | Visita | +201.5% | 🔴 Rojo |
| 2026-12-08 | Manchester United vs RB Leipzig | 2.05 / 4.10 / 3.20 | +3.0% / +6.2% / -23.7% | 3.5 (1.87 / 1.95) | +26.2% / -36.5% | -0.5 (1.95 / 1.77) | -1.9% / -12.0% | 63.0% | Más 3.5 | +26.2% | 🟡 Amarillo |
| 2026-12-08 | Napoli vs Club Brugge | 1.71 / 4.40 / 4.30 | -37.6% / +15.2% / +60.9% | 3.5 (1.83 / 2.00) | +32.6% / -44.6% | -0.5 (1.65 / 2.10) | -40.1% / +33.5% | 64.7% | Visita | +60.9% | 🟡 Amarillo |
| 2026-12-08 | Viking FK vs Feyenoord Rotterdam | 2.20 / 3.85 / 3.00 | +17.1% / -1.2% / -36.7% | 3.5 (2.00 / 1.80) | -1.0% / -9.1% | -0.5 (2.10 / 1.67) | +11.8% / -22.0% | 56.6% | Local | +17.1% | 🟡 Amarillo |
| 2026-12-08 | Villarreal vs Sabah FK | 1.21 / 7.50 / 11.00 | -36.5% / +90.2% / +144.4% | 4.5 (2.30 / 1.61) | +9.6% / -15.9% | -2.5 (2.25 / 1.57) | -17.3% / -0.6% | 61.7% | Visita | +144.4% | 🔴 Rojo |
| 2026-12-09 | Arsenal vs Real Madrid | 2.15 / 3.95 / 3.10 | -6.8% / +11.6% / -12.0% | 2.5 (1.57 / 2.40) | -5.7% / -4.0% | -0.5 (2.05 / 1.69) | -11.1% / -4.3% | 58.7% | Córners más 9.5 | +37.8% | 🟡 Amarillo |
| 2026-12-09 | Borussia Dortmund vs Internazionale | 2.50 / 3.85 / 2.60 | -0.1% / +15.0% / -21.5% | 3.5 (2.05 / 1.77) | -53.8% / +37.1% | -0.5 (2.35 / 1.54) | -6.1% / -7.5% | 53.4% | Total 1.5 menos | +100.9% | 🟡 Amarillo |
| 2026-12-09 | LASK Linz vs Fenerbahce | 2.85 / 3.75 / 2.35 | +43.2% / -1.7% / -44.6% | 3.5 (2.10 / 1.74) | +25.1% / -29.6% | +0.5 (1.59 / 2.20) | +21.4% / -48.2% | 61.2% | Local | +43.2% | 🟡 Amarillo |
| 2026-12-09 | Lens vs Bodo/Glimt | 2.40 / 3.90 / 2.65 | -15.7% / +8.6% / -1.8% | 3.5 (2.05 / 1.77) | -24.7% / +11.9% | -0.5 (2.30 / 1.56) | -19.3% / +0.9% | 56.3% | Total 1.5 menos | +25.1% | 🔴 Rojo |
| 2026-12-09 | Liverpool vs FC Porto | 1.49 / 4.80 / 6.00 | -23.4% / +23.5% / +36.6% | 3.5 (2.25 / 1.62) | +43.1% / -40.8% | -1.5 (2.20 / 1.59) | -7.4% / -8.0% | 61.5% | Córners más 9.5 | +53.5% | 🟡 Amarillo |
| 2026-12-09 | PSV Eindhoven vs Atlético Madrid | 3.35 / 4.20 / 1.95 | +11.9% / +33.1% / -31.9% | 3.5 (2.05 / 1.74) | -83.7% / +60.2% | +0.5 (1.80 / 1.91) | +17.2% / -33.4% | 45.3% | Total 1.5 menos | +203.5% | 🟡 Amarillo |
| 2026-12-09 | Real Betis vs Como | 2.55 / 3.80 / 2.55 | -9.7% / +1.7% / -3.5% | 3.5 (2.30 / 1.62) | +28.1% / -28.0% | -0.5 (2.40 / 1.51) | -15.0% / -2.3% | 60.9% | Córners más 9.5 | +67.2% | 🟢 Verde |
| 2026-12-09 | Slovan Bratislava vs Shakhtar Donetsk | 5.00 / 4.20 / 1.65 | +43.2% / +17.6% / -28.7% | 2.5 (1.67 / 2.20) | -22.8% / +18.2% | +0.5 (2.20 / 1.59) | +24.6% / -31.1% | 39.4% | Total 1.5 menos | +118.5% | 🟡 Amarillo |
| 2026-12-09 | VfB Stuttgart vs Lille | 1.91 / 3.95 / 3.65 | -3.8% / +9.4% / -20.0% | 3.5 (2.25 / 1.65) | -38.7% / +19.7% | -0.5 (1.83 / 1.83) | -7.6% / -9.0% | 51.8% | Total 1.5 menos | +35.2% | 🟡 Amarillo |
| 2026-12-10 | AC Milan vs Sunderland | 1.77 / 3.90 / 4.50 | -31.2% / +18.8% / +37.9% | 2.5 (1.87 / 1.91) | -4.9% / -6.2% | -0.5 (1.69 / 2.05) | -34.3% / +25.3% | 51.6% | Visita | +37.9% | 🟡 Amarillo |
| 2026-12-10 | AFC Bournemouth vs Viktoria Plzen | 1.20 / 7.50 / 12.00 | -34.1% / +92.4% / +133.7% | 3.5 (1.91 / 1.87) | -38.6% / +26.8% | -1.5 (1.57 / 2.25) | -30.8% / +26.0% | 49.4% | Visita | +133.7% | 🔴 Rojo |
| 2026-12-10 | AZ Alkmaar vs SK Sturm Graz | 1.40 / 5.25 / 7.00 | -22.5% / +32.2% / +36.4% | 3.5 (2.20 / 1.67) | -15.4% / +2.5% | -1.5 (1.95 / 1.74) | -12.1% / -4.3% | 51.0% | Visita | +36.4% | 🔴 Rojo |
| 2026-12-10 | Anderlecht vs TSG Hoffenheim | 2.60 / 3.80 / 2.50 | +20.6% / +10.1% / -38.4% | 3.5 (2.30 / 1.62) | -42.6% / +22.0% | +0.5 (1.53 / 2.35) | +15.0% / -42.1% | 53.1% | Córners más 9.5 | +49.3% | 🟡 Amarillo |
| 2026-12-10 | Ararat-Armenia vs NEC Nijmegen | 6.50 / 5.25 / 1.42 | +87.8% / +16.7% / -30.8% | 3.5 (2.00 / 1.80) | +60.7% / -64.6% | +1.5 (1.74 / 1.95) | -11.0% / -4.6% | 58.3% | Local | +87.8% | 🟡 Amarillo |
| 2026-12-10 | Bayer Leverkusen vs Besiktas | 1.54 / 4.80 / 5.25 | -13.0% / +20.4% / -3.1% | 3.5 (2.00 / 1.80) | -45.9% / +31.3% | -1.5 (2.20 / 1.59) | +0.1% / -13.4% | 45.1% | Total 1.5 menos | +43.9% | 🟡 Amarillo |
| 2026-12-10 | Benfica vs OFI Crete | 1.14 / 9.50 / 15.00 | -42.3% / +154.2% / +241.0% | 3.5 (1.69 / 2.20) | -25.3% / +22.8% | -2.5 (1.87 / 1.83) | -37.8% / +22.3% | 57.1% | Visita | +241.0% | 🔴 Rojo |
| 2026-12-10 | Hapoel Be'er vs Juventus | 9.00 / 6.00 / 1.29 | +151.7% / +29.1% / -35.1% | 3.5 (2.10 / 1.74) | +23.5% / -28.3% | +1.5 (2.00 / 1.74) | -1.0% / -12.1% | 43.9% | Local | +151.7% | 🔴 Rojo |
| 2026-12-10 | Jagiellonia Bialystok vs Crystal Palace | 4.50 / 4.40 / 1.67 | +45.8% / +17.2% / -31.7% | 3.5 (2.40 / 1.57) | -7.0% / -3.8% | +0.5 (2.20 / 1.61) | +29.9% / -34.2% | 54.7% | Local | +45.8% | 🟡 Amarillo |
| 2026-12-10 | Lech Poznan vs Ferencvaros | 2.80 / 3.60 / 2.45 | -21.6% / -22.5% / +23.7% | 2.5 (1.74 / 2.10) | +14.6% / -28.3% | +0.5 (1.54 / 2.30) | -23.7% / +16.1% | 45.3% | Total 3.5 más | +67.3% | 🟢 Verde |
| 2026-12-10 | Levski Sofia vs Lillestrom | 1.71 / 3.95 / 4.80 | -18.4% / +29.5% / -5.8% | 2.5 (1.87 / 1.95) | -20.9% / +12.6% | -0.5 (1.65 / 2.10) | -21.7% / +10.1% | 40.4% | Total 1.5 menos | +128.0% | 🟢 Verde |
| 2026-12-10 | Lyon vs Union St.-Gilloise | 2.20 / 3.55 / 3.20 | -32.0% / -6.2% / +36.5% | 2.5 (1.80 / 2.00) | +1.2% / -12.5% | -0.5 (2.10 / 1.65) | -35.1% / +13.7% | 50.4% | Visita | +36.5% | 🟡 Amarillo |
| 2026-12-10 | Marseille vs Celta Vigo | 2.25 / 3.60 / 3.10 | -17.2% / +21.2% / -8.5% | 2.5 (1.83 / 2.00) | -20.1% / +12.8% | -0.5 (2.15 / 1.62) | -20.8% / +2.7% | 44.8% | Total 1.5 menos | +106.7% | 🟡 Amarillo |
| 2026-12-10 | NK Celje vs Olympiacos | 5.75 / 4.40 / 1.54 | +93.8% / +31.7% / -44.0% | 2.5 (1.69 / 2.20) | -16.4% / +11.2% | +1.5 (1.53 / 2.35) | -2.9% / -14.5% | 48.6% | Local | +93.8% | 🟡 Amarillo |
| 2026-12-10 | Omonia Nicosia vs Celtic | 3.10 / 3.75 / 2.20 | +27.1% / +1.6% / -29.8% | 2.5 (1.57 / 2.40) | +4.4% / -19.5% | +0.5 (1.67 / 2.05) | +13.5% / -34.6% | 63.9% | Total 3.5 más | +57.8% | 🟢 Verde |
| 2026-12-10 | RB Salzburg vs Sparta Prague | 2.00 / 4.00 / 3.35 | -23.8% / +14.8% / +11.2% | 3.5 (2.35 / 1.61) | -21.2% / +6.8% | -0.5 (1.91 / 1.80) | -27.2% / +11.4% | 56.6% | Empate | +14.8% | 🟡 Amarillo |
| 2026-12-10 | Real Sociedad vs Torreense | 1.17 / 8.00 / 15.00 | -39.0% / +105.7% / +230.4% | 3.5 (1.80 / 2.00) | +3.4% / -14.9% | -2.5 (2.05 / 1.69) | -26.6% / +8.4% | 59.5% | Visita | +230.4% | 🔴 Rojo |
| 2026-12-10 | Stade Rennais vs Dinamo Zagreb | 1.74 / 4.00 / 4.40 | -32.4% / +31.6% / +24.4% | 2.5 (1.62 / 2.30) | -27.0% / +26.7% | -0.5 (1.69 / 2.05) | -34.4% / +25.4% | 46.3% | Total 1.5 menos | +130.0% | 🟡 Amarillo |
| 2026-12-08 | América de Cali vs Atlético Bucaramanga | 2.15 / 3.20 / 3.25 | +6.4% / -13.0% / -24.1% | 2.5 (1.95 / 1.80) | +17.4% / -28.2% | -0.5 (2.10 / 1.65) | +3.9% / -16.9% | 56.8% | Total 3.5 más | +54.5% | 🟡 Amarillo |
| 2026-12-08 | Millonarios vs Deportivo Cali | 1.54 / 3.85 / 5.75 | -13.2% / -1.3% / +3.8% | 2.5 (2.10 / 1.67) | +8.2% / -19.2% | -0.5 (1.53 / 2.35) | -14.0% / +2.6% | 41.8% | AH local -1.5 | +11.9% | 🟡 Amarillo |
| 2026-12-09 | Atlético Nacional vs Once Caldas | 1.59 / 3.70 / 5.00 | -18.4% / +9.9% / -5.5% | 2.5 (1.83 / 1.87) | -17.2% / +2.5% | -0.5 (1.57 / 2.20) | -19.3% / +7.0% | 41.0% | Total 1.5 menos | +89.1% | 🟡 Amarillo |
| 2026-12-09 | Independiente Santa Fe vs Independiente Medellín | 1.83 / 3.45 / 3.75 | -9.1% / +3.3% / -23.3% | 2.5 (1.77 / 1.91) | -17.5% / +1.9% | -0.5 (1.80 / 1.83) | -10.7% / -7.6% | 44.1% | Total 1.5 menos | +72.7% | 🟡 Amarillo |

**Resumen:** 6 verdes, 28 amarillos, 8 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Slavia Prague (mejor EV +201.5%, Visita), Villarreal–Sabah FK (mejor EV +144.4%, Visita), Lens–Bodo/Glimt (mejor EV +25.1%, Total 1.5 menos), AFC Bournemouth–Viktoria Plzen (mejor EV +133.7%, Visita), AZ Alkmaar–SK Sturm Graz (mejor EV +36.4%, Visita), Benfica–OFI Crete (mejor EV +241.0%, Visita), Hapoel Be'er–Juventus (mejor EV +151.7%, Local), Real Sociedad–Torreense (mejor EV +230.4%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
