# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-18.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.24 / 6.50 / 8.50 | -23.0% / +68.1% / +0.2% | 4.5 (2.15 / 1.69) | -92.5% / +63.1% | -2.5 (2.25 / 1.57) | -39.8% / +15.1% | 48.1% | Total 1.5 menos | +323.2% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 2.80 / 3.75 / 2.20 | -21.6% / -3.3% / +1.7% | 3.5 (1.91 / 1.87) | +27.8% / -38.2% | +0.5 (1.61 / 2.15) | -13.6% / -0.6% | 63.6% | Más 3.5 | +27.8% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 9.50 / 5.75 / 1.25 | +36.0% / +21.5% / -19.3% | 3.5 (2.25 / 1.62) | +19.7% / -23.9% | +1.5 (1.95 / 1.77) | -18.0% / +2.6% | 57.9% | DNB local | +54.4% | 🔴 Rojo |
| 2026-12-18 | Telstar vs Willem II | 1.74 / 3.85 / 4.40 | -53.9% / +20.7% / +85.5% | 2.5 (1.71 / 2.05) | -21.2% / +10.8% | -0.5 (1.69 / 2.05) | -55.2% / +50.7% | 46.5% | DNB visitante | +102.1% | 🟢 Verde |
| 2026-12-18 | Amed SFK vs Goztepe (Final 3–0) | pendiente | — | — | — | — | — | 54.1% | — | — | 🏁 Terminado sin momio |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 7.00 / 5.25 / 1.38 | +36.9% / +35.5% / -24.3% | 3.5 (2.10 / 1.69) | -30.2% / +12.8% | +1.5 (1.77 / 1.95) | -12.6% / -1.2% | 55.7% | Local | +36.9% | 🔴 Rojo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.47 / 4.30 / 6.00 | -24.5% / +28.5% / +11.4% | 2.5 (1.67 / 2.15) | -24.4% / +17.4% | -1.5 (2.35 / 1.54) | -16.0% / -1.0% | 42.8% | Total 1.5 menos | +124.5% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.39 / 5.00 / 8.00 | -24.1% / +30.8% / +54.7% | 3.5 (2.35 / 1.59) | -4.4% / -5.8% | -1.5 (1.95 / 1.74) | -27.3% / +9.3% | 57.4% | DNB visitante | +55.0% | 🟡 Amarillo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.85 / 3.60 | -6.4% / +15.5% / -20.6% | 2.5 (1.61 / 2.30) | -23.1% / +19.8% | -0.5 (1.87 / 1.83) | -10.4% / -4.6% | 45.8% | Total 1.5 menos | +88.6% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.75 / 4.40 | -2.3% / -1.5% / -14.4% | 2.5 (1.95 / 1.83) | +8.2% / -18.3% | -0.5 (1.74 / 1.95) | -5.5% / -10.7% | 49.5% | Más 2.5 | +8.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.83 / 3.95 / 3.95 | -23.9% / +26.4% / +4.7% | 2.5 (1.59 / 2.35) | -26.8% / +26.6% | -0.5 (1.80 / 1.91) | -25.3% / +11.7% | 47.4% | Total 1.5 menos | +96.1% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.24 / 7.00 / 10.50 | -39.0% / +84.5% / +154.7% | 3.5 (2.05 / 1.77) | -38.3% / +23.6% | -1.5 (1.62 / 2.15) | -56.9% / +57.9% | 52.7% | DNB visitante | +160.6% | 🟡 Amarillo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.50 / 16.00 | -16.0% / +71.5% / +43.4% | 4.5 (1.91 / 1.91) | +57.9% / -67.0% | -2.5 (1.77 / 1.95) | -0.5% / -14.6% | 53.4% | Empate | +71.5% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 3.15 / 3.60 / 2.20 | -38.0% / -2.9% / +17.4% | 2.5 (1.71 / 2.10) | -14.7% / +5.5% | +0.5 (1.67 / 2.10) | -22.2% / +12.0% | 47.9% | Total 1.5 menos | +59.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.53 / 4.80 / 5.50 | -18.8% / +31.4% / +7.0% | 3.5 (2.10 / 1.71) | -48.4% / +29.3% | -1.5 (2.20 / 1.61) | -18.3% / +1.0% | 51.8% | Córners menos 9.5 | +38.0% | 🟢 Verde |
| 2026-12-19 | Valencia vs Espanyol | 2.15 / 3.35 / 3.50 | -18.7% / +23.9% / -11.7% | 2.5 (2.10 / 1.74) | -15.3% / +3.9% | -0.5 (2.05 / 1.67) | -22.5% / +3.7% | 41.1% | Total 1.5 menos | +134.9% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.42 / 5.25 / 5.50 | -14.7% / +27.4% / -14.5% | 4.5 (2.30 / 1.59) | -67.2% / +36.1% | -1.5 (1.95 / 1.77) | -15.0% / -0.1% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.56 / 4.50 / 4.70 | -1.5% / -0.7% / -31.3% | 3.5 (1.91 / 1.87) | +54.9% / -64.7% | -1.5 (2.30 / 1.56) | -2.9% / -10.1% | 65.9% | Más 3.5 | +54.9% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.95 / 3.70 / 3.30 | -34.0% / -0.4% / +29.6% | 2.5 (1.57 / 2.40) | -4.5% / -5.8% | -0.5 (1.91 / 1.77) | -35.5% / +17.1% | 57.1% | Visita | +29.6% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 1.91 / 4.10 / 3.20 | -29.2% / +13.8% / +12.6% | 3.5 (1.80 / 2.00) | -11.9% / +2.2% | -0.5 (1.87 / 1.83) | -30.7% / +15.4% | 60.4% | DNB visitante | +22.9% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.67 / 4.10 / 4.20 | -32.6% / +16.9% / +30.6% | 3.5 (2.30 / 1.62) | -4.1% / -5.3% | -0.5 (1.65 / 2.10) | -33.5% / +25.1% | 57.9% | DNB visitante | +41.1% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.75 / 4.00 / 1.57 | +78.8% / +9.8% / -34.9% | 2.5 (1.83 / 1.91) | -3.1% / -10.0% | +0.5 (2.35 / 1.53) | +37.6% / -36.7% | 48.3% | Local | +78.8% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | 2.20 / 3.40 / 3.25 | +24.0% / -20.6% / -34.0% | 2.5 (2.00 / 1.74) | +34.9% / -43.3% | -0.5 (2.10 / 1.65) | +18.3% / -28.2% | 55.0% | Total 3.5 más | +144.9% | 🟢 Verde |
| 2026-12-19 | Volos NFC vs Levadiakos | 3.00 / 3.20 / 2.45 | -16.4% / +2.6% / -1.8% | 2.5 (2.20 / 1.62) | -5.7% / -7.2% | +0.5 (1.54 / 2.30) | -7.7% / -7.8% | 41.0% | Total 1.5 menos | +81.3% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.50 / 3.40 / 2.60 | +24.0% / -2.3% / -43.7% | 2.5 (1.77 / 2.05) | -10.8% / +1.7% | -0.5 (2.40 / 1.51) | +19.1% / -23.8% | 47.0% | Córners más 9.5 | +60.6% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 1.91 / 3.40 / 3.80 | +0.4% / -13.8% / -16.2% | 2.5 (1.69 / 2.15) | +9.1% / -23.8% | -0.5 (1.87 / 1.83) | -1.7% / -13.1% | 57.4% | Total 3.5 más | +51.3% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.87 / 3.55 / 3.80 | -18.0% / +21.0% / -16.2% | 2.5 (1.83 / 1.95) | -22.7% / +12.9% | -0.5 (1.83 / 1.87) | -19.6% / +5.0% | 43.1% | Total 1.5 menos | +114.6% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 4.00 / 4.00 / 1.77 | -37.2% / -14.3% / +11.2% | 3.5 (2.30 / 1.57) | +54.8% / -48.6% | +0.5 (2.00 / 1.71) | -25.7% / +7.8% | 61.8% | Más 3.5 | +54.8% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.90 / 3.80 / 2.15 | -9.0% / -12.0% / -2.3% | 3.5 (2.10 / 1.65) | +83.1% / -78.9% | +0.5 (1.65 / 2.05) | -10.3% / -6.8% | 64.1% | Total 3.5 más | +84.8% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.55 / 3.65 / 2.55 | +13.3% / +5.6% / -32.0% | 2.5 (1.62 / 2.20) | -10.4% / -1.2% | +0.5 (1.51 / 2.40) | +11.0% / -36.0% | 52.8% | Córners menos 9.5 | +40.1% | 🟢 Verde |
| 2026-12-19 | Alverca vs Gil Vicente | 2.45 / 3.15 / 3.00 | +25.1% / -10.5% / -38.5% | 2.5 (2.10 / 1.69) | +10.0% / -19.5% | -0.5 (2.35 / 1.53) | +20.0% / -25.3% | 52.0% | AH local -0.5 | +25.9% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.87 / 3.45 / 4.10 | -21.4% / +20.3% / -5.3% | 2.5 (2.05 / 1.69) | -14.5% / -1.5% | -0.5 (1.80 / 1.87) | -24.3% / +8.4% | 42.5% | Total 1.5 menos | +102.1% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.19 / 7.50 / 12.00 | -7.4% / +18.2% / -22.7% | 3.5 (1.91 / 1.83) | +13.2% / -25.4% | -2.5 (2.30 / 1.54) | +0.6% / -13.3% | 52.9% | Empate | +18.2% | 🔴 Rojo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.57 / 4.30 / 5.25 | +7.8% / -14.2% / -40.1% | 2.5 (1.57 / 2.30) | -0.3% / -15.9% | -0.5 (1.54 / 2.35) | +5.7% / -26.3% | 51.0% | Total 3.5 más | +29.7% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.30 / 5.25 / 10.00 | -14.3% / +14.9% / +23.6% | 2.5 (1.77 / 1.95) | -4.3% / -10.4% | -1.5 (1.87 / 1.83) | -12.9% / -2.1% | 42.4% | Córners menos 9.5 | +29.7% | 🟡 Amarillo |
| 2026-12-20 | Arsenal vs Manchester United | 1.37 / 5.50 / 7.50 | -15.4% / +21.6% / +21.1% | 3.5 (2.15 / 1.71) | +52.0% / -49.7% | -1.5 (1.95 / 1.77) | -1.6% / -12.2% | 57.7% | Más 3.5 | +52.0% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.30 / 5.75 / 9.50 | -39.4% / +100.9% / +76.2% | 3.5 (2.35 / 1.61) | -95.8% / +57.7% | -1.5 (1.83 / 1.87) | -47.3% / +33.2% | 41.0% | Total 1.5 menos | +240.6% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.10 / 3.40 / 3.60 | +7.1% / -7.1% / -21.9% | 2.5 (2.00 / 1.80) | +15.0% / -23.5% | -0.5 (2.00 / 1.71) | +2.0% / -16.0% | 55.0% | Total 3.5 más | +17.1% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.35 / 3.35 / 3.10 | -15.0% / -4.3% / +9.3% | 2.5 (1.95 / 1.83) | +15.0% / -24.6% | -0.5 (2.20 / 1.61) | -20.4% / +2.5% | 57.8% | Córners menos 9.5 | +77.4% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.70 / 4.60 | -6.8% / +1.7% / -8.7% | 2.5 (1.87 / 1.91) | -4.2% / -6.9% | -0.5 (1.74 / 2.00) | -8.3% / -5.3% | 46.0% | Córners más 9.5 | +24.5% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 3.85 / 3.50 / 2.00 | -20.0% / -14.7% / +9.7% | 2.5 (1.95 / 1.83) | +20.8% / -30.1% | +0.5 (1.80 / 1.91) | -18.7% / +4.7% | 57.4% | Total 3.5 más | +53.2% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 11.00 / 7.00 / 1.22 | +22.8% / +31.7% / -14.4% | 3.5 (1.83 / 1.95) | -36.3% / +27.4% | +1.5 (2.30 / 1.56) | -10.7% / -4.9% | 47.9% | Total 1.5 menos | +33.5% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.45 / 3.10 / 3.10 | -30.4% / -3.2% / +25.1% | 2.5 (2.20 / 1.67) | -7.9% / -3.1% | -0.5 (2.30 / 1.54) | -34.7% / +10.3% | 36.2% | Total 1.5 menos | +94.1% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.30 / 5.25 | -22.7% / +26.2% / +15.4% | 2.5 (1.67 / 2.25) | -15.4% / +10.9% | -0.5 (1.54 / 2.35) | -25.0% / +20.7% | 51.0% | Total 1.5 menos | +45.7% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.65 / 4.20 / 1.77 | -6.9% / +20.5% / -19.0% | 3.5 (2.15 / 1.69) | -61.5% / +38.7% | +0.5 (2.00 / 1.74) | +8.4% / -20.3% | 50.1% | Total 1.5 menos | +63.9% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.95 / 3.65 / 3.45 | -8.5% / +4.7% / -15.6% | 3.5 (2.30 / 1.61) | -51.6% / +26.8% | -0.5 (1.91 / 1.80) | -10.5% / -4.3% | 48.2% | Total 1.5 menos | +50.5% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.65 / 3.00 | -29.9% / +5.3% / +13.3% | 2.5 (1.59 / 2.35) | -8.5% / -0.4% | -0.5 (2.05 / 1.69) | -31.6% / +12.6% | 56.9% | Córners menos 9.5 | +56.2% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | 3.90 / 3.65 / 1.83 | -2.1% / -0.6% / -12.6% | 2.5 (1.80 / 1.87) | -7.1% / -9.6% | +0.5 (1.87 / 1.77) | -2.2% / -15.7% | 48.0% | Córners más 9.5 | +48.2% | 🟢 Verde |
| 2026-12-20 | OFI Crete vs Kalamata | 1.74 / 3.70 / 4.30 | -20.9% / +15.3% / +0.7% | 2.5 (1.74 / 1.95) | -18.8% / +4.1% | -0.5 (1.69 / 2.00) | -23.3% / +9.2% | 47.9% | Total 1.5 menos | +90.3% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.07 / 10.50 / 21.00 | -14.5% / +53.4% / +17.9% | 3.5 (2.00 / 1.71) | +25.5% / -36.1% | -2.5 (1.80 / 1.83) | -18.1% / -0.1% | 52.3% | Empate | +53.4% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -8.0% / +7.5% / -22.4% | 3.5 (2.10 / 1.62) | +41.2% / -46.7% | -2.5 (2.20 / 1.56) | +10.8% / -22.8% | 46.9% | Total 3.5 más | +41.3% | 🟢 Verde |
| 2026-12-20 | Atalanta vs Napoli | 2.40 / 3.75 / 2.55 | +12.8% / +16.6% / -44.1% | 3.5 (2.15 / 1.69) | -81.1% / +54.1% | -0.5 (2.30 / 1.54) | +8.1% / -18.3% | 45.5% | Total 1.5 menos | +153.5% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.25 / 3.15 | -10.6% / +4.5% / -14.3% | 2.5 (1.91 / 1.87) | -13.5% / +2.3% | -0.5 (2.15 / 1.62) | -12.7% / -3.5% | 46.4% | Total 1.5 menos | +79.1% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.25 / 3.00 / 3.30 | -0.7% / -13.9% / -10.3% | 2.5 (2.35 / 1.59) | +34.8% / -32.3% | -0.5 (2.20 / 1.61) | -2.9% / -10.2% | 56.5% | Total 3.5 más | +36.1% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.00 / 3.15 / 3.85 | +2.1% / -7.3% / -24.8% | 2.5 (2.05 / 1.74) | -3.1% / -8.2% | -0.5 (1.91 / 1.77) | -2.6% / -13.4% | 45.1% | Total 1.5 menos | +42.7% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.25 / 3.30 / 3.05 | -13.8% / +5.0% / -8.9% | 2.5 (1.83 / 1.95) | -14.0% / +3.6% | -0.5 (2.15 / 1.62) | -17.6% / +0.2% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.10 / 3.90 / 2.95 | -19.2% / -12.1% / +15.0% | 3.5 (1.95 / 1.74) | +87.5% / -93.1% | -0.5 (2.05 / 1.67) | -21.1% / +2.5% | 66.3% | Total 3.5 más | +89.6% | 🟡 Amarillo |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.60 / 4.50 / 1.59 | -43.5% / -15.5% / +9.5% | 3.5 (1.87 / 1.83) | -19.8% / +4.7% | +0.5 (2.25 / 1.54) | -30.1% / +6.2% | 48.8% | Visita | +9.5% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.45 / 4.90 / 5.75 | -12.8% / +20.0% / -10.6% | 3.5 (1.91 / 1.80) | -25.4% / +9.7% | -1.5 (2.05 / 1.65) | -19.4% / -0.2% | 55.8% | Córners menos 9.5 | +41.0% | 🟢 Verde |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 15.00 | -14.1% / +55.5% / -4.6% | 4.5 (2.10 / 1.67) | -44.1% / +22.3% | -2.5 (1.83 / 1.83) | -26.8% / +10.2% | 51.0% | Córners menos 9.5 | +67.8% | 🟢 Verde |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.50 / 3.80 / 2.45 | -22.0% / -3.5% / +6.4% | 3.5 (1.95 / 1.77) | +83.8% / -89.6% | +0.5 (1.53 / 2.30) | -13.6% / -0.1% | 69.6% | Total 3.5 más | +86.9% | 🟡 Amarillo |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.60 / 3.05 / 2.80 | +2.4% / -2.6% / -19.6% | 2.5 (2.25 / 1.57) | +6.4% / -17.2% | -0.5 (2.45 / 1.47) | -3.5% / -11.2% | 48.3% | Total 1.5 menos | +32.3% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 2.05 / 3.40 / 3.45 | +29.8% / -22.3% / -52.4% | 2.5 (1.91 / 1.80) | +14.9% / -28.3% | -0.5 (1.95 / 1.71) | +23.7% / -37.2% | 53.5% | Total 3.5 más | +38.6% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.40 / 3.25 / 2.90 | -25.6% / +14.3% / -2.0% | 2.5 (2.10 / 1.67) | -11.1% / -3.9% | -0.5 (2.25 / 1.54) | -30.2% / +6.3% | 43.4% | Total 1.5 menos | +95.3% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.38 / 5.25 / 6.50 | -8.9% / +13.2% / -20.0% | 3.5 (1.87 / 1.83) | +19.6% / -34.0% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Córners más 9.5 | +35.3% | 🟡 Amarillo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.65 / 3.25 / 2.60 | +13.3% / +1.0% / -32.0% | 2.5 (1.83 / 1.87) | -13.5% / -1.3% | +0.5 (1.48 / 2.40) | +9.0% / -37.2% | 44.7% | Total 1.5 menos | +63.3% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 19 verdes, 38 amarillos, 8 rojos, 1 pendientes, 1 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +323.2%, Total 1.5 menos), Lecce–Internazionale (mejor EV +54.4%, DNB local), Kasimpasa–Fenerbahce (mejor EV +36.9%, Local), Barcelona–Real Sociedad (mejor EV +71.5%, Empate), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Galatasaray–Alanyaspor (mejor EV +18.2%, Empate), Deportivo–Real Madrid (mejor EV +33.5%, Total 1.5 menos), Olympiacos–Panetolikos (mejor EV +53.4%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
