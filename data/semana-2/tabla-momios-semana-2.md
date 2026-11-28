# Tabla de momios y valor esperado — Semana 2 (Football AI Agenda)

**Partidos:** 2026-11-27 al 2026-11-29, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-11-28.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-2.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v3): verde prob ≥ 60% y momio ≥ 2.0; amarillo 25% ≤ prob < 60% y 2.0 ≤ momio < 8.0; rojo todo lo demás. La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 11/27 nov | Werder Bremen vs Borussia Mönchengladbach | 1.69 / 4.00 / 4.20 | -3.7% / -3.0% / -21.3% | 3.5 (2.35 / 1.59) | -0.1% / -8.7% | -0.5 (1.67 / 2.10) | -9.4% / -4.2% | 50.0% | AH visitante +0.5 | +2.6% | 🟡 Amarillo |
| 11/27 nov | Venezia vs Bologna | 2.95 / 3.05 / 2.40 | -14.0% / -21.6% / +8.4% | 2.5 (2.20 / 1.65) | +16.5% / -22.6% | +0.5 (1.54 / 2.30) | -50.7% / +56.4% | 44.0% | AH visitante -0.5 | +65.4% | 🟢 Verde |
| 11/27 nov | Nottingham Forest vs Chelsea | 2.45 / 3.45 / 2.85 | +5.6% / +8.5% / -27.5% | 2.5 (1.77 / 2.05) | -16.2% / +7.9% | -0.5 (2.25 / 1.56) | -8.9% / -7.4% | 48.1% | Empate | +8.5% | 🟡 Amarillo |
| 11/27 nov | Levante vs Racing Santander | 2.00 / 3.90 / 3.50 | -18.8% / +11.8% / +7.7% | 3.5 (2.30 / 1.62) | -16.4% / +3.5% | -0.5 (1.91 / 1.80) | -27.5% / +11.7% | 57.6% | AH visitante +0.5 | +17.0% | 🔴 Rojo |
| 11/28 nov | Hamburg SV vs Bayern Munich (Bet 365) | 8.00 / 5.75 / 1.30 | +150.9% / +45.9% / -43.7% | — | — | — | — | 56.3% | Local | +150.9% | 🔴 Rojo |
| 11/28 nov | Manchester United vs Brentford | 2.35 / 3.70 / 2.85 | -23.0% / -1.3% / +15.6% | 3.5 (2.35 / 1.59) | -3.3% / -6.6% | -0.5 (2.20 / 1.59) | -33.6% / +10.9% | 55.7% | AH visitante +0.5 | +17.0% | 🔴 Rojo |
| 11/28 nov | Elche vs Atlético Madrid | 7.00 / 4.70 / 1.43 | +114.3% / +46.9% / -45.3% | 2.5 (1.65 / 2.25) | -27.4% / +25.7% | +1.5 (1.62 / 2.15) | -18.2% / +6.7% | 41.9% | Local | +114.3% | 🟡 Amarillo |
| 11/28 nov | VfB Stuttgart vs Eintracht Frankfurt | 1.77 / 4.10 / 3.75 | -30.7% / +30.2% / +9.0% | 3.5 (1.95 / 1.83) | -78.9% / +63.5% | -0.5 (1.71 / 2.00) | -37.3% / +26.9% | 48.5% | Menos 3.5 | +63.5% | 🔴 Rojo |
| 11/28 nov | Internazionale vs Genoa | 1.21 / 6.00 / 11.00 | -55.2% / +79.1% / +264.4% | 3.5 (2.05 / 1.74) | -57.7% / +38.2% | -1.5 (1.65 / 2.10) | -53.3% / +50.4% | 52.3% | Visita | +264.4% | 🔴 Rojo |
| 11/28 nov | Real Madrid vs Alavés | 1.13 / 9.50 / 17.00 | -31.0% / +104.4% / +198.6% | 3.5 (1.71 / 2.15) | +33.2% / -52.0% | -2.5 (1.95 / 1.74) | -1.0% / -14.2% | 53.0% | Visita | +198.6% | 🔴 Rojo |
| 11/29 nov | Everton vs Liverpool | 4.50 / 4.00 / 1.74 | +36.3% / +6.3% / -24.9% | 2.5 (1.57 / 2.40) | -15.5% / +10.9% | +0.5 (2.05 / 1.69) | -30.3% / +11.5% | 47.5% | Local | +36.3% | 🟡 Amarillo |
| 11/29 nov | Sassuolo vs Napoli | 4.40 / 4.20 / 1.62 | +31.0% / +0.1% / -24.6% | 2.5 (1.57 / 2.35) | +2.0% / -17.6% | +0.5 (2.20 / 1.61) | -32.3% / +11.2% | 55.0% | Local | +31.0% | 🟡 Amarillo |
| 11/29 nov | Deportivo vs Barcelona | 10.50 / 8.00 / 1.21 | +213.4% / +87.2% / -43.4% | 3.5 (1.62 / 2.30) | +15.4% / -33.4% | +2.5 (1.59 / 2.25) | -33.4% / +30.7% | 58.6% | Local | +213.4% | 🔴 Rojo |
| 11/29 nov | Arsenal vs Manchester City | 2.00 / 3.75 / 3.55 | +15.6% / -9.0% / -36.4% | 2.5 (1.65 / 2.25) | -8.7% / +0.1% | -0.5 (1.91 / 1.80) | +5.3% / -19.3% | 43.2% | Local | +15.6% | 🟡 Amarillo |
| 11/29 nov | Borussia Dortmund vs Bayer Leverkusen | 2.05 / 3.80 / 3.00 | +1.9% / +7.9% / -34.3% | 3.5 (2.15 / 1.69) | -54.3% / +33.0% | -0.5 (2.05 / 1.69) | -3.4% / -10.6% | 49.9% | Menos 3.5 | +33.0% | 🔴 Rojo |
| 11/29 nov | Como vs Juventus | 1.95 / 3.45 / 3.65 | -17.9% / +12.2% / -7.2% | 2.5 (1.80 / 1.95) | -18.6% / +6.9% | -0.5 (1.91 / 1.80) | -24.7% / +9.0% | 46.2% | AH visitante +0.5 | +12.5% | 🔴 Rojo |
| 11/28 nov | Atlas vs Toluca | 2.90 / 3.75 / 2.25 | -7.0% / -7.6% / -2.6% | 3.5 (2.20 / 1.65) | +64.1% / -58.2% | +0.5 (1.62 / 2.15) | -45.0% / +42.2% | 62.9% | Más 3.5 | +64.1% | 🟢 Verde |
| 11/28 nov | América vs Monterrey | 1.95 / 3.35 / 4.00 | -21.1% / +0.4% / +18.4% | 2.5 (1.74 / 2.00) | -8.2% / -5.4% | -0.5 (1.87 / 1.80) | -29.3% / +12.0% | 53.1% | Visita | +18.4% | 🟡 Amarillo |
| 11/29 nov | Guadalajara vs Pachuca | 1.62 / 3.95 / 4.90 | -35.9% / +19.4% / +48.8% | 2.5 (1.62 / 2.15) | -15.9% / +3.7% | -0.5 (1.59 / 2.15) | -41.6% / +35.9% | 52.3% | Visita | +48.8% | 🟡 Amarillo |
| 11/29 nov | Cruz Azul vs León | pendiente | — | — | — | — | — | 57.6% | — | — | ⏳ Pendiente |
| 11/28 nov | Leeds United vs Coventry City | 1.47 / 4.60 / 6.50 | -20.9% / +19.3% / +30.7% | 2.5 (1.65 / 2.25) | -4.7% / -5.4% | -1.5 (2.20 / 1.61) | -5.1% / -8.7% | 51.4% | Visita | +30.7% | 🔴 Rojo |
| 11/28 nov | Ipswich Town vs Aston Villa | 3.35 / 3.70 / 2.10 | +31.2% / +5.9% / -32.3% | 2.5 (1.61 / 2.35) | -6.3% / -2.1% | +0.5 (1.71 / 2.00) | -23.0% / +10.1% | 57.4% | Local | +31.2% | 🟡 Amarillo |
| 11/28 nov | Real Betis vs Rayo Vallecano | 1.62 / 4.20 / 5.25 | -29.2% / +24.5% / +40.7% | 2.5 (1.59 / 2.35) | -15.5% / +9.9% | -0.5 (1.57 / 2.25) | -35.7% / +32.9% | 53.2% | Visita | +40.7% | 🟡 Amarillo |
| 11/28 nov | Málaga vs Athletic Club | 4.70 / 3.85 / 1.74 | +43.2% / -6.6% / -21.2% | 2.5 (1.80 / 2.00) | +18.4% / -31.5% | +0.5 (2.10 / 1.67) | -33.1% / +13.5% | 57.4% | Local | +43.2% | 🟡 Amarillo |
| 11/28 nov | FC Cologne vs SV Elversberg | 2.00 / 3.60 / 3.30 | -19.1% / +11.4% / -5.6% | 2.5 (1.62 / 2.30) | -19.7% / +16.4% | -0.5 (1.95 / 1.77) | -26.2% / +10.0% | 50.3% | Menos 2.5 | +16.4% | 🟡 Amarillo |
| 11/28 nov | Mainz vs 1. FC Union Berlin | 1.45 / 4.50 / 5.75 | -29.4% / +28.3% / +32.0% | 3.5 (2.25 / 1.62) | -46.0% / +23.5% | -1.5 (2.15 / 1.62) | -20.9% / +2.7% | 51.8% | Visita | +32.0% | 🔴 Rojo |
| 11/28 nov | SC Paderborn 07 vs Schalke 04 | 2.60 / 3.35 / 2.50 | +16.4% / +18.9% / -50.6% | 2.5 (1.65 / 2.25) | -33.4% / +33.9% | +0.5 (1.50 / 2.40) | -13.9% / +2.3% | 39.3% | Menos 2.5 | +33.9% | 🟡 Amarillo |
| 11/28 nov | Frosinone vs Parma | 1.40 / 5.00 / 6.00 | -25.9% / +26.0% / +31.1% | 3.5 (1.87 / 1.91) | +24.9% / -36.7% | -1.5 (1.95 / 1.74) | -14.4% / -2.2% | 61.5% | Visita | +31.1% | 🔴 Rojo |
| 11/28 nov | Torino vs Lazio | 3.55 / 3.40 / 2.00 | +8.0% / -14.9% / -10.9% | 2.5 (1.77 / 2.05) | +8.1% / -20.2% | +0.5 (1.77 / 1.95) | -42.3% / +31.6% | 53.1% | AH visitante -0.5 | +37.8% | 🟢 Verde |
| 11/29 nov | Brighton & Hove Albion vs Newcastle United | 1.56 / 4.50 / 5.50 | -20.9% / +29.7% / +12.0% | 3.5 (2.35 / 1.61) | -68.1% / +38.8% | -1.5 (2.40 / 1.50) | -9.2% / -6.8% | 45.5% | Menos 3.5 | +38.8% | 🔴 Rojo |
| 11/29 nov | Crystal Palace vs Hull City | 1.91 / 3.75 / 3.85 | -37.8% / +9.3% / +47.4% | 2.5 (1.77 / 2.05) | -11.0% / +1.8% | -0.5 (1.87 / 1.83) | -44.0% / +28.4% | 48.3% | Visita | +47.4% | 🟡 Amarillo |
| 11/29 nov | Fulham vs AFC Bournemouth | 2.90 / 3.45 / 2.45 | -10.0% / +27.3% / -21.5% | 2.5 (1.80 / 2.00) | -28.1% / +20.2% | +0.5 (1.54 / 2.30) | -30.5% / +26.3% | 39.2% | AH visitante -0.5 | +35.5% | 🟡 Amarillo |
| 11/29 nov | Sunderland vs Tottenham Hotspur | 4.00 / 3.45 / 1.95 | +19.4% / +17.0% / -29.3% | 2.5 (1.95 / 1.83) | -19.5% / +7.8% | +0.5 (1.83 / 1.83) | -25.0% / +8.3% | 39.2% | Local | +19.4% | 🟡 Amarillo |
| 11/29 nov | Valencia vs Osasuna | 2.15 / 3.20 / 3.60 | -26.0% / +5.7% / +17.2% | 2.5 (2.25 / 1.62) | -1.2% / -8.9% | -0.5 (2.05 / 1.69) | -34.8% / +15.3% | 44.5% | AH visitante +0.5 | +18.3% | 🔴 Rojo |
| 11/29 nov | Celta Vigo vs Villarreal | 2.75 / 3.55 / 2.50 | -10.4% / +7.4% / -7.1% | 2.5 (1.77 / 2.05) | -15.8% / +7.4% | +0.5 (1.53 / 2.35) | -39.0% / +41.1% | 46.3% | AH visitante -0.5 | +48.5% | 🟢 Verde |
| 11/29 nov | Real Sociedad vs Sevilla | 2.10 / 3.65 / 3.30 | +7.6% / -5.9% / -24.2% | 2.5 (1.77 / 2.05) | +17.5% / -31.2% | -0.5 (2.00 / 1.71) | -2.8% / -11.9% | 61.8% | Más 2.5 | +17.5% | 🔴 Rojo |
| 11/29 nov | SC Freiburg vs RB Leipzig | 2.70 / 3.75 / 2.30 | +8.6% / +2.2% / -25.2% | 3.5 (2.20 / 1.67) | +33.3% / -34.3% | +0.5 (1.59 / 2.20) | -29.1% / +21.9% | 63.1% | Más 3.5 | +33.3% | 🟢 Verde |
| 11/29 nov | TSG Hoffenheim vs FC Augsburg | 1.67 / 4.50 / 3.90 | -10.6% / +13.8% / -17.9% | 3.5 (1.77 / 2.00) | -1.1% / -11.8% | -0.5 (1.65 / 2.15) | -16.0% / +5.3% | 58.1% | Empate | +13.8% | 🟡 Amarillo |
| 11/29 nov | Udinese vs Fiorentina | 3.00 / 3.40 / 2.20 | +10.1% / -4.7% / -22.4% | 2.5 (1.71 / 2.10) | +2.2% / -15.2% | +0.5 (1.65 / 2.15) | -31.1% / +25.0% | 57.8% | AH visitante -0.5 | +29.9% | 🟡 Amarillo |
| 11/29 nov | AS Roma vs Monza | 1.18 / 7.00 / 11.00 | -27.9% / +49.1% / +94.4% | 3.5 (1.83 / 1.95) | +68.7% / -84.5% | -2.5 (2.20 / 1.61) | +16.1% / -24.2% | 60.5% | Visita | +94.4% | 🔴 Rojo |

**Resumen:** 5 verdes, 18 amarillos, 16 rojos, 1 pendientes, 0 terminados sin momio.
Único(s) sin valor: Levante–Racing Santander (mejor EV +17.0%, AH visitante +0.5), Hamburg SV–Bayern Munich (mejor EV +150.9%, Local), Manchester United–Brentford (mejor EV +17.0%, AH visitante +0.5), VfB Stuttgart–Eintracht Frankfurt (mejor EV +63.5%, Menos 3.5), Internazionale–Genoa (mejor EV +264.4%, Visita), Real Madrid–Alavés (mejor EV +198.6%, Visita), Deportivo–Barcelona (mejor EV +213.4%, Local), Borussia Dortmund–Bayer Leverkusen (mejor EV +33.0%, Menos 3.5), Como–Juventus (mejor EV +12.5%, AH visitante +0.5), Leeds United–Coventry City (mejor EV +30.7%, Visita), Mainz–1. FC Union Berlin (mejor EV +32.0%, Visita), Frosinone–Parma (mejor EV +31.1%, Visita), Brighton & Hove Albion–Newcastle United (mejor EV +38.8%, Menos 3.5), Valencia–Osasuna (mejor EV +18.3%, AH visitante +0.5), Real Sociedad–Sevilla (mejor EV +17.5%, Más 2.5), AS Roma–Monza (mejor EV +94.4%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
