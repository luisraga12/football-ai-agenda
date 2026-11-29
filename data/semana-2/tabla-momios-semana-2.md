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
| 11/29 nov | Everton vs Liverpool | 4.70 / 3.95 / 1.71 | +42.4% / +4.9% / -26.0% | 2.5 (1.61 / 2.35) | -13.6% / +8.6% | +0.5 (2.05 / 1.67) | +16.6% / -28.1% | 47.5% | Local | +42.4% | 🟡 Amarillo |
| 11/29 nov | Sassuolo vs Napoli | 4.20 / 3.90 / 1.71 | +25.1% / -7.0% / -20.5% | 2.5 (1.59 / 2.35) | +3.1% / -17.6% | +0.5 (2.05 / 1.69) | +9.9% / -21.6% | 55.0% | Local | +25.1% | 🟡 Amarillo |
| 11/29 nov | Deportivo vs Barcelona | 11.00 / 7.50 / 1.21 | +228.3% / +75.5% / -43.4% | 3.5 (1.74 / 2.05) | +23.7% / -40.6% | +1.5 (2.25 / 1.56) | +19.8% / -27.3% | 58.6% | Local | +228.3% | 🔴 Rojo |
| 11/29 nov | Arsenal vs Manchester City | 2.05 / 3.70 / 3.40 | +18.5% / -10.2% / -39.1% | 2.5 (1.62 / 2.30) | -9.8% / +2.3% | -0.5 (1.95 / 1.74) | +12.9% / -26.6% | 43.2% | Local | +18.5% | 🟡 Amarillo |
| 11/29 nov | Borussia Dortmund vs Bayer Leverkusen | 2.05 / 3.80 / 3.05 | +1.9% / +7.9% / -33.3% | 3.5 (1.95 / 1.83) | -58.5% / +44.3% | -0.5 (2.00 / 1.74) | -0.5% / -12.5% | 49.9% | Menos 3.5 | +44.3% | 🟡 Amarillo |
| 11/29 nov | Como vs Juventus | 1.87 / 3.35 / 4.10 | -21.4% / +8.9% / +4.2% | 2.5 (1.91 / 1.87) | -13.6% / +2.4% | -0.5 (1.83 / 1.87) | -22.9% / +8.3% | 46.2% | Empate | +8.9% | 🟡 Amarillo |
| 11/28 nov | Atlas vs Toluca | 2.85 / 3.95 / 2.20 | -8.6% / -2.7% / -4.7% | 3.5 (2.15 / 1.65) | +60.4% / -58.2% | +0.5 (1.65 / 2.10) | -6.7% / -9.1% | 62.9% | Más 3.5 | +60.4% | 🟢 Verde |
| 11/28 nov | América vs Monterrey | 1.95 / 3.35 / 4.00 | -21.1% / +0.4% / +18.4% | 2.5 (1.74 / 2.00) | -8.2% / -5.4% | -0.5 (1.87 / 1.80) | -24.4% / +7.2% | 53.1% | Visita | +18.4% | 🟡 Amarillo |
| 11/29 nov | Guadalajara vs Pachuca | 1.62 / 4.00 / 5.25 | -35.9% / +20.9% / +59.4% | 2.5 (1.77 / 1.95) | -8.4% / -5.9% | -0.5 (1.57 / 2.25) | -38.1% / +36.3% | 52.3% | Visita | +59.4% | 🟡 Amarillo |
| 11/29 nov | Cruz Azul vs León | 1.83 / 3.85 / 3.90 | -20.2% / +9.7% / +9.1% | 2.5 (1.69 / 2.10) | -0.8% / -13.3% | -0.5 (1.80 / 1.91) | -21.6% / +7.8% | 57.6% | AH visitante +0.5 | +14.4% | 🟡 Amarillo |
| 11/28 nov | Leeds United vs Coventry City | 1.47 / 4.60 / 6.50 | -20.9% / +19.3% / +30.7% | 2.5 (1.65 / 2.25) | -4.7% / -5.4% | -1.5 (2.20 / 1.61) | -5.1% / -8.7% | 51.4% | Visita | +30.7% | 🔴 Rojo |
| 11/28 nov | Ipswich Town vs Aston Villa | 3.35 / 3.70 / 2.10 | +31.2% / +5.9% / -32.3% | 2.5 (1.61 / 2.35) | -6.3% / -2.1% | +0.5 (1.71 / 2.00) | +16.2% / -35.6% | 57.4% | Local | +31.2% | 🟡 Amarillo |
| 11/28 nov | Real Betis vs Rayo Vallecano | 1.62 / 4.20 / 5.25 | -29.2% / +24.5% / +40.7% | 2.5 (1.59 / 2.35) | -15.5% / +9.9% | -0.5 (1.57 / 2.25) | -31.6% / +27.0% | 53.2% | Visita | +40.7% | 🟡 Amarillo |
| 11/28 nov | Málaga vs Athletic Club | 4.70 / 3.85 / 1.74 | +43.2% / -6.6% / -21.2% | 2.5 (1.80 / 2.00) | +18.4% / -31.5% | +0.5 (2.10 / 1.67) | +14.9% / -24.5% | 57.4% | Local | +43.2% | 🟡 Amarillo |
| 11/28 nov | FC Cologne vs SV Elversberg | 2.00 / 3.60 / 3.30 | -19.1% / +11.4% / -5.6% | 2.5 (1.62 / 2.30) | -19.7% / +16.4% | -0.5 (1.95 / 1.77) | -21.0% / +5.4% | 50.3% | Menos 2.5 | +16.4% | 🟡 Amarillo |
| 11/28 nov | Mainz vs 1. FC Union Berlin | 1.45 / 4.50 / 5.75 | -29.4% / +28.3% / +32.0% | 3.5 (2.25 / 1.62) | -46.0% / +23.5% | -1.5 (2.15 / 1.62) | -20.9% / +2.7% | 51.8% | Visita | +32.0% | 🔴 Rojo |
| 11/28 nov | SC Paderborn 07 vs Schalke 04 | 2.60 / 3.35 / 2.50 | +16.4% / +18.9% / -50.6% | 2.5 (1.65 / 2.25) | -33.4% / +33.9% | +0.5 (1.50 / 2.40) | +20.4% / -52.6% | 39.3% | Menos 2.5 | +33.9% | 🟡 Amarillo |
| 11/28 nov | Frosinone vs Parma | 1.40 / 5.00 / 6.00 | -25.9% / +26.0% / +31.1% | 3.5 (1.87 / 1.91) | +24.9% / -36.7% | -1.5 (1.95 / 1.74) | -14.4% / -2.2% | 61.5% | Visita | +31.1% | 🔴 Rojo |
| 11/28 nov | Torino vs Lazio | 3.55 / 3.40 / 2.00 | +8.0% / -14.9% / -10.9% | 2.5 (1.77 / 2.05) | +8.1% / -20.2% | +0.5 (1.77 / 1.95) | -1.9% / -13.0% | 53.1% | Más 2.5 | +8.1% | 🟡 Amarillo |
| 11/29 nov | Brighton & Hove Albion vs Newcastle United | 1.53 / 4.60 / 5.75 | -22.4% / +32.6% / +17.0% | 3.5 (2.35 / 1.61) | -68.1% / +38.8% | -1.5 (2.30 / 1.54) | -13.0% / -4.2% | 45.5% | Menos 3.5 | +38.8% | 🟡 Amarillo |
| 11/29 nov | Crystal Palace vs Hull City | 1.95 / 3.65 / 3.75 | -36.4% / +6.3% / +43.6% | 2.5 (1.71 / 2.15) | -13.7% / +6.8% | -0.5 (1.87 / 1.83) | -39.1% / +23.6% | 48.3% | Visita | +43.6% | 🟡 Amarillo |
| 11/29 nov | Fulham vs AFC Bournemouth | 2.85 / 3.40 / 2.50 | -11.5% / +25.4% / -19.9% | 2.5 (1.83 / 1.95) | -26.8% / +17.3% | +0.5 (1.53 / 2.35) | +3.7% / -24.7% | 39.2% | Empate | +25.4% | 🟡 Amarillo |
| 11/29 nov | Sunderland vs Tottenham Hotspur | 4.10 / 3.50 / 1.91 | +22.4% / +18.7% / -30.8% | 2.5 (2.00 / 1.80) | -17.6% / +5.8% | +0.5 (1.83 / 1.87) | +16.9% / -32.3% | 39.2% | Local | +22.4% | 🟡 Amarillo |
| 11/29 nov | Valencia vs Osasuna | 2.15 / 3.20 / 3.60 | -26.0% / +5.7% / +17.2% | 2.5 (2.30 / 1.62) | +1.0% / -8.9% | -0.5 (2.10 / 1.67) | -27.7% / +9.3% | 44.5% | Visita | +17.2% | 🟡 Amarillo |
| 11/29 nov | Celta Vigo vs Villarreal | 2.50 / 3.40 / 2.85 | -18.6% / +2.9% / +5.9% | 2.5 (1.77 / 2.05) | -15.8% / +7.4% | -0.5 (2.35 / 1.53) | -23.4% / +2.9% | 46.3% | Menos 2.5 | +7.4% | 🟡 Amarillo |
| 11/29 nov | Real Sociedad vs Sevilla | 2.15 / 3.55 / 3.35 | +10.2% / -8.5% / -23.0% | 2.5 (1.69 / 2.20) | +12.2% / -26.1% | -0.5 (2.05 / 1.69) | +5.0% / -17.6% | 61.8% | Más 2.5 | +12.2% | 🟡 Amarillo |
| 11/29 nov | SC Freiburg vs RB Leipzig | 2.50 / 3.60 / 2.45 | +0.6% / -1.9% / -20.3% | 3.5 (2.15 / 1.67) | +30.3% / -34.3% | +0.5 (1.51 / 2.40) | +2.1% / -21.9% | 63.1% | Más 3.5 | +30.3% | 🟢 Verde |
| 11/29 nov | TSG Hoffenheim vs FC Augsburg | 1.80 / 4.10 / 3.55 | -3.4% / +3.7% / -25.3% | 3.5 (1.67 / 2.20) | -6.8% / -3.0% | -0.5 (1.77 / 1.95) | -5.1% / -9.5% | 58.1% | Empate | +3.7% | 🟡 Amarillo |
| 11/29 nov | Udinese vs Fiorentina | 3.25 / 3.25 / 2.15 | +19.3% / -8.9% / -24.1% | 2.5 (1.87 / 1.91) | +11.4% / -22.9% | +0.5 (1.67 / 2.10) | +7.9% / -25.9% | 57.8% | Local | +19.3% | 🟡 Amarillo |
| 11/29 nov | AS Roma vs Monza | 1.24 / 6.00 / 9.50 | -24.6% / +27.8% / +67.9% | 3.5 (1.83 / 1.95) | +68.7% / -84.5% | -1.5 (1.67 / 2.10) | -6.2% / -8.1% | 60.5% | Más 3.5 | +68.7% | 🟡 Amarillo |
| 11/28 nov | FC Cincinnati vs Nashville SC | 3.50 / 3.75 / 1.91 | +29.4% / +27.5% / -44.6% | 2.5 (1.56 / 2.40) | -32.8% / +36.4% | +0.5 (1.83 / 1.87) | +30.1% / -45.7% | 44.4% | Menos 2.5 | +36.4% | 🟡 Amarillo |
| 11/28 nov | LAFC vs St. Louis CITY SC | 1.54 / 4.30 / 5.00 | -31.6% / +21.5% / +36.7% | 2.5 (1.56 / 2.40) | -7.4% / -2.8% | -1.5 (2.35 / 1.53) | -19.5% / +0.4% | 58.1% | Visita | +36.7% | 🟡 Amarillo |
| 11/28 nov | Portland Timbers vs FC Dallas | 2.25 / 3.65 / 2.75 | -14.8% / +4.6% / -7.9% | 3.5 (2.20 / 1.67) | -25.7% / +10.3% | -0.5 (2.20 / 1.61) | -16.7% / -0.2% | 56.6% | Menos 3.5 | +10.3% | 🟡 Amarillo |
| 11/29 nov | Çorum FK vs Kocaelispor | 2.10 / 3.35 / 3.45 | -30.2% / -8.3% / +35.9% | 2.5 (1.91 / 1.80) | +10.2% / -23.9% | -0.5 (2.05 / 1.69) | -31.9% / +12.8% | 54.4% | Visita | +35.9% | 🟡 Amarillo |
| 11/29 nov | Eyupspor vs Istanbul Basaksehir | 7.00 / 5.00 / 1.40 | +96.5% / +11.3% / -30.5% | 2.5 (1.56 / 2.35) | -4.9% / -8.7% | +1.5 (1.71 / 2.00) | -13.7% / -0.7% | 42.5% | Local | +96.5% | 🟡 Amarillo |
| 11/29 nov | Fenerbahce vs Erzurum BB | 1.22 / 6.50 / 12.00 | -38.1% / +75.6% / +168.5% | 3.5 (2.35 / 1.54) | -10.9% / -4.4% | -1.5 (1.67 / 2.10) | -33.7% / +26.5% | 55.2% | Visita | +168.5% | 🔴 Rojo |
| 11/29 nov | ADO Den Haag vs FC Utrecht | 2.75 / 3.70 / 2.35 | +8.8% / +4.5% / -24.4% | 3.5 (2.30 / 1.57) | -3.7% / -8.6% | +0.5 (1.57 / 2.25) | +6.6% / -27.6% | 58.9% | Local | +8.8% | 🟡 Amarillo |
| 11/29 nov | Feyenoord Rotterdam vs Ajax Amsterdam | 2.20 / 4.00 / 2.85 | -34.4% / -6.2% / +33.2% | 3.5 (1.91 / 1.80) | +31.0% / -43.6% | -0.5 (2.10 / 1.67) | -37.4% / +17.0% | 57.8% | Visita | +33.2% | 🟡 Amarillo |
| 11/29 nov | Fortuna Sittard vs Heerenveen | 3.65 / 3.85 / 1.91 | +21.8% / +9.3% / -27.0% | 3.5 (2.20 / 1.62) | -46.4% / +22.9% | +0.5 (1.87 / 1.83) | +15.5% / -29.9% | 51.7% | Menos 3.5 | +22.9% | 🟡 Amarillo |
| 11/29 nov | PEC Zwolle vs AZ Alkmaar | 5.50 / 4.70 / 1.51 | +155.6% / +35.5% / -62.6% | 3.5 (2.10 / 1.69) | -44.5% / +24.3% | +1.5 (1.59 / 2.20) | +19.6% / -45.7% | 53.6% | Local | +155.6% | 🟡 Amarillo |
| 11/29 nov | NEC Nijmegen vs FC Twente | 3.40 / 4.10 / 1.91 | -1.9% / -7.3% / -7.4% | 3.5 (1.80 / 1.91) | +20.0% / -36.3% | +0.5 (1.83 / 1.87) | -5.6% / -9.3% | 54.0% | Más 3.5 | +20.0% | 🟡 Amarillo |
| 11/29 nov | AJ Auxerre vs Marseille | 3.70 / 3.80 / 1.95 | +26.1% / -3.9% / -20.7% | 2.5 (1.67 / 2.20) | +15.5% / -32.5% | +0.5 (1.83 / 1.87) | +8.9% / -24.0% | 64.9% | Local | +26.1% | 🟡 Amarillo |
| 11/29 nov | Toulouse vs Stade Rennais | 2.20 / 3.75 / 3.10 | +19.6% / -6.0% / -36.2% | 3.5 (2.30 / 1.61) | +27.0% / -28.0% | -0.5 (2.10 / 1.65) | +14.2% / -24.9% | 57.3% | Más 3.5 | +27.0% | 🟡 Amarillo |
| 11/29 nov | Lyon vs AS Monaco | 2.30 / 3.40 / 3.15 | +7.1% / +5.3% / -29.3% | 2.5 (1.87 / 1.91) | -12.9% / +2.0% | -0.5 (2.20 / 1.61) | +2.4% / -14.2% | 46.0% | Local | +7.1% | 🟡 Amarillo |
| 11/29 nov | Boca Juniors vs Gimnasia La Plata | 1.36 / 4.80 / 8.50 | -34.6% / +54.2% / +69.5% | 2.5 (1.77 / 1.95) | -23.7% / +11.0% | -1.5 (2.00 / 1.71) | -32.3% / +13.4% | 41.2% | Visita | +69.5% | 🔴 Rojo |
| 11/29 nov | Corinthians vs Grêmio | 1.62 / 3.75 / 5.75 | -33.0% / +20.1% / +53.9% | 2.5 (1.95 / 1.80) | -9.2% / -3.7% | -0.5 (1.56 / 2.25) | -35.9% / +32.3% | 47.6% | Visita | +53.9% | 🟡 Amarillo |
| 11/29 nov | Internacional vs Red Bull Bragantino | 2.05 / 3.60 / 3.35 | -23.7% / +0.2% / +17.0% | 2.5 (1.71 / 2.05) | +4.6% / -20.1% | -0.5 (2.00 / 1.74) | -25.5% / +9.3% | 59.1% | AH visitante +0.5 | +17.6% | 🟡 Amarillo |
| 11/29 nov | Mirassol vs Athletico-PR | 2.00 / 3.40 / 3.85 | -20.7% / +3.8% / +14.9% | 2.5 (2.00 / 1.74) | +1.6% / -14.3% | -0.5 (1.91 / 1.80) | -24.3% / +8.6% | 51.5% | Visita | +14.9% | 🟡 Amarillo |
| 11/29 nov | Atlético-MG vs Vasco da Gama | 2.35 / 3.40 / 2.95 | -19.9% / -0.3% / +8.0% | 2.5 (1.87 / 1.87) | -3.4% / -9.6% | -0.5 (2.25 / 1.57) | -23.3% / +3.6% | 50.5% | Visita | +8.0% | 🟡 Amarillo |
| 11/29 nov | Independiente Medellín vs Once Caldas | 2.20 / 3.05 / 3.35 | +10.4% / -9.3% / -32.7% | 2.5 (2.15 / 1.65) | +0.2% / -12.1% | -0.5 (2.15 / 1.62) | +7.9% / -19.1% | 43.6% | Local | +10.4% | 🟡 Amarillo |

**Resumen:** 2 verdes, 48 amarillos, 10 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Werder Bremen–Borussia Mönchengladbach (mejor EV -0.1%, Más 3.5), Hamburg SV–Bayern Munich (mejor EV +150.9%, Local), Internazionale–Genoa (mejor EV +264.4%, Visita), Real Madrid–Alavés (mejor EV +198.6%, Visita), Deportivo–Barcelona (mejor EV +228.3%, Local), Leeds United–Coventry City (mejor EV +30.7%, Visita), Mainz–1. FC Union Berlin (mejor EV +32.0%, Visita), Frosinone–Parma (mejor EV +31.1%, Visita), Fenerbahce–Erzurum BB (mejor EV +168.5%, Visita), Boca Juniors–Gimnasia La Plata (mejor EV +69.5%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
