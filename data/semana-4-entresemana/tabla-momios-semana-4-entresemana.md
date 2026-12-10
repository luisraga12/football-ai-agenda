# Tabla de momios y valor esperado — Semana 4 entre semana (Football AI Agenda)

**Partidos:** 2026-12-08 al 2026-12-10, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-10.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-4-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | Cruz Azul vs Guadalajara | 2.20 / 3.30 / 3.30 | -6.2% / -0.1% / -10.5% | 2.5 (2.20 / 1.62) | +12.7% / -20.7% | -0.5 (2.10 / 1.65) | -10.5% / -5.6% | 51.7% | Córners menos 9.5 | +25.5% | 🟡 Amarillo |
| 2026-12-09 | Rayo Vallecano vs Athletic Club | 3.05 / 3.25 / 2.40 | +22.3% / +10.3% / -37.7% | 2.5 (2.10 / 1.74) | -9.2% / -1.2% | +0.5 (1.54 / 2.30) | +14.1% / -40.3% | 44.4% | Local | +22.3% | 🟡 Amarillo |
| 2026-12-08 | AEK Athens vs Galatasaray | 2.55 / 3.45 / 2.75 | -13.4% / -6.6% / +7.2% | 2.5 (1.67 / 2.20) | +0.9% / -13.2% | -0.5 (2.35 / 1.53) | -20.2% / +0.8% | 57.1% | Visita | +7.2% | 🟡 Amarillo |
| 2026-12-08 | AS Roma vs Sporting CP | 1.43 / 5.00 / 6.50 | -43.2% / +37.9% / +113.5% | 3.5 (2.00 / 1.80) | +6.7% / -16.0% | -1.5 (2.10 / 1.65) | -34.7% / +13.3% | 61.6% | Visita | +113.5% | 🟡 Amarillo |
| 2026-12-08 | Aston Villa vs Paris Saint-Germain | 3.65 / 3.80 / 1.95 | +31.5% / -1.7% / -25.6% | 3.5 (2.05 / 1.77) | +57.3% / -58.8% | +0.5 (1.83 / 1.87) | +13.5% / -28.8% | 65.5% | Más 3.5 | +57.3% | 🟢 Verde |
| 2026-12-08 | Barcelona vs Manchester City | 2.10 / 4.00 / 3.10 | +11.6% / -1.8% / -30.8% | 3.5 (1.77 / 2.05) | +50.3% / -69.2% | -0.5 (2.00 / 1.71) | +6.3% / -19.6% | 66.0% | Más 3.5 | +50.3% | 🟡 Amarillo |
| 2026-12-08 | Bayern Munich vs Slavia Prague | 1.14 / 9.00 / 16.00 | -34.4% / +113.5% / +201.5% | 4.5 (2.25 / 1.65) | -19.9% / +5.9% | -2.5 (1.87 / 1.83) | -22.2% / +7.0% | 53.5% | Visita | +201.5% | 🔴 Rojo |
| 2026-12-08 | Manchester United vs RB Leipzig | 2.05 / 4.10 / 3.20 | +3.0% / +6.2% / -23.7% | 3.5 (1.87 / 1.95) | +26.2% / -36.5% | -0.5 (1.95 / 1.77) | -1.9% / -12.0% | 63.0% | Más 3.5 | +26.2% | 🟡 Amarillo |
| 2026-12-08 | Napoli vs Club Brugge | 1.71 / 4.40 / 4.30 | -37.6% / +15.2% / +60.9% | 3.5 (1.83 / 2.00) | +32.6% / -44.6% | -0.5 (1.65 / 2.10) | -40.1% / +33.5% | 64.7% | Visita | +60.9% | 🟡 Amarillo |
| 2026-12-08 | Viking FK vs Feyenoord Rotterdam | 2.20 / 3.85 / 3.00 | +17.1% / -1.2% / -36.7% | 3.5 (2.00 / 1.80) | -1.0% / -9.1% | -0.5 (2.10 / 1.67) | +11.8% / -22.0% | 56.6% | Local | +17.1% | 🟡 Amarillo |
| 2026-12-08 | Villarreal vs Sabah FK | 1.21 / 7.50 / 11.00 | -36.5% / +90.2% / +144.4% | 4.5 (2.30 / 1.61) | +9.6% / -15.9% | -2.5 (2.25 / 1.57) | -17.3% / -0.6% | 61.7% | Visita | +144.4% | 🔴 Rojo |
| 2026-12-09 | Arsenal vs Real Madrid | 2.30 / 3.95 / 2.80 | -0.3% / +11.6% / -20.5% | 2.5 (1.61 / 2.35) | -3.6% / -6.0% | -0.5 (2.10 / 1.65) | -9.0% / -6.8% | 58.7% | Empate | +11.6% | 🟡 Amarillo |
| 2026-12-09 | Borussia Dortmund vs Internazionale | 2.95 / 3.75 / 2.25 | +17.8% / +12.0% / -32.1% | 3.5 (2.10 / 1.74) | -52.7% / +34.9% | +0.5 (1.62 / 2.15) | +13.4% / -35.1% | 53.4% | Menos 3.5 | +34.9% | 🟡 Amarillo |
| 2026-12-09 | LASK Linz vs Fenerbahce | 3.10 / 3.75 / 2.20 | +55.7% / -1.7% / -48.2% | 3.5 (2.20 / 1.67) | +31.0% / -32.6% | +0.5 (1.67 / 2.10) | +27.4% / -50.5% | 61.2% | Local | +55.7% | 🟡 Amarillo |
| 2026-12-09 | Lens vs Bodo/Glimt | 2.35 / 3.75 / 2.80 | -17.5% / +4.5% / +3.7% | 3.5 (2.15 / 1.69) | -21.0% / +6.9% | -0.5 (2.25 / 1.59) | -21.0% / +3.1% | 56.3% | Menos 3.5 | +6.9% | 🟡 Amarillo |
| 2026-12-09 | Liverpool vs FC Porto | 1.67 / 4.10 / 5.00 | -14.2% / +5.5% / +13.8% | 2.5 (1.59 / 2.35) | +5.3% / -20.8% | -0.5 (1.61 / 2.15) | -17.3% / +4.3% | 61.5% | Visita | +13.8% | 🔴 Rojo |
| 2026-12-09 | PSV Eindhoven vs Atlético Madrid | 3.90 / 3.80 / 1.87 | +30.3% / +20.4% / -34.7% | 3.5 (2.25 / 1.62) | -82.1% / +49.6% | +0.5 (1.87 / 1.83) | +21.7% / -36.0% | 45.3% | Menos 3.5 | +49.6% | 🟡 Amarillo |
| 2026-12-09 | Real Betis vs Como | 2.80 / 3.55 / 2.45 | -0.9% / -5.0% / -7.3% | 2.5 (1.61 / 2.30) | +3.3% / -17.9% | +0.5 (1.56 / 2.30) | -3.3% / -13.0% | 60.9% | Más 2.5 | +3.3% | 🟡 Amarillo |
| 2026-12-09 | Slovan Bratislava vs Shakhtar Donetsk | 5.75 / 3.90 / 1.62 | +64.7% / +9.2% / -29.5% | 2.5 (1.91 / 1.91) | -11.6% / +2.5% | +0.5 (2.25 / 1.57) | +27.4% / -31.9% | 39.4% | Local | +64.7% | 🟡 Amarillo |
| 2026-12-09 | VfB Stuttgart vs Lille | 2.00 / 3.80 / 3.55 | +0.8% / +5.3% / -22.2% | 3.5 (2.25 / 1.62) | -38.7% / +18.2% | -0.5 (1.87 / 1.83) | -5.8% / -9.0% | 51.8% | Menos 3.5 | +18.2% | 🟡 Amarillo |
| 2026-12-10 | AC Milan vs Sunderland | 1.95 / 3.45 / 4.00 | -24.1% / +5.1% / +22.6% | 2.5 (1.91 / 1.87) | -2.8% / -8.2% | -0.5 (1.87 / 1.80) | -27.3% / +10.0% | 51.6% | DNB visitante | +27.7% | 🟡 Amarillo |
| 2026-12-10 | AFC Bournemouth vs Viktoria Plzen | 1.37 / 5.25 / 7.50 | -24.8% / +34.6% / +46.1% | 3.5 (2.20 / 1.67) | -29.2% / +13.0% | -1.5 (1.91 / 1.77) | -16.0% / -0.9% | 49.4% | DNB visitante | +77.1% | 🟡 Amarillo |
| 2026-12-10 | AZ Alkmaar vs SK Sturm Graz | 1.50 / 4.80 / 5.75 | -17.0% / +20.9% / +12.0% | 3.5 (2.15 / 1.69) | -17.3% / +4.0% | -1.5 (2.20 / 1.61) | -1.0% / -11.7% | 51.0% | DNB visitante | +25.3% | 🟡 Amarillo |
| 2026-12-10 | Anderlecht vs TSG Hoffenheim | 2.90 / 3.80 / 2.30 | +34.5% / +10.1% / -43.3% | 3.5 (2.30 / 1.62) | -42.6% / +22.0% | +0.5 (1.65 / 2.15) | +24.0% / -47.0% | 53.1% | Total 1.5 menos | +45.9% | 🟡 Amarillo |
| 2026-12-10 | Ararat-Armenia vs NEC Nijmegen | 5.75 / 4.90 / 1.49 | +66.1% / +8.9% / -27.3% | 3.5 (2.30 / 1.62) | +84.8% / -68.1% | +1.5 (1.59 / 2.20) | -18.8% / +7.5% | 58.3% | Más 3.5 | +84.8% | 🟢 Verde |
| 2026-12-10 | Bayer Leverkusen vs Besiktas | 1.42 / 5.25 / 6.50 | -20.0% / +31.7% / +20.0% | 3.5 (1.80 / 2.00) | -51.3% / +45.9% | -1.5 (1.95 / 1.77) | -11.2% / -3.6% | 45.1% | Total 1.5 menos | +88.3% | 🟡 Amarillo |
| 2026-12-10 | Benfica vs OFI Crete | 1.08 / 12.00 / 26.00 | -45.3% / +221.1% / +491.1% | 3.5 (1.59 / 2.30) | -29.8% / +28.3% | -2.5 (1.62 / 2.15) | -45.9% / +43.5% | 57.1% | Visita | +491.1% | 🔴 Rojo |
| 2026-12-10 | Hapoel Be'er vs Juventus | 11.00 / 6.50 / 1.25 | +207.6% / +39.9% / -36.9% | 3.5 (2.40 / 1.59) | +41.2% / -34.6% | +1.5 (2.05 / 1.67) | +1.4% / -15.8% | 43.9% | Local | +207.6% | 🔴 Rojo |
| 2026-12-10 | Jagiellonia Bialystok vs Crystal Palace | 3.90 / 3.75 / 1.91 | +26.3% / -0.1% / -21.8% | 2.5 (1.71 / 2.10) | +1.6% / -14.5% | +0.5 (1.87 / 1.83) | +10.4% / -24.9% | 54.7% | DNB local | +30.9% | 🟡 Amarillo |
| 2026-12-10 | Lech Poznan vs Ferencvaros | 2.70 / 3.55 / 2.50 | -24.4% / -23.6% / +26.2% | 2.5 (1.67 / 2.20) | +9.7% / -24.8% | +0.5 (1.53 / 2.35) | -24.4% / +18.6% | 45.3% | Total 3.5 más | +60.3% | 🟢 Verde |
| 2026-12-10 | Levski Sofia vs Lillestrom | 1.74 / 3.80 / 4.80 | -17.2% / +24.6% / -5.8% | 2.5 (2.00 / 1.80) | -15.4% / +3.8% | -0.5 (1.69 / 2.05) | -19.6% / +7.4% | 40.4% | Total 1.5 menos | +112.3% | 🟢 Verde |
| 2026-12-10 | Lyon vs Union St.-Gilloise | 2.50 / 3.45 / 2.85 | -22.7% / -8.8% / +21.6% | 2.5 (1.83 / 1.95) | +3.1% / -14.5% | -0.5 (2.35 / 1.54) | -27.4% / +6.4% | 50.4% | Visita | +21.6% | 🟡 Amarillo |
| 2026-12-10 | Marseille vs Celta Vigo | 2.55 / 3.40 / 2.75 | -6.1% / +14.5% / -18.8% | 2.5 (2.00 / 1.80) | -12.8% / +1.5% | -0.5 (2.40 / 1.51) | -11.6% / -4.4% | 44.8% | Total 1.5 menos | +106.1% | 🟡 Amarillo |
| 2026-12-10 | NK Celje vs Olympiacos | 7.00 / 4.80 / 1.43 | +135.9% / +43.7% / -48.2% | 2.5 (1.59 / 2.40) | -21.4% / +21.3% | +1.5 (1.67 / 2.10) | +6.1% / -23.6% | 48.6% | DNB local | +143.9% | 🟡 Amarillo |
| 2026-12-10 | Omonia Nicosia vs Celtic | 3.05 / 3.75 / 2.20 | +25.1% / +1.6% / -29.8% | 3.5 (2.40 / 1.57) | +54.0% / -43.7% | +0.5 (1.65 / 2.10) | +12.0% / -33.0% | 63.9% | Más 3.5 | +54.0% | 🟢 Verde |
| 2026-12-10 | RB Salzburg vs Sparta Prague | 1.95 / 4.00 / 3.45 | -25.6% / +14.8% / +14.5% | 3.5 (2.05 / 1.77) | -31.3% / +17.6% | -0.5 (1.87 / 1.83) | -28.7% / +13.5% | 56.6% | Total 1.5 menos | +35.2% | 🔴 Rojo |
| 2026-12-10 | Real Sociedad vs Torreense | 1.17 / 8.00 / 15.00 | -39.0% / +105.7% / +230.4% | 3.5 (1.80 / 2.00) | +3.4% / -14.9% | -2.5 (2.10 / 1.67) | -24.8% / +7.0% | 59.5% | DNB visitante | +238.6% | 🔴 Rojo |
| 2026-12-10 | Stade Rennais vs Dinamo Zagreb | 1.69 / 4.30 / 4.40 | -34.4% / +41.5% / +24.4% | 3.5 (2.10 / 1.74) | -85.2% / +61.8% | -0.5 (1.65 / 2.10) | -36.1% / +28.5% | 46.3% | Total 1.5 menos | +194.6% | 🟡 Amarillo |
| 2026-12-08 | América de Cali vs Atlético Bucaramanga | 2.15 / 3.30 / 3.25 | +6.4% / -10.3% / -24.1% | 2.5 (1.83 / 1.91) | +10.2% / -23.9% | -0.5 (2.05 / 1.69) | +1.4% / -14.6% | 56.8% | Más 2.5 | +10.2% | 🟡 Amarillo |
| 2026-12-08 | Millonarios vs Deportivo Cali | 1.59 / 3.70 / 5.75 | -10.5% / -5.2% / +3.8% | 2.5 (2.25 / 1.61) | +16.0% / -22.2% | -0.5 (1.56 / 2.30) | -12.4% / +0.4% | 41.8% | Más 2.5 | +16.0% | 🟡 Amarillo |
| 2026-12-09 | Atlético Nacional vs Once Caldas | 1.74 / 3.60 / 4.30 | -10.6% / +6.9% / -18.7% | 2.5 (1.87 / 1.87) | -15.6% / +2.5% | -0.5 (1.71 / 2.00) | -11.9% / -2.8% | 41.0% | AH local -1.5 | +7.2% | 🟡 Amarillo |
| 2026-12-09 | Independiente Santa Fe vs Independiente Medellín | 1.95 / 3.55 / 3.55 | -3.2% / +6.3% / -27.4% | 2.5 (1.69 / 2.10) | -21.2% / +12.1% | -0.5 (1.91 / 1.87) | -5.3% / -5.8% | 44.1% | Menos 2.5 | +12.1% | 🟡 Amarillo |

**Resumen:** 5 verdes, 30 amarillos, 7 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Slavia Prague (mejor EV +201.5%, Visita), Villarreal–Sabah FK (mejor EV +144.4%, Visita), Liverpool–FC Porto (mejor EV +13.8%, Visita), Benfica–OFI Crete (mejor EV +491.1%, Visita), Hapoel Be'er–Juventus (mejor EV +207.6%, Local), RB Salzburg–Sparta Prague (mejor EV +35.2%, Total 1.5 menos), Real Sociedad–Torreense (mejor EV +238.6%, DNB visitante).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
