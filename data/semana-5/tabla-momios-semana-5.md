# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-18.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.31 / 5.75 / 7.00 | -18.2% / +48.7% / -17.5% | 3.5 (1.65 / 2.25) | -82.8% / +101.4% | -1.5 (1.77 / 1.91) | -45.6% / +32.2% | 48.1% | Total 1.5 menos | +323.2% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 3.05 / 3.75 / 2.05 | -14.6% / -3.3% / -5.2% | 3.5 (1.95 / 1.83) | +30.7% / -39.4% | +0.5 (1.71 / 2.00) | -7.8% / -7.6% | 63.6% | Más 3.5 | +30.7% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 9.00 / 5.75 / 1.26 | +28.8% / +21.5% / -18.5% | 3.5 (2.15 / 1.67) | +14.4% / -22.0% | +1.5 (2.00 / 1.71) | -16.0% / -0.6% | 57.9% | Córners más 9.5 | +39.0% | 🟡 Amarillo |
| 2026-12-18 | Telstar vs Willem II | 1.67 / 3.95 / 4.80 | -55.8% / +23.8% / +102.4% | 2.5 (1.69 / 2.10) | -22.4% / +13.5% | -0.5 (1.62 / 2.15) | -56.9% / +58.0% | 46.5% | DNB visitante | +119.5% | 🟢 Verde |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.1% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 7.00 / 5.00 / 1.41 | +36.9% / +29.0% / -23.0% | 3.5 (2.20 / 1.62) | -26.9% / +8.5% | +1.5 (1.71 / 2.00) | -15.3% / +1.2% | 55.7% | Local | +36.9% | 🔴 Rojo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.50 / 4.30 / 5.50 | -22.7% / +28.5% / +2.1% | 2.5 (1.67 / 2.15) | -24.4% / +17.4% | -1.5 (2.35 / 1.54) | -16.0% / -1.0% | 42.8% | Total 1.5 menos | +137.3% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.39 / 5.00 / 8.00 | -24.1% / +30.8% / +54.7% | 3.5 (2.35 / 1.59) | -4.4% / -5.8% | -1.5 (1.95 / 1.74) | -27.3% / +9.3% | 57.4% | Visita | +54.7% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.85 / 3.60 | -6.4% / +15.5% / -20.6% | 2.5 (1.61 / 2.30) | -23.1% / +19.8% | -0.5 (1.87 / 1.83) | -10.4% / -4.6% | 45.8% | Total 1.5 menos | +89.7% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.75 / 4.40 | -2.3% / -1.5% / -14.4% | 2.5 (1.95 / 1.83) | +8.2% / -18.3% | -0.5 (1.74 / 1.95) | -5.5% / -10.7% | 49.5% | Más 2.5 | +8.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.83 / 3.95 / 3.95 | -23.9% / +26.4% / +4.7% | 2.5 (1.62 / 2.30) | -25.1% / +23.9% | -0.5 (1.80 / 1.91) | -25.3% / +11.7% | 47.4% | Total 1.5 menos | +113.2% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.26 / 6.50 / 9.50 | -37.9% / +71.3% / +130.4% | 3.5 (2.05 / 1.77) | -38.3% / +23.6% | -1.5 (1.65 / 2.10) | -56.3% / +54.3% | 52.7% | Visita | +130.4% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.50 / 16.00 | -16.0% / +71.5% / +43.4% | 4.5 (1.91 / 1.91) | +57.9% / -67.0% | -2.5 (1.74 / 2.00) | -2.1% / -12.5% | 53.4% | Empate | +71.5% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 3.15 / 3.60 / 2.20 | -38.0% / -2.9% / +17.4% | 2.5 (1.77 / 2.05) | -11.9% / +2.9% | +0.5 (1.65 / 2.10) | -23.2% / +12.0% | 47.9% | Total 1.5 menos | +59.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.56 / 4.70 / 5.25 | -17.3% / +28.6% / +2.1% | 3.5 (2.15 / 1.71) | -47.2% / +29.3% | -1.5 (2.35 / 1.54) | -12.8% / -3.1% | 51.8% | Córners menos 9.5 | +38.0% | 🟢 Verde |
| 2026-12-19 | Valencia vs Espanyol | 2.15 / 3.35 / 3.50 | -18.7% / +23.9% / -11.7% | 2.5 (2.10 / 1.74) | -15.3% / +3.9% | -0.5 (2.05 / 1.69) | -22.5% / +5.1% | 41.1% | Total 1.5 menos | +134.9% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.44 / 5.00 / 5.25 | -13.1% / +21.3% / -18.4% | 3.5 (1.61 / 2.30) | -52.7% / +62.3% | -1.5 (2.00 / 1.71) | -13.0% / -3.2% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.61 / 4.40 / 4.30 | +1.7% / -2.9% / -37.1% | 3.5 (1.91 / 1.83) | +54.9% / -65.4% | -0.5 (1.59 / 2.20) | +0.6% / -19.3% | 65.9% | Más 3.5 | +54.9% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.95 / 3.70 / 3.30 | -34.0% / -0.4% / +29.6% | 2.5 (1.57 / 2.40) | -4.5% / -5.8% | -0.5 (1.91 / 1.77) | -35.5% / +17.1% | 57.1% | Visita | +29.6% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 1.95 / 4.10 / 3.05 | -27.6% / +13.8% / +7.3% | 3.5 (1.80 / 2.00) | -11.9% / +2.2% | -0.5 (1.91 / 1.77) | -29.2% / +11.3% | 60.4% | Córners más 9.5 | +17.7% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.71 / 4.00 / 4.00 | -30.7% / +14.0% / +24.4% | 3.5 (2.30 / 1.62) | -4.1% / -5.3% | -0.5 (1.67 / 2.05) | -32.6% / +22.2% | 57.9% | Visita | +24.4% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 4.00 / 1.57 | +63.3% / +9.8% / -34.9% | 2.5 (1.80 / 1.87) | -4.9% / -11.9% | +0.5 (2.30 / 1.51) | +34.7% / -37.3% | 48.3% | Local | +63.3% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | 2.15 / 3.30 / 3.20 | +21.2% / -22.9% / -35.0% | 2.5 (1.95 / 1.71) | +31.6% / -44.2% | -0.5 (2.05 / 1.62) | +15.5% / -29.1% | 55.0% | Total 3.5 más | +143.9% | 🟢 Verde |
| 2026-12-19 | Volos NFC vs Levadiakos | 3.00 / 3.20 / 2.45 | -16.4% / +2.6% / -1.8% | 2.5 (2.20 / 1.62) | -5.7% / -7.2% | +0.5 (1.54 / 2.30) | -7.7% / -7.8% | 41.0% | Total 1.5 menos | +82.6% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.50 / 3.40 / 2.60 | +24.0% / -2.3% / -43.7% | 2.5 (1.77 / 2.05) | -10.8% / +1.7% | -0.5 (2.40 / 1.51) | +19.1% / -23.8% | 47.0% | Córners más 9.5 | +60.6% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 1.91 / 3.40 / 3.80 | +0.4% / -13.8% / -16.2% | 2.5 (1.71 / 2.10) | +10.7% / -25.6% | -0.5 (1.87 / 1.83) | -1.7% / -13.1% | 57.4% | Total 3.5 más | +51.3% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.87 / 3.55 / 3.80 | -18.0% / +21.0% / -16.2% | 2.5 (1.83 / 1.95) | -22.7% / +12.9% | -0.5 (1.83 / 1.87) | -19.6% / +5.0% | 43.1% | Total 1.5 menos | +117.9% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.95 / 4.00 / 1.77 | -38.0% / -14.3% / +11.2% | 3.5 (2.30 / 1.56) | +54.8% / -49.1% | +0.5 (1.95 / 1.71) | -27.5% / +7.8% | 61.8% | Más 3.5 | +54.8% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.90 / 3.80 / 2.15 | -9.0% / -12.0% / -2.3% | 3.5 (2.10 / 1.65) | +83.1% / -78.9% | +0.5 (1.65 / 2.05) | -10.3% / -6.8% | 64.1% | Total 3.5 más | +84.4% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.55 / 3.60 / 2.50 | +13.3% / +4.1% / -33.4% | 2.5 (1.59 / 2.20) | -12.5% / -1.2% | +0.5 (1.50 / 2.35) | +10.0% / -37.4% | 52.8% | Córners menos 9.5 | +42.2% | 🟢 Verde |
| 2026-12-19 | Alverca vs Gil Vicente | 2.55 / 3.15 / 2.75 | +30.2% / -10.5% / -43.6% | 2.5 (2.05 / 1.69) | +7.3% / -19.5% | -0.5 (2.40 / 1.48) | +22.6% / -27.8% | 52.0% | Local | +30.2% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.87 / 3.45 / 4.10 | -21.4% / +20.3% / -5.3% | 2.5 (2.05 / 1.69) | -14.5% / -1.5% | -0.5 (1.80 / 1.87) | -24.3% / +8.4% | 42.5% | Total 1.5 menos | +109.8% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.18 / 7.00 / 12.00 | -8.0% / +10.3% / -22.7% | 3.5 (1.87 / 1.83) | +10.8% / -25.4% | -1.5 (1.51 / 2.30) | -23.4% / +13.6% | 52.9% | AH visitante +1.5 | +17.8% | 🟡 Amarillo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.57 / 4.30 / 5.25 | +7.8% / -14.2% / -40.1% | 2.5 (1.61 / 2.25) | +1.9% / -17.8% | -0.5 (1.54 / 2.35) | +5.7% / -26.3% | 51.0% | Total 3.5 más | +29.7% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.30 / 5.25 / 10.00 | -14.3% / +14.9% / +23.6% | 2.5 (1.77 / 1.95) | -4.3% / -10.4% | -1.5 (1.87 / 1.83) | -12.9% / -2.1% | 42.4% | Córners menos 9.5 | +31.7% | 🟡 Amarillo |
| 2026-12-20 | Arsenal vs Manchester United | 1.37 / 5.50 / 7.50 | -15.4% / +21.6% / +21.1% | 3.5 (2.15 / 1.71) | +52.0% / -49.7% | -1.5 (1.95 / 1.77) | -1.6% / -12.2% | 57.7% | Más 3.5 | +52.0% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.31 / 5.50 / 9.00 | -38.9% / +92.1% / +66.9% | 3.5 (2.35 / 1.61) | -95.8% / +57.7% | -1.5 (1.83 / 1.87) | -47.3% / +33.2% | 41.0% | Total 1.5 menos | +240.6% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.35 / 3.50 | +9.6% / -8.4% / -24.1% | 2.5 (2.00 / 1.80) | +15.0% / -23.5% | -0.5 (2.05 / 1.69) | +4.5% / -17.2% | 55.0% | Total 3.5 más | +17.5% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.35 / 3.35 / 3.10 | -15.0% / -4.3% / +9.3% | 2.5 (1.95 / 1.83) | +15.0% / -24.6% | -0.5 (2.20 / 1.61) | -20.4% / +2.5% | 57.8% | Córners menos 9.5 | +77.4% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.70 / 4.60 | -6.8% / +1.7% / -8.7% | 2.5 (1.87 / 1.91) | -4.2% / -6.9% | -0.5 (1.71 / 2.00) | -9.7% / -5.3% | 46.0% | Córners más 9.5 | +25.8% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 4.10 / 3.60 / 1.91 | -14.8% / -12.3% / +4.7% | 2.5 (1.95 / 1.83) | +20.8% / -30.1% | +0.5 (1.87 / 1.83) | -15.6% / +0.6% | 57.4% | Total 3.5 más | +53.4% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 11.00 / 6.50 / 1.24 | +22.8% / +22.2% / -13.5% | 3.5 (1.83 / 1.95) | -36.3% / +27.4% | +1.5 (2.20 / 1.59) | -14.6% / -2.9% | 47.9% | Total 1.5 menos | +33.5% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.45 / 3.10 / 3.10 | -30.4% / -3.2% / +25.1% | 2.5 (2.20 / 1.67) | -7.9% / -3.1% | -0.5 (2.30 / 1.54) | -34.7% / +10.3% | 36.2% | Total 1.5 menos | +94.1% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.30 / 5.25 | -22.7% / +26.2% / +15.4% | 2.5 (1.67 / 2.25) | -15.4% / +10.9% | -0.5 (1.54 / 2.35) | -25.0% / +20.7% | 51.0% | Total 1.5 menos | +45.7% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.65 / 4.20 / 1.77 | -6.9% / +20.5% / -19.0% | 3.5 (2.15 / 1.69) | -61.5% / +38.7% | +0.5 (2.00 / 1.74) | +8.4% / -20.3% | 50.1% | Total 1.5 menos | +63.9% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.91 / 3.65 / 3.55 | -10.5% / +4.7% / -13.2% | 3.5 (2.30 / 1.61) | -51.6% / +26.8% | -0.5 (1.87 / 1.83) | -12.4% / -2.6% | 48.2% | Total 1.5 menos | +50.5% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.65 / 3.00 | -29.9% / +5.3% / +13.3% | 2.5 (1.59 / 2.35) | -8.5% / -0.4% | -0.5 (2.05 / 1.69) | -31.6% / +12.6% | 56.9% | Córners menos 9.5 | +56.2% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | 3.90 / 3.65 / 1.83 | -2.1% / -0.6% / -12.6% | 2.5 (1.77 / 1.91) | -8.7% / -7.6% | +0.5 (1.87 / 1.77) | -2.2% / -15.7% | 48.0% | Córners más 9.5 | +48.2% | 🟢 Verde |
| 2026-12-20 | OFI Crete vs Kalamata | 1.74 / 3.70 / 4.30 | -20.9% / +15.3% / +0.7% | 2.5 (1.74 / 1.95) | -18.8% / +4.1% | -0.5 (1.69 / 2.00) | -23.3% / +9.2% | 47.9% | Total 1.5 menos | +90.3% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.08 / 10.00 / 19.00 | -13.6% / +46.1% / +6.6% | 3.5 (2.00 / 1.71) | +25.5% / -36.1% | -2.5 (1.87 / 1.77) | -14.9% / -3.6% | 52.3% | Empate | +46.1% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -8.0% / +7.5% / -22.4% | 3.5 (2.10 / 1.62) | +41.2% / -46.7% | -2.5 (2.20 / 1.56) | +10.8% / -22.8% | 46.9% | Más 3.5 | +41.2% | 🟢 Verde |
| 2026-12-20 | Atalanta vs Napoli | 2.40 / 3.75 / 2.55 | +12.8% / +16.6% / -44.1% | 3.5 (2.15 / 1.69) | -81.1% / +54.1% | -0.5 (2.30 / 1.54) | +8.1% / -18.3% | 45.5% | Total 1.5 menos | +153.5% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.25 / 3.15 | -10.6% / +4.5% / -14.3% | 2.5 (1.91 / 1.87) | -13.5% / +2.3% | -0.5 (2.15 / 1.62) | -12.7% / -3.5% | 46.4% | Total 1.5 menos | +79.1% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.25 / 3.00 / 3.30 | -0.7% / -13.9% / -10.3% | 2.5 (2.35 / 1.59) | +34.8% / -32.3% | -0.5 (2.20 / 1.61) | -2.9% / -10.2% | 56.5% | Total 3.5 más | +36.1% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.00 / 3.15 / 3.85 | +2.1% / -7.3% / -24.8% | 2.5 (2.05 / 1.74) | -3.1% / -8.2% | -0.5 (1.91 / 1.77) | -2.6% / -13.4% | 45.1% | Total 1.5 menos | +42.2% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.25 / 3.30 / 3.05 | -13.8% / +5.0% / -8.9% | 2.5 (1.83 / 1.95) | -14.0% / +3.6% | -0.5 (2.15 / 1.62) | -17.6% / +0.2% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.10 / 3.90 / 2.95 | -19.2% / -12.1% / +15.0% | 3.5 (1.95 / 1.74) | +87.5% / -93.1% | -0.5 (2.05 / 1.67) | -21.1% / +2.5% | 66.3% | Total 3.5 más | +89.6% | 🟡 Amarillo |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.60 / 4.50 / 1.59 | -43.5% / -15.5% / +9.5% | 3.5 (1.87 / 1.83) | -19.8% / +4.7% | +0.5 (2.25 / 1.54) | -30.1% / +6.2% | 48.8% | Visita | +9.5% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.45 / 4.90 / 5.75 | -12.8% / +20.0% / -10.6% | 3.5 (1.91 / 1.80) | -25.4% / +9.7% | -1.5 (2.05 / 1.65) | -19.4% / -0.2% | 55.8% | Córners menos 10.5 | +33.1% | 🟡 Amarillo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 15.00 | -14.1% / +55.5% / -4.6% | 4.5 (2.10 / 1.67) | -44.1% / +22.3% | -2.5 (1.83 / 1.83) | -26.8% / +10.2% | 51.0% | Empate | +55.5% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.50 / 3.80 / 2.45 | -22.0% / -3.5% / +6.4% | 3.5 (1.95 / 1.77) | +83.8% / -89.6% | +0.5 (1.53 / 2.30) | -13.6% / -0.1% | 69.6% | Total 3.5 más | +86.9% | 🟡 Amarillo |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.60 / 3.05 / 2.80 | +2.4% / -2.6% / -19.6% | 2.5 (2.25 / 1.57) | +6.4% / -17.2% | -0.5 (2.45 / 1.47) | -3.5% / -11.2% | 48.3% | Total 1.5 menos | +32.3% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 2.05 / 3.40 / 3.45 | +29.8% / -22.3% / -52.4% | 2.5 (1.91 / 1.80) | +14.9% / -28.3% | -0.5 (1.95 / 1.71) | +23.7% / -37.2% | 53.5% | Total 3.5 más | +37.8% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.40 / 3.25 / 2.90 | -25.6% / +14.3% / -2.0% | 2.5 (2.10 / 1.67) | -11.1% / -3.9% | -0.5 (2.25 / 1.54) | -30.2% / +6.3% | 43.4% | Total 1.5 menos | +95.3% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.38 / 5.25 / 6.50 | -8.9% / +13.2% / -20.0% | 3.5 (1.87 / 1.83) | +19.6% / -34.0% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Córners más 9.5 | +41.1% | 🟡 Amarillo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.65 / 3.25 / 2.60 | +13.3% / +1.0% / -32.0% | 2.5 (1.83 / 1.87) | -13.5% / -1.3% | +0.5 (1.48 / 2.40) | +9.0% / -37.2% | 44.7% | Total 1.5 menos | +61.9% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 17 verdes, 39 amarillos, 9 rojos, 2 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +323.2%, Total 1.5 menos), Kasimpasa–Fenerbahce (mejor EV +36.9%, Local), AFC Bournemouth–Coventry City (mejor EV +54.7%, Visita), Manchester City–Hull City (mejor EV +130.4%, Visita), Barcelona–Real Sociedad (mejor EV +71.5%, Empate), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Deportivo–Real Madrid (mejor EV +33.5%, Total 1.5 menos), Olympiacos–Panetolikos (mejor EV +46.1%, Empate), PSV Eindhoven–PEC Zwolle (mejor EV +55.5%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
