# Tabla de momios y valor esperado — Semana 2 (Football AI Agenda)

**Partidos:** 2026-11-27 al 2026-11-29, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-11-29.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-2.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 11/27 nov | Werder Bremen vs Borussia Mönchengladbach | 1.69 / 4.00 / 4.20 | -3.7% / -3.0% / -21.3% | 3.5 (2.35 / 1.59) | -0.1% / -8.7% | -0.5 (1.67 / 2.10) | -5.0% / -9.7% | 50.0% | Más 3.5 | -0.1% | 🔴 Rojo |
| 11/27 nov | Venezia vs Bologna | 2.95 / 3.05 / 2.40 | -14.0% / -21.6% / +8.4% | 2.5 (2.20 / 1.65) | +16.5% / -22.6% | +0.5 (1.54 / 2.30) | -15.5% / +3.9% | 44.0% | Más 2.5 | +16.5% | 🟡 Amarillo |
| 11/27 nov | Nottingham Forest vs Chelsea | 2.45 / 3.45 / 2.85 | +5.6% / +8.5% / -27.5% | 2.5 (1.77 / 2.05) | -16.2% / +7.9% | -0.5 (2.25 / 1.56) | -3.0% / -11.5% | 48.1% | Empate | +8.5% | 🟡 Amarillo |
| 11/27 nov | Levante vs Racing Santander | 2.00 / 3.90 / 3.50 | -18.8% / +11.8% / +7.7% | 3.5 (2.30 / 1.62) | -16.4% / +3.5% | -0.5 (1.91 / 1.80) | -22.5% / +7.0% | 57.6% | Empate | +11.8% | 🟡 Amarillo |
| 11/28 nov | Hamburg SV vs Bayern Munich (Bet 365) | 8.00 / 5.75 / 1.30 | +150.9% / +45.9% / -43.7% | — | — | — | — | 56.3% | Local | +150.9% | 🔴 Rojo |
| 11/28 nov | Manchester United vs Brentford | 2.35 / 3.70 / 2.85 | -23.0% / -1.3% / +15.6% | 3.5 (2.35 / 1.59) | -3.3% / -6.6% | -0.5 (2.20 / 1.59) | -27.9% / +6.8% | 55.7% | Visita | +15.6% | 🟡 Amarillo |
| 11/28 nov | Elche vs Atlético Madrid | 7.00 / 4.70 / 1.43 | +114.3% / +46.9% / -45.3% | 2.5 (1.65 / 2.25) | -27.4% / +25.7% | +1.5 (1.62 / 2.15) | +0.5% / -18.0% | 41.9% | Local | +114.3% | 🟡 Amarillo |
| 11/28 nov | VfB Stuttgart vs Eintracht Frankfurt | 1.77 / 4.10 / 3.75 | -30.7% / +30.2% / +9.0% | 3.5 (1.95 / 1.83) | -78.9% / +63.5% | -0.5 (1.71 / 2.00) | -32.8% / +21.6% | 48.5% | Menos 3.5 | +63.5% | 🟡 Amarillo |
| 11/28 nov | Internazionale vs Genoa | 1.21 / 6.00 / 11.00 | -55.2% / +79.1% / +264.4% | 3.5 (2.05 / 1.74) | -57.7% / +38.2% | -1.5 (1.65 / 2.10) | -53.3% / +50.4% | 52.3% | Visita | +264.4% | 🔴 Rojo |
| 11/28 nov | Real Madrid vs Alavés | 1.13 / 9.50 / 17.00 | -31.0% / +104.4% / +198.6% | 3.5 (1.71 / 2.15) | +33.2% / -52.0% | -2.5 (1.95 / 1.74) | -1.0% / -14.2% | 53.0% | Visita | +198.6% | 🔴 Rojo |
| 11/29 nov | Everton vs Liverpool | 4.50 / 4.00 / 1.74 | +36.3% / +6.3% / -24.9% | 2.5 (1.57 / 2.40) | -15.5% / +10.9% | +0.5 (2.05 / 1.69) | +16.6% / -27.1% | 47.5% | Local | +36.3% | 🟡 Amarillo |
| 11/29 nov | Sassuolo vs Napoli | 4.40 / 4.20 / 1.62 | +31.0% / +0.1% / -24.6% | 2.5 (1.57 / 2.35) | +2.0% / -17.6% | +0.5 (2.20 / 1.61) | +18.0% / -25.5% | 55.0% | Local | +31.0% | 🟡 Amarillo |
| 11/29 nov | Deportivo vs Barcelona | 10.50 / 8.00 / 1.21 | +213.4% / +87.2% / -43.4% | 3.5 (1.62 / 2.30) | +15.4% / -33.4% | +2.5 (1.59 / 2.25) | -15.4% / +5.2% | 58.6% | Local | +213.4% | 🔴 Rojo |
| 11/29 nov | Arsenal vs Manchester City | 2.00 / 3.75 / 3.55 | +15.6% / -9.0% / -36.4% | 2.5 (1.65 / 2.25) | -8.7% / +0.1% | -0.5 (1.91 / 1.80) | +10.4% / -24.1% | 43.2% | Local | +15.6% | 🟡 Amarillo |
| 11/29 nov | Borussia Dortmund vs Bayer Leverkusen | 2.05 / 3.80 / 3.00 | +1.9% / +7.9% / -34.3% | 3.5 (2.15 / 1.69) | -54.3% / +33.0% | -0.5 (2.05 / 1.69) | +1.9% / -15.1% | 49.9% | Menos 3.5 | +33.0% | 🟡 Amarillo |
| 11/29 nov | Como vs Juventus | 1.95 / 3.45 / 3.65 | -17.9% / +12.2% / -7.2% | 2.5 (1.83 / 1.95) | -17.0% / +6.9% | -0.5 (1.91 / 1.77) | -19.7% / +2.5% | 46.2% | Empate | +12.2% | 🟡 Amarillo |
| 11/28 nov | Atlas vs Toluca | 2.80 / 3.80 / 2.30 | -10.2% / -6.4% / -0.4% | 3.5 (2.15 / 1.65) | +60.4% / -58.2% | +0.5 (1.61 / 2.20) | -8.9% / -4.7% | 62.9% | Más 3.5 | +60.4% | 🟢 Verde |
| 11/28 nov | América vs Monterrey | 1.95 / 3.35 / 4.00 | -21.1% / +0.4% / +18.4% | 2.5 (1.74 / 2.00) | -8.2% / -5.4% | -0.5 (1.87 / 1.80) | -24.4% / +7.2% | 53.1% | Visita | +18.4% | 🟡 Amarillo |
| 11/29 nov | Guadalajara vs Pachuca | 1.62 / 3.95 / 4.90 | -35.9% / +19.4% / +48.8% | 2.5 (1.62 / 2.15) | -15.9% / +3.7% | -0.5 (1.59 / 2.15) | -37.4% / +30.2% | 52.3% | Visita | +48.8% | 🟡 Amarillo |
| 11/29 nov | Cruz Azul vs León | pendiente | — | — | — | — | — | 57.6% | — | — | ⏳ Pendiente |
| 11/28 nov | Leeds United vs Coventry City | 1.47 / 4.60 / 6.50 | -20.9% / +19.3% / +30.7% | 2.5 (1.65 / 2.25) | -4.7% / -5.4% | -1.5 (2.20 / 1.61) | -5.1% / -8.7% | 51.4% | Visita | +30.7% | 🔴 Rojo |
| 11/28 nov | Ipswich Town vs Aston Villa | 3.35 / 3.70 / 2.10 | +31.2% / +5.9% / -32.3% | 2.5 (1.61 / 2.35) | -6.3% / -2.1% | +0.5 (1.71 / 2.00) | +16.2% / -35.6% | 57.4% | Local | +31.2% | 🟡 Amarillo |
| 11/28 nov | Real Betis vs Rayo Vallecano | 1.62 / 4.20 / 5.25 | -29.2% / +24.5% / +40.7% | 2.5 (1.59 / 2.35) | -15.5% / +9.9% | -0.5 (1.57 / 2.25) | -31.6% / +27.0% | 53.2% | Visita | +40.7% | 🟡 Amarillo |
| 11/28 nov | Málaga vs Athletic Club | 4.70 / 3.85 / 1.74 | +43.2% / -6.6% / -21.2% | 2.5 (1.80 / 2.00) | +18.4% / -31.5% | +0.5 (2.10 / 1.67) | +14.9% / -24.5% | 57.4% | Local | +43.2% | 🟡 Amarillo |
| 11/28 nov | FC Cologne vs SV Elversberg | 2.00 / 3.60 / 3.30 | -19.1% / +11.4% / -5.6% | 2.5 (1.62 / 2.30) | -19.7% / +16.4% | -0.5 (1.95 / 1.77) | -21.0% / +5.4% | 50.3% | Menos 2.5 | +16.4% | 🟡 Amarillo |
| 11/28 nov | Mainz vs 1. FC Union Berlin | 1.45 / 4.50 / 5.75 | -29.4% / +28.3% / +32.0% | 3.5 (2.25 / 1.62) | -46.0% / +23.5% | -1.5 (2.15 / 1.62) | -20.9% / +2.7% | 51.8% | Visita | +32.0% | 🔴 Rojo |
| 11/28 nov | SC Paderborn 07 vs Schalke 04 | 2.60 / 3.35 / 2.50 | +16.4% / +18.9% / -50.6% | 2.5 (1.65 / 2.25) | -33.4% / +33.9% | +0.5 (1.50 / 2.40) | +20.4% / -52.6% | 39.3% | Menos 2.5 | +33.9% | 🟡 Amarillo |
| 11/28 nov | Frosinone vs Parma | 1.40 / 5.00 / 6.00 | -25.9% / +26.0% / +31.1% | 3.5 (1.87 / 1.91) | +24.9% / -36.7% | -1.5 (1.95 / 1.74) | -14.4% / -2.2% | 61.5% | Visita | +31.1% | 🔴 Rojo |
| 11/28 nov | Torino vs Lazio | 3.55 / 3.40 / 2.00 | +8.0% / -14.9% / -10.9% | 2.5 (1.77 / 2.05) | +8.1% / -20.2% | +0.5 (1.77 / 1.95) | -1.9% / -13.0% | 53.1% | Más 2.5 | +8.1% | 🟡 Amarillo |
| 11/29 nov | Brighton & Hove Albion vs Newcastle United | 1.56 / 4.50 / 5.50 | -20.9% / +29.7% / +12.0% | 3.5 (2.35 / 1.61) | -68.1% / +38.8% | -1.5 (2.40 / 1.50) | -9.2% / -6.8% | 45.5% | Menos 3.5 | +38.8% | 🟡 Amarillo |
| 11/29 nov | Crystal Palace vs Hull City | 1.95 / 3.65 / 3.85 | -36.4% / +6.3% / +47.4% | 2.5 (1.80 / 2.00) | -9.4% / -0.7% | -0.5 (1.87 / 1.83) | -39.1% / +23.6% | 48.3% | Visita | +47.4% | 🟡 Amarillo |
| 11/29 nov | Fulham vs AFC Bournemouth | 2.90 / 3.45 / 2.45 | -10.0% / +27.3% / -21.5% | 2.5 (1.80 / 2.00) | -28.1% / +20.2% | +0.5 (1.54 / 2.30) | +4.7% / -26.3% | 39.2% | Empate | +27.3% | 🟡 Amarillo |
| 11/29 nov | Sunderland vs Tottenham Hotspur | 4.00 / 3.45 / 1.95 | +19.4% / +17.0% / -29.3% | 2.5 (1.95 / 1.83) | -19.5% / +7.8% | +0.5 (1.83 / 1.83) | +16.9% / -33.6% | 39.2% | AH local +0.5 | +19.5% | 🟡 Amarillo |
| 11/29 nov | Valencia vs Osasuna | 2.15 / 3.20 / 3.60 | -26.0% / +5.7% / +17.2% | 2.5 (2.25 / 1.62) | -1.2% / -8.9% | -0.5 (2.05 / 1.69) | -29.5% / +10.8% | 44.5% | Visita | +17.2% | 🟡 Amarillo |
| 11/29 nov | Celta Vigo vs Villarreal | 2.75 / 3.55 / 2.50 | -10.4% / +7.4% / -7.1% | 2.5 (1.77 / 2.05) | -15.8% / +7.4% | +0.5 (1.53 / 2.35) | -4.1% / -12.6% | 46.3% | Menos 2.5 | +7.4% | 🟡 Amarillo |
| 11/29 nov | Real Sociedad vs Sevilla | 2.10 / 3.65 / 3.30 | +7.6% / -5.9% / -24.2% | 2.5 (1.77 / 2.05) | +17.5% / -31.2% | -0.5 (2.00 / 1.71) | +2.5% / -16.4% | 61.8% | Más 2.5 | +17.5% | 🟡 Amarillo |
| 11/29 nov | SC Freiburg vs RB Leipzig | 2.70 / 3.75 / 2.30 | +8.6% / +2.2% / -25.2% | 3.5 (2.20 / 1.67) | +33.3% / -34.3% | +0.5 (1.59 / 2.20) | +7.2% / -28.4% | 63.1% | Más 3.5 | +33.3% | 🟢 Verde |
| 11/29 nov | TSG Hoffenheim vs FC Augsburg | 1.67 / 4.50 / 3.90 | -10.6% / +13.8% / -17.9% | 3.5 (1.77 / 2.00) | -1.1% / -11.8% | -0.5 (1.65 / 2.15) | -11.7% / -0.4% | 58.1% | Empate | +13.8% | 🟡 Amarillo |
| 11/29 nov | Udinese vs Fiorentina | 3.00 / 3.40 / 2.20 | +10.1% / -4.7% / -22.4% | 2.5 (1.69 / 2.15) | +0.7% / -13.2% | +0.5 (1.65 / 2.15) | +6.5% / -24.1% | 57.8% | Local | +10.1% | 🟡 Amarillo |
| 11/29 nov | AS Roma vs Monza | 1.18 / 7.00 / 11.00 | -27.9% / +49.1% / +94.4% | 3.5 (1.83 / 1.95) | +68.7% / -84.5% | -2.5 (2.20 / 1.61) | +16.1% / -24.2% | 60.5% | Visita | +94.4% | 🔴 Rojo |
| 11/28 nov | FC Cincinnati vs Nashville SC | 3.50 / 3.75 / 1.91 | +29.4% / +27.5% / -44.6% | 2.5 (1.56 / 2.40) | -32.8% / +36.4% | +0.5 (1.83 / 1.87) | +30.1% / -45.7% | 44.4% | Menos 2.5 | +36.4% | 🟡 Amarillo |
| 11/28 nov | LAFC vs St. Louis CITY SC | 1.54 / 4.30 / 5.00 | -31.6% / +21.5% / +36.7% | 2.5 (1.56 / 2.40) | -7.4% / -2.8% | -1.5 (2.35 / 1.53) | -19.5% / +0.4% | 58.1% | Visita | +36.7% | 🟡 Amarillo |
| 11/28 nov | Portland Timbers vs FC Dallas | 2.25 / 3.65 / 2.75 | -14.8% / +4.6% / -7.9% | 3.5 (2.20 / 1.67) | -25.7% / +10.3% | -0.5 (2.20 / 1.61) | -16.7% / -0.2% | 56.6% | Menos 3.5 | +10.3% | 🟡 Amarillo |
| 11/29 nov | Çorum FK vs Kocaelispor | 1.95 / 3.45 / 3.80 | -35.1% / -5.5% / +49.7% | 2.5 (1.91 / 1.83) | +10.2% / -22.5% | -0.5 (1.91 / 1.80) | -36.6% / +20.2% | 54.4% | Visita | +49.7% | 🟡 Amarillo |
| 11/29 nov | Eyupspor vs Istanbul Basaksehir | 6.50 / 5.00 / 1.42 | +82.4% / +11.3% / -29.6% | 2.5 (1.56 / 2.35) | -4.9% / -8.7% | +1.5 (1.67 / 2.05) | -16.1% / +1.8% | 42.5% | Local | +82.4% | 🟡 Amarillo |
| 11/29 nov | Fenerbahce vs Erzurum BB | 1.22 / 6.50 / 12.00 | -38.1% / +75.6% / +168.5% | 3.5 (2.35 / 1.56) | -10.9% / -3.4% | -1.5 (1.65 / 2.10) | -34.6% / +26.5% | 55.2% | Visita | +168.5% | 🔴 Rojo |
| 11/29 nov | ADO Den Haag vs FC Utrecht | 2.65 / 3.70 / 2.40 | +4.9% / +4.5% / -22.8% | 2.5 (1.57 / 2.30) | -5.3% / -8.6% | +0.5 (1.56 / 2.30) | +5.5% / -26.0% | 58.9% | Spread local +0.5 | +5.5% | 🟡 Amarillo |
| 11/29 nov | Feyenoord Rotterdam vs Ajax Amsterdam | 2.20 / 4.00 / 2.85 | -34.4% / -6.2% / +33.2% | 3.5 (1.95 / 1.80) | +34.0% / -43.6% | -0.5 (2.15 / 1.65) | -35.9% / +15.5% | 57.8% | Más 3.5 | +34.0% | 🟡 Amarillo |
| 11/29 nov | Fortuna Sittard vs Heerenveen | 3.55 / 3.80 / 1.95 | +18.5% / +7.9% / -25.3% | 3.5 (2.30 / 1.57) | -44.0% / +18.9% | +0.5 (1.83 / 1.87) | +13.2% / -28.5% | 51.7% | Menos 3.5 | +18.9% | 🟡 Amarillo |
| 11/29 nov | PEC Zwolle vs AZ Alkmaar | 5.25 / 4.70 / 1.53 | +144.0% / +35.5% / -62.3% | 3.5 (2.10 / 1.69) | -44.5% / +24.3% | +1.5 (1.56 / 2.30) | +17.1% / -43.2% | 53.6% | Local | +144.0% | 🟡 Amarillo |
| 11/29 nov | NEC Nijmegen vs FC Twente | 4.00 / 4.30 / 1.74 | +15.4% / -2.7% / -15.5% | 3.5 (1.91 / 1.83) | +27.3% / -38.9% | +0.5 (2.05 / 1.67) | +5.5% / -19.1% | 54.0% | Más 3.5 | +27.3% | 🟡 Amarillo |

**Resumen:** 2 verdes, 38 amarillos, 10 rojos, 1 pendientes, 0 terminados sin momio.
Único(s) sin valor: Werder Bremen–Borussia Mönchengladbach (mejor EV -0.1%, Más 3.5), Hamburg SV–Bayern Munich (mejor EV +150.9%, Local), Internazionale–Genoa (mejor EV +264.4%, Visita), Real Madrid–Alavés (mejor EV +198.6%, Visita), Deportivo–Barcelona (mejor EV +213.4%, Local), Leeds United–Coventry City (mejor EV +30.7%, Visita), Mainz–1. FC Union Berlin (mejor EV +32.0%, Visita), Frosinone–Parma (mejor EV +31.1%, Visita), AS Roma–Monza (mejor EV +94.4%, Visita), Fenerbahce–Erzurum BB (mejor EV +168.5%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
