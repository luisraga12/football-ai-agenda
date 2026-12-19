# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-19.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.24 / 6.50 / 8.50 | -23.0% / +68.1% / +0.2% | 4.5 (2.15 / 1.69) | -92.5% / +63.1% | -2.5 (2.25 / 1.57) | -39.8% / +15.1% | 48.1% | Empate | +68.1% | 🟡 Amarillo |
| 2026-12-18 | Frosinone vs Lazio | 2.80 / 3.75 / 2.20 | -21.6% / -3.3% / +1.7% | 3.5 (1.91 / 1.87) | +27.8% / -38.2% | +0.5 (1.61 / 2.15) | -13.6% / -0.6% | 63.6% | Más 3.5 | +27.8% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 9.00 / 5.50 / 1.27 | +28.8% / +16.2% / -18.0% | 3.5 (2.30 / 1.61) | +22.4% / -24.8% | +1.5 (1.95 / 1.77) | -18.0% / +2.6% | 57.9% | Local | +28.8% | 🔴 Rojo |
| 2026-12-18 | Telstar vs Willem II | 1.74 / 3.85 / 4.40 | -53.9% / +20.7% / +85.5% | 2.5 (1.71 / 2.05) | -21.2% / +10.8% | -0.5 (1.69 / 2.05) | -55.2% / +50.7% | 46.5% | Visita | +85.5% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe (Final 3–0) | pendiente | — | — | — | — | — | 54.1% | — | — | 🏁 Terminado sin momio |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 7.00 / 5.25 / 1.38 | +36.9% / +35.5% / -24.3% | 3.5 (2.10 / 1.69) | -30.2% / +12.8% | +1.5 (1.77 / 1.95) | -12.6% / -1.2% | 55.7% | Local | +36.9% | 🔴 Rojo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.47 / 4.30 / 6.00 | -24.5% / +28.5% / +11.4% | 2.5 (1.65 / 2.20) | -25.3% / +20.2% | -1.5 (2.40 / 1.51) | -14.2% / -2.8% | 42.8% | Empate | +28.5% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.41 / 4.90 / 7.50 | -23.3% / +28.2% / +45.1% | 3.5 (2.35 / 1.59) | -4.4% / -5.8% | -1.5 (2.05 / 1.69) | -23.7% / +6.0% | 57.4% | Visita | +45.1% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 2.00 / 3.75 / 3.60 | -4.1% / +12.5% / -20.6% | 2.5 (1.62 / 2.30) | -22.2% / +19.8% | -0.5 (1.91 / 1.80) | -8.5% / -6.3% | 45.8% | Total 1.5 menos | +69.0% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.87 / 3.50 / 4.40 | +1.5% / -8.0% / -14.4% | 2.5 (2.15 / 1.69) | +19.2% / -24.7% | -0.5 (1.80 / 1.91) | -2.3% / -12.7% | 49.5% | Más 2.5 | +19.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.91 / 3.85 / 3.85 | -20.8% / +23.2% / +2.0% | 3.5 (2.20 / 1.67) | -80.5% / +51.9% | -0.5 (1.83 / 1.87) | -23.9% / +9.4% | 47.4% | Total 1.5 menos | +115.7% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.22 / 7.00 / 11.00 | -39.6% / +84.5% / +166.8% | 3.5 (2.10 / 1.71) | -36.8% / +19.8% | -1.5 (1.59 / 2.20) | -57.8% / +61.6% | 52.7% | DNB visitante | +186.2% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.14 / 9.50 / 14.00 | -14.6% / +55.2% / +25.5% | 4.5 (2.00 / 1.80) | +65.4% / -68.9% | -2.5 (1.87 / 1.83) | +5.1% / -19.8% | 53.4% | Más 4.5 | +65.4% | 🟢 Verde |
| 2026-12-19 | Osasuna vs Villarreal | 3.40 / 3.65 / 2.10 | -33.1% / -1.5% / +12.0% | 2.5 (1.65 / 2.25) | -18.1% / +13.0% | +0.5 (1.71 / 2.00) | -20.0% / +6.7% | 47.9% | Total 1.5 menos | +59.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.48 / 4.90 / 6.00 | -21.5% / +34.1% / +16.7% | 3.5 (2.05 / 1.80) | -49.6% / +35.8% | -1.5 (2.10 / 1.67) | -22.0% / +4.8% | 51.8% | Córners menos 9.5 | +36.6% | 🟢 Verde |
| 2026-12-19 | Valencia vs Espanyol | 2.20 / 3.30 / 3.45 | -16.8% / +22.0% / -13.0% | 2.5 (2.10 / 1.74) | -15.3% / +3.9% | -0.5 (2.10 / 1.67) | -20.6% / +3.7% | 41.1% | Total 1.5 menos | +134.9% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.42 / 5.25 / 5.50 | -14.7% / +27.4% / -14.5% | 4.5 (2.25 / 1.62) | -67.9% / +39.3% | -1.5 (1.95 / 1.77) | -15.0% / -0.1% | 48.6% | Total 1.5 menos | +115.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.48 / 4.70 / 5.25 | -6.5% / +3.7% / -23.2% | 3.5 (1.83 / 1.95) | +48.7% / -63.1% | -1.5 (2.10 / 1.65) | -11.3% / -4.9% | 65.9% | Más 3.5 | +48.7% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 2.05 / 3.70 / 3.10 | -30.7% / -0.4% / +21.8% | 3.5 (2.25 / 1.65) | -2.4% / -6.9% | -0.5 (2.00 / 1.71) | -32.4% / +13.5% | 57.1% | Visita | +21.8% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 1.77 / 4.30 / 3.55 | -34.4% / +19.3% / +24.9% | 3.5 (1.62 / 2.30) | -20.5% / +17.5% | -0.5 (1.74 / 1.95) | -35.5% / +22.9% | 60.4% | DNB visitante | +40.9% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.65 / 4.10 / 4.40 | -33.5% / +16.9% / +36.8% | 3.5 (2.30 / 1.61) | -4.1% / -6.4% | -0.5 (1.62 / 2.15) | -34.3% / +28.1% | 57.9% | DNB visitante | +46.1% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.50 / 3.95 / 1.61 | +71.1% / +8.4% / -33.4% | 2.5 (1.80 / 1.95) | -4.9% / -8.0% | +0.5 (2.30 / 1.56) | +34.7% / -35.5% | 48.3% | Local | +71.1% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | 2.10 / 3.40 / 3.55 | +18.3% / -20.6% / -27.9% | 2.5 (2.00 / 1.77) | +34.9% / -42.4% | -0.5 (2.00 / 1.71) | +12.7% / -25.2% | 55.0% | Total 3.5 más | +144.9% | 🟢 Verde |
| 2026-12-19 | Volos NFC vs Levadiakos | 3.05 / 3.05 / 2.50 | -15.0% / -2.2% / +0.2% | 2.5 (2.25 / 1.59) | -3.5% / -9.3% | +0.5 (1.53 / 2.35) | -8.5% / -5.8% | 41.0% | Total 1.5 menos | +81.3% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.55 / 3.40 / 2.55 | +26.5% / -2.3% / -44.8% | 2.5 (1.74 / 2.05) | -12.3% / +1.7% | -0.5 (2.45 / 1.49) | +21.5% / -25.0% | 47.0% | Córners más 9.5 | +60.6% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 2.05 / 3.40 / 3.30 | +7.8% / -13.8% / -27.2% | 2.5 (1.69 / 2.15) | +9.1% / -23.8% | -0.5 (2.05 / 1.69) | +7.8% / -19.9% | 57.4% | Total 3.5 más | +51.3% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.69 / 3.60 / 4.60 | -25.9% / +22.7% / +1.4% | 2.5 (1.80 / 1.95) | -24.1% / +12.9% | -0.5 (1.67 / 2.05) | -26.9% / +15.1% | 43.1% | Total 1.5 menos | +142.1% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 4.20 / 3.90 / 1.77 | -34.0% / -16.5% / +11.2% | 2.5 (1.61 / 2.25) | +7.9% / -26.1% | +0.5 (2.00 / 1.71) | -25.7% / +7.8% | 61.8% | Total 3.5 más | +58.5% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.80 / 3.65 / 2.35 | -12.1% / -15.5% / +6.8% | 2.5 (1.61 / 2.25) | +14.2% / -35.0% | +0.5 (1.59 / 2.20) | -13.4% / +0.0% | 64.1% | Total 3.5 más | +84.8% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.65 / 3.50 / 2.55 | +17.7% / +1.3% / -32.0% | 2.5 (1.77 / 2.00) | -2.5% / -10.2% | -0.5 (2.45 / 1.48) | +8.8% / -17.9% | 52.8% | Córners menos 9.5 | +40.1% | 🟢 Verde |
| 2026-12-19 | Alverca vs Gil Vicente | 2.40 / 3.15 / 3.10 | +22.6% / -10.5% / -36.4% | 2.5 (2.00 / 1.74) | +4.7% / -17.1% | -0.5 (2.30 / 1.56) | +17.5% / -23.9% | 52.0% | Local | +22.6% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 2.15 / 3.35 / 3.45 | -9.6% / +16.8% / -20.3% | 2.5 (2.00 / 1.74) | -16.6% / +1.5% | -0.5 (2.05 / 1.69) | -13.8% / -2.1% | 42.5% | Total 1.5 menos | +102.1% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.17 / 7.50 / 13.00 | -8.7% / +18.2% / -16.3% | 3.5 (2.00 / 1.74) | +18.6% / -29.1% | -2.5 (2.25 / 1.56) | -1.6% / -12.5% | 52.9% | Más 3.5 | +18.6% | 🟡 Amarillo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.62 / 4.20 / 5.00 | +11.5% / -16.2% / -42.9% | 2.5 (1.56 / 2.35) | -1.3% / -14.1% | -0.5 (1.57 / 2.25) | +7.8% / -29.4% | 51.0% | Total 3.5 más | +29.7% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.31 / 5.00 / 10.50 | -13.7% / +9.4% / +29.8% | 2.5 (1.87 / 1.87) | +1.1% / -14.2% | -1.5 (1.95 / 1.77) | -9.0% / -5.5% | 42.4% | Visita | +29.8% | 🔴 Rojo |
| 2026-12-20 | Arsenal vs Manchester United | 1.37 / 5.50 / 7.00 | -15.4% / +21.6% / +13.0% | 3.5 (2.15 / 1.71) | +52.0% / -49.7% | -1.5 (1.91 / 1.77) | -3.8% / -12.2% | 57.7% | Más 3.5 | +52.0% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.30 / 5.75 / 9.50 | -39.4% / +100.9% / +76.2% | 3.5 (2.35 / 1.59) | -95.8% / +56.0% | -1.5 (1.80 / 1.91) | -48.2% / +36.0% | 41.0% | Total 1.5 menos | +240.6% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.40 / 3.50 | +9.6% / -7.1% / -24.1% | 2.5 (2.05 / 1.77) | +17.9% / -24.8% | -0.5 (2.05 / 1.69) | +4.5% / -17.2% | 55.0% | Más 2.5 | +17.9% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.35 / 3.35 / 3.10 | -15.0% / -4.3% / +9.3% | 2.5 (2.00 / 1.80) | +17.8% / -26.0% | -0.5 (2.20 / 1.59) | -20.4% / +1.4% | 57.8% | Córners menos 9.5 | +77.4% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.75 / 4.60 | -6.8% / +3.1% / -8.7% | 2.5 (1.87 / 1.95) | -4.2% / -4.8% | -0.5 (1.71 / 2.00) | -9.7% / -5.3% | 46.0% | Córners más 9.5 | +24.5% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 3.65 / 3.45 / 2.05 | -24.1% / -16.0% / +12.5% | 2.5 (1.95 / 1.83) | +20.8% / -30.1% | +0.5 (1.71 / 2.00) | -22.6% / +9.7% | 57.4% | Total 3.5 más | +45.7% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 12.00 / 7.00 / 1.21 | +33.9% / +31.7% / -15.2% | 3.5 (1.83 / 1.95) | -36.3% / +27.4% | +1.5 (2.30 / 1.54) | -10.7% / -5.8% | 47.9% | Local | +33.9% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.50 / 3.10 / 3.10 | -29.0% / -3.2% / +25.1% | 2.5 (2.25 / 1.62) | -5.8% / -5.5% | -0.5 (2.35 / 1.54) | -33.3% / +10.3% | 36.2% | Total 1.5 menos | +102.5% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.30 / 5.25 | -22.7% / +26.2% / +15.4% | 2.5 (1.62 / 2.25) | -17.6% / +10.9% | -0.5 (1.54 / 2.35) | -25.0% / +20.7% | 51.0% | Total 1.5 menos | +45.7% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.65 / 4.20 / 1.77 | -6.9% / +20.5% / -19.0% | 3.5 (2.15 / 1.69) | -61.5% / +38.7% | +0.5 (2.00 / 1.74) | +8.4% / -20.3% | 50.1% | Total 1.5 menos | +63.9% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 2.00 / 3.55 / 3.35 | -6.3% / +1.8% / -18.1% | 2.5 (1.59 / 2.35) | -16.7% / +11.7% | -0.5 (1.95 / 1.77) | -8.5% / -6.0% | 48.2% | Total 1.5 menos | +50.5% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.65 / 3.00 | -29.9% / +5.3% / +13.3% | 2.5 (1.59 / 2.35) | -8.5% / -0.4% | -0.5 (2.05 / 1.67) | -31.6% / +11.0% | 56.9% | Córners menos 9.5 | +56.2% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | 3.95 / 3.55 / 1.83 | -0.8% / -3.3% / -12.6% | 2.5 (1.80 / 1.87) | -7.1% / -9.6% | +0.5 (1.87 / 1.77) | -2.2% / -15.7% | 48.0% | Córners más 9.5 | +48.2% | 🟢 Verde |
| 2026-12-20 | OFI Crete vs Kalamata | 1.74 / 3.70 / 4.30 | -20.9% / +15.3% / +0.7% | 2.5 (1.74 / 1.95) | -18.8% / +4.1% | -0.5 (1.69 / 2.00) | -23.3% / +9.2% | 47.9% | Total 1.5 menos | +90.3% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.07 / 10.50 / 21.00 | -14.5% / +53.4% / +17.9% | 3.5 (2.00 / 1.71) | +25.5% / -36.1% | -2.5 (1.80 / 1.83) | -18.1% / -0.1% | 52.3% | Doble X2 | +71.9% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -8.0% / +7.5% / -22.4% | 3.5 (2.10 / 1.62) | +41.2% / -46.7% | -2.5 (2.20 / 1.56) | +10.8% / -22.8% | 46.9% | Total 3.5 más | +41.3% | 🟢 Verde |
| 2026-12-20 | Atalanta vs Napoli | 2.40 / 3.75 / 2.55 | +12.8% / +16.6% / -44.1% | 3.5 (2.15 / 1.69) | -81.1% / +54.1% | -0.5 (2.30 / 1.54) | +8.1% / -18.3% | 45.5% | Total 1.5 menos | +172.2% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.15 / 3.25 / 3.25 | -12.7% / +4.5% / -11.6% | 2.5 (1.95 / 1.83) | -11.6% / +0.3% | -0.5 (2.10 / 1.67) | -14.7% / -1.0% | 46.4% | Total 1.5 menos | +79.2% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.25 / 3.00 / 3.30 | -0.7% / -13.9% / -10.3% | 2.5 (2.30 / 1.61) | +31.9% / -31.5% | -0.5 (2.20 / 1.61) | -2.9% / -10.2% | 56.5% | Total 3.5 más | +36.1% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 1.95 / 3.15 / 3.95 | -0.4% / -7.3% / -22.8% | 2.5 (2.05 / 1.74) | -3.1% / -8.2% | -0.5 (1.91 / 1.77) | -2.6% / -13.4% | 45.1% | Total 1.5 menos | +46.4% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.25 / 3.30 / 3.05 | -13.8% / +5.0% / -8.9% | 2.5 (1.87 / 1.91) | -12.3% / +1.3% | -0.5 (2.20 / 1.61) | -15.7% / -0.9% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.15 / 4.00 / 2.95 | -17.3% / -9.9% / +15.0% | 3.5 (1.95 / 1.77) | +87.5% / -92.9% | -0.5 (2.05 / 1.69) | -21.1% / +3.9% | 66.3% | Total 3.5 más | +91.1% | 🟡 Amarillo |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.60 / 4.50 / 1.59 | -43.5% / -15.5% / +9.5% | 3.5 (1.87 / 1.80) | -19.8% / +2.8% | +0.5 (2.20 / 1.56) | -31.7% / +7.2% | 48.8% | Visita | +9.5% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.47 / 4.90 / 6.00 | -12.2% / +20.0% / -6.7% | 3.5 (1.91 / 1.80) | -25.4% / +9.7% | -1.5 (2.10 / 1.67) | -17.4% / +1.1% | 55.8% | Córners menos 9.5 | +41.0% | 🟢 Verde |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 14.00 | -14.1% / +55.5% / -11.0% | 4.5 (2.10 / 1.67) | -44.1% / +22.3% | -2.5 (1.83 / 1.83) | -26.8% / +10.2% | 51.0% | Córners menos 9.5 | +67.8% | 🟢 Verde |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.55 / 3.85 / 2.45 | -20.4% / -2.3% / +6.4% | 3.5 (2.00 / 1.77) | +88.3% / -89.6% | +0.5 (1.53 / 2.35) | -13.6% / +2.0% | 69.6% | Más 3.5 | +88.3% | 🟢 Verde |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.60 / 3.05 / 2.80 | +2.4% / -2.6% / -19.6% | 2.5 (2.35 / 1.54) | +11.1% / -18.8% | -0.5 (2.45 / 1.47) | -3.5% / -11.2% | 48.3% | Total 1.5 menos | +30.8% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 2.00 / 3.45 / 3.55 | +26.7% / -21.1% / -51.0% | 2.5 (1.91 / 1.80) | +14.9% / -28.3% | -0.5 (1.91 / 1.74) | +20.9% / -36.2% | 53.5% | Total 3.5 más | +38.6% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.40 / 3.20 / 2.90 | -25.6% / +12.6% / -2.0% | 2.5 (2.10 / 1.65) | -11.1% / -5.2% | -0.5 (2.30 / 1.53) | -28.7% / +5.3% | 43.4% | Total 1.5 menos | +94.4% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.38 / 5.25 / 6.50 | -8.9% / +13.2% / -20.0% | 3.5 (1.87 / 1.83) | +19.6% / -34.0% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Córners más 9.5 | +35.3% | 🟡 Amarillo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.70 / 3.40 / 2.55 | +15.5% / +5.7% / -33.3% | 2.5 (1.83 / 1.87) | -13.5% / -1.3% | +0.5 (1.50 / 2.45) | +10.8% / -35.9% | 44.7% | Total 1.5 menos | +63.3% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 20 verdes, 37 amarillos, 8 rojos, 1 pendientes, 1 terminados sin momio.
Único(s) sin valor: Lecce–Internazionale (mejor EV +28.8%, Local), Kasimpasa–Fenerbahce (mejor EV +36.9%, Local), AFC Bournemouth–Coventry City (mejor EV +45.1%, Visita), Manchester City–Hull City (mejor EV +186.2%, DNB visitante), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +115.8%, Total 1.5 menos), Konyaspor–Eyupspor (mejor EV +29.8%, Visita), Deportivo–Real Madrid (mejor EV +33.9%, Local), Olympiacos–Panetolikos (mejor EV +71.9%, Doble X2).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
