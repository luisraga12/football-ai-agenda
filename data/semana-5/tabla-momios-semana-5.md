# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-17.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.37 / 5.25 / 6.00 | -14.5% / +35.7% / -29.3% | 3.5 (1.77 / 2.05) | -81.5% / +83.5% | -1.5 (1.91 / 1.80) | -41.3% / +24.6% | 48.1% | Total 1.5 menos | +271.5% | 🟡 Amarillo |
| 2026-12-18 | Frosinone vs Lazio | 3.00 / 3.90 / 2.05 | -16.0% / +0.6% / -5.2% | 3.5 (1.83 / 1.95) | +22.8% / -35.5% | +0.5 (1.74 / 2.00) | -6.4% / -7.6% | 63.6% | Total 3.5 más | +27.2% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 8.00 / 5.75 / 1.28 | +14.5% / +21.5% / -17.5% | 3.5 (2.00 / 1.77) | +6.4% / -17.2% | +1.5 (1.95 / 1.77) | -18.0% / +2.6% | 57.9% | Córners más 9.5 | +41.8% | 🟡 Amarillo |
| 2026-12-18 | Telstar vs Willem II | 1.74 / 3.95 / 4.20 | -53.9% / +23.8% / +77.1% | 2.5 (1.61 / 2.20) | -26.2% / +18.9% | -0.5 (1.67 / 2.00) | -55.8% / +47.0% | 46.5% | Total 1.5 menos | +113.6% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.1% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 6.00 / 4.70 / 1.47 | +17.3% / +21.3% / -19.9% | 3.5 (2.25 / 1.59) | -25.2% / +6.0% | +1.5 (1.62 / 2.15) | -19.7% / +8.8% | 55.7% | Empate | +21.3% | 🟡 Amarillo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.48 / 4.30 / 5.75 | -23.9% / +28.5% / +6.8% | 2.5 (1.65 / 2.25) | -25.3% / +22.9% | -1.5 (2.25 / 1.59) | -19.6% / +2.1% | 42.8% | Total 1.5 menos | +123.7% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.39 / 5.00 / 8.00 | -24.1% / +30.8% / +54.7% | 3.5 (2.35 / 1.59) | -4.4% / -5.8% | -1.5 (1.95 / 1.74) | -27.3% / +9.3% | 57.4% | Visita | +54.7% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.85 / 3.60 | -6.4% / +15.5% / -20.6% | 2.5 (1.61 / 2.30) | -23.1% / +19.8% | -0.5 (1.87 / 1.83) | -10.4% / -4.6% | 45.8% | Total 1.5 menos | +89.7% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.75 / 4.40 | -2.3% / -1.5% / -14.4% | 2.5 (1.95 / 1.83) | +8.2% / -18.3% | -0.5 (1.74 / 1.95) | -5.5% / -10.7% | 49.5% | Más 2.5 | +8.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.83 / 3.95 / 3.95 | -23.9% / +26.4% / +4.7% | 2.5 (1.62 / 2.30) | -25.1% / +23.9% | -0.5 (1.77 / 1.95) | -26.6% / +14.2% | 47.4% | Total 1.5 menos | +110.7% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.25 / 6.50 / 10.00 | -38.3% / +71.3% / +142.5% | 3.5 (2.00 / 1.80) | -39.8% / +25.8% | -1.5 (1.65 / 2.10) | -56.3% / +54.3% | 52.7% | Visita | +142.5% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.50 / 16.00 | -16.0% / +71.5% / +43.4% | 4.5 (1.87 / 1.91) | +54.6% / -67.0% | -2.5 (1.74 / 2.00) | -2.1% / -12.5% | 53.4% | Empate | +71.5% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 3.05 / 3.60 / 2.25 | -40.0% / -2.9% / +20.0% | 2.5 (1.77 / 2.05) | -11.9% / +2.9% | +0.5 (1.65 / 2.10) | -23.2% / +12.0% | 47.9% | Total 1.5 menos | +49.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.56 / 4.70 / 5.25 | -17.3% / +28.6% / +2.1% | 3.5 (2.15 / 1.71) | -47.2% / +29.3% | -1.5 (2.30 / 1.56) | -14.6% / -2.2% | 51.8% | Córners menos 9.5 | +31.6% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.15 / 3.35 / 3.50 | -18.7% / +23.9% / -11.7% | 2.5 (2.10 / 1.74) | -15.3% / +3.9% | -0.5 (2.05 / 1.69) | -22.5% / +5.1% | 41.1% | Total 1.5 menos | +134.9% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.44 / 5.00 / 5.25 | -13.1% / +21.3% / -18.4% | 3.5 (1.61 / 2.30) | -52.7% / +62.3% | -1.5 (2.05 / 1.69) | -10.8% / -4.6% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.61 / 4.40 / 4.30 | +1.7% / -2.9% / -37.1% | 3.5 (1.91 / 1.87) | +54.9% / -64.7% | -0.5 (1.57 / 2.25) | -0.5% / -17.5% | 65.9% | Total 3.5 más | +55.7% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.91 / 3.75 / 3.40 | -35.5% / +1.0% / +33.6% | 3.5 (2.35 / 1.59) | +1.9% / -10.1% | -0.5 (1.87 / 1.83) | -36.8% / +21.4% | 57.1% | Visita | +33.6% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 2.10 / 4.00 / 2.85 | -22.1% / +11.0% / +0.3% | 3.5 (1.83 / 1.95) | -10.3% / -0.3% | -0.5 (2.05 / 1.69) | -24.0% / +6.3% | 60.4% | Córners más 9.5 | +19.8% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.77 / 3.90 / 3.80 | -28.5% / +11.2% / +18.1% | 3.5 (2.30 / 1.61) | -4.1% / -6.4% | -0.5 (1.74 / 1.95) | -29.7% / +16.3% | 57.9% | AH visitante +0.5 | +20.8% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 4.00 / 1.57 | +63.3% / +9.8% / -34.9% | 2.5 (1.80 / 1.87) | -4.9% / -11.9% | +0.5 (2.30 / 1.51) | +34.7% / -37.3% | 48.3% | Local | +63.3% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | 2.15 / 3.30 / 3.20 | +21.2% / -22.9% / -35.0% | 2.5 (1.95 / 1.71) | +31.6% / -44.2% | -0.5 (2.05 / 1.62) | +15.5% / -29.1% | 55.0% | Total 3.5 más | +143.6% | 🟢 Verde |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.90 / 3.15 / 2.40 | -19.2% / +1.0% / -3.8% | 2.5 (2.15 / 1.61) | -7.8% / -8.3% | +0.5 (1.51 / 2.30) | -9.3% / -7.8% | 41.0% | Total 1.5 menos | +82.6% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.50 / 3.45 / 2.55 | +24.0% / -0.9% / -44.8% | 2.5 (1.74 / 2.05) | -12.3% / +1.7% | +0.5 (1.49 / 2.45) | +16.6% / -46.9% | 47.0% | Córners más 9.5 | +60.6% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 1.91 / 3.40 / 3.80 | +0.4% / -13.8% / -16.2% | 2.5 (1.71 / 2.10) | +10.7% / -25.6% | -0.5 (1.87 / 1.83) | -1.7% / -13.1% | 57.4% | Total 3.5 más | +51.0% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.83 / 3.55 / 3.95 | -19.6% / +21.0% / -12.9% | 2.5 (1.83 / 1.95) | -22.7% / +12.9% | -0.5 (1.80 / 1.91) | -21.1% / +7.2% | 43.1% | Total 1.5 menos | +117.9% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 4.00 / 4.00 / 1.74 | -37.2% / -14.3% / +9.4% | 3.5 (2.30 / 1.56) | +54.8% / -49.1% | +0.5 (2.00 / 1.69) | -25.7% / +6.2% | 61.8% | Más 3.5 | +54.8% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 3.00 / 3.75 / 2.15 | -5.8% / -13.2% / -2.3% | 3.5 (2.10 / 1.65) | +83.1% / -78.9% | +0.5 (1.67 / 2.05) | -9.1% / -6.8% | 64.1% | Total 3.5 más | +84.4% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.55 / 3.60 / 2.50 | +13.3% / +4.1% / -33.4% | 2.5 (1.59 / 2.20) | -12.5% / -1.2% | +0.5 (1.50 / 2.35) | +10.0% / -37.4% | 52.8% | Córners menos 9.5 | +36.7% | 🟢 Verde |
| 2026-12-19 | Alverca vs Gil Vicente | 2.55 / 3.15 / 2.75 | +30.2% / -10.5% / -43.6% | 2.5 (2.05 / 1.69) | +7.3% / -19.5% | -0.5 (2.40 / 1.48) | +22.6% / -27.8% | 52.0% | Local | +30.2% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.83 / 3.55 / 4.20 | -22.9% / +23.8% / -3.0% | 2.5 (1.91 / 1.80) | -20.4% / +4.9% | -0.5 (1.77 / 1.91) | -25.6% / +10.7% | 42.5% | Total 1.5 menos | +129.0% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.18 / 7.00 / 12.00 | -8.0% / +10.3% / -22.7% | 3.5 (1.87 / 1.83) | +10.8% / -25.4% | -1.5 (1.51 / 2.30) | -23.4% / +13.6% | 52.9% | AH visitante +1.5 | +16.9% | 🟡 Amarillo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.56 / 4.20 / 5.25 | +6.7% / -16.2% / -40.1% | 2.5 (1.61 / 2.20) | +1.9% / -19.6% | -0.5 (1.53 / 2.30) | +4.7% / -27.8% | 51.0% | Total 3.5 más | +32.3% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.31 / 5.00 / 9.00 | -13.7% / +9.4% / +11.3% | 2.5 (1.71 / 2.00) | -7.3% / -8.2% | -1.5 (1.87 / 1.77) | -12.9% / -5.5% | 42.4% | Córners menos 9.5 | +31.7% | 🟡 Amarillo |
| 2026-12-20 | Arsenal vs Manchester United | 1.37 / 5.50 / 7.50 | -15.4% / +21.6% / +21.1% | 3.5 (2.15 / 1.71) | +52.0% / -49.7% | -1.5 (1.91 / 1.80) | -3.8% / -10.7% | 57.7% | Más 3.5 | +52.0% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.31 / 5.50 / 9.00 | -38.9% / +92.1% / +66.9% | 3.5 (2.35 / 1.61) | -95.8% / +57.7% | -1.5 (1.83 / 1.87) | -47.3% / +33.2% | 41.0% | Total 1.5 menos | +240.6% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.40 / 3.50 | +9.6% / -7.1% / -24.1% | 2.5 (2.05 / 1.77) | +17.9% / -24.8% | -0.5 (2.05 / 1.69) | +4.5% / -17.2% | 55.0% | Más 2.5 | +17.9% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.30 / 3.40 / 3.10 | -16.8% / -2.9% / +9.3% | 2.5 (2.00 / 1.80) | +17.8% / -26.0% | -0.5 (2.20 / 1.59) | -20.4% / +1.4% | 57.8% | Córners menos 9.5 | +72.8% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.65 / 4.50 | -6.8% / +0.3% / -10.7% | 2.5 (1.87 / 1.91) | -4.2% / -6.9% | -0.5 (1.71 / 1.95) | -9.7% / -7.6% | 46.0% | Córners más 9.5 | +25.8% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 4.10 / 3.60 / 1.91 | -14.8% / -12.3% / +4.7% | 2.5 (1.95 / 1.83) | +20.8% / -30.1% | +0.5 (1.87 / 1.83) | -15.6% / +0.6% | 57.4% | Total 3.5 más | +53.4% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 10.00 / 6.50 / 1.24 | +11.6% / +22.2% / -13.5% | 3.5 (1.83 / 1.91) | -36.3% / +24.6% | +1.5 (2.15 / 1.61) | -16.5% / -1.8% | 47.9% | Total 1.5 menos | +32.9% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.40 / 3.15 / 3.10 | -31.8% / -1.6% / +25.1% | 2.5 (2.15 / 1.67) | -10.0% / -3.1% | -0.5 (2.30 / 1.53) | -34.7% / +9.3% | 36.2% | Total 1.5 menos | +94.4% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.30 / 5.25 | -22.7% / +26.2% / +15.4% | 2.5 (1.67 / 2.25) | -15.4% / +10.9% | -0.5 (1.54 / 2.35) | -25.0% / +20.7% | 51.0% | Total 1.5 menos | +45.7% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.65 / 4.20 / 1.77 | -6.9% / +20.5% / -19.0% | 3.5 (2.15 / 1.69) | -61.5% / +38.7% | +0.5 (2.00 / 1.74) | +8.4% / -20.3% | 50.1% | Total 1.5 menos | +63.9% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.91 / 3.70 / 3.45 | -10.5% / +6.1% / -15.6% | 3.5 (2.30 / 1.61) | -51.6% / +26.8% | -0.5 (1.87 / 1.83) | -12.4% / -2.6% | 48.2% | Total 1.5 menos | +40.9% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.60 / 3.00 | -29.9% / +3.9% / +13.3% | 2.5 (1.57 / 2.30) | -9.4% / -2.6% | -0.5 (2.00 / 1.69) | -33.3% / +12.6% | 56.9% | Córners menos 9.5 | +56.2% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | 3.85 / 3.60 / 1.83 | -3.3% / -2.0% / -12.6% | 2.5 (1.77 / 1.91) | -8.7% / -7.6% | +0.5 (1.87 / 1.77) | -2.2% / -15.7% | 48.0% | Total 1.5 menos | +24.2% | 🟡 Amarillo |
| 2026-12-20 | OFI Crete vs Kalamata | 1.74 / 3.70 / 4.30 | -20.9% / +15.3% / +0.7% | 2.5 (1.74 / 1.95) | -18.8% / +4.1% | -0.5 (1.69 / 2.00) | -23.3% / +9.2% | 47.9% | Total 1.5 menos | +90.3% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.08 / 10.00 / 19.00 | -13.6% / +46.1% / +6.6% | 3.5 (2.00 / 1.71) | +25.5% / -36.1% | -2.5 (1.87 / 1.77) | -14.9% / -3.6% | 52.3% | Empate | +46.1% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -8.0% / +7.5% / -22.4% | 3.5 (2.10 / 1.62) | +41.2% / -46.7% | -2.5 (2.20 / 1.56) | +10.8% / -22.8% | 46.9% | Más 3.5 | +41.2% | 🟢 Verde |
| 2026-12-20 | Atalanta vs Napoli | 2.45 / 3.70 / 2.40 | +15.1% / +15.1% / -47.4% | 3.5 (2.10 / 1.67) | -81.5% / +52.0% | -0.5 (2.35 / 1.50) | +10.4% / -20.5% | 45.5% | Total 1.5 menos | +153.5% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.25 / 3.15 | -10.6% / +4.5% / -14.3% | 2.5 (1.91 / 1.87) | -13.5% / +2.3% | -0.5 (2.15 / 1.62) | -12.7% / -3.5% | 46.4% | Total 1.5 menos | +79.1% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.20 / 3.00 / 3.35 | -2.9% / -13.9% / -8.9% | 2.5 (2.35 / 1.59) | +34.8% / -32.3% | -0.5 (2.20 / 1.61) | -2.9% / -10.2% | 56.5% | Total 3.5 más | +36.1% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.00 / 3.10 / 3.85 | +2.1% / -8.8% / -24.8% | 2.5 (2.05 / 1.74) | -3.1% / -8.2% | -0.5 (1.95 / 1.77) | -0.4% / -13.4% | 45.1% | Total 1.5 menos | +42.2% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.25 / 3.30 / 3.05 | -13.8% / +5.0% / -8.9% | 2.5 (1.83 / 1.95) | -14.0% / +3.6% | -0.5 (2.15 / 1.62) | -17.6% / +0.2% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.10 / 3.85 / 3.05 | -19.2% / -13.2% / +18.9% | 3.5 (1.95 / 1.77) | +87.5% / -92.9% | -0.5 (2.00 / 1.69) | -23.0% / +3.9% | 66.3% | Total 3.5 más | +89.6% | 🟡 Amarillo |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.60 / 4.50 / 1.59 | -43.5% / -15.5% / +9.5% | 3.5 (1.87 / 1.83) | -19.8% / +4.7% | +0.5 (2.25 / 1.54) | -30.1% / +6.2% | 48.8% | Visita | +9.5% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.45 / 4.90 / 5.75 | -12.8% / +20.0% / -10.6% | 3.5 (1.91 / 1.80) | -25.4% / +9.7% | -1.5 (2.05 / 1.65) | -19.4% / -0.2% | 55.8% | Empate | +20.0% | 🔴 Rojo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 14.00 | -14.1% / +55.5% / -11.0% | 4.5 (2.05 / 1.65) | -45.4% / +20.7% | -2.5 (1.80 / 1.83) | -28.2% / +10.2% | 51.0% | Empate | +55.5% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.55 / 3.75 / 2.40 | -20.4% / -4.8% / +4.2% | 3.5 (2.00 / 1.74) | +88.3% / -89.8% | +0.5 (1.53 / 2.30) | -13.6% / -0.1% | 69.6% | Total 3.5 más | +88.7% | 🟢 Verde |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.45 / 3.10 / 2.95 | -3.5% / -1.0% / -15.3% | 2.5 (2.15 / 1.62) | +1.7% / -14.3% | -0.5 (2.30 / 1.51) | -9.4% / -8.3% | 48.3% | Total 1.5 menos | +32.9% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 1.91 / 3.45 / 3.70 | +20.9% / -21.1% / -48.9% | 2.5 (1.87 / 1.77) | +12.5% / -29.6% | -0.5 (1.83 / 1.77) | +16.1% / -35.1% | 53.5% | Total 3.5 más | +37.4% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.35 / 3.20 / 2.95 | -27.1% / +12.6% / -0.3% | 2.5 (2.00 / 1.69) | -15.3% / -2.6% | -0.5 (2.20 / 1.54) | -31.8% / +6.3% | 43.4% | Total 1.5 menos | +96.6% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.38 / 5.25 / 6.50 | -8.9% / +13.2% / -20.0% | 3.5 (1.87 / 1.83) | +19.6% / -34.0% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Total 3.5 más | +21.2% | 🟡 Amarillo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.70 / 3.30 / 2.50 | +15.5% / +2.6% / -34.6% | 2.5 (1.83 / 1.87) | -13.5% / -1.3% | +0.5 (1.49 / 2.40) | +9.9% / -37.2% | 44.7% | Total 1.5 menos | +62.2% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 15 verdes, 42 amarillos, 8 rojos, 2 pendientes, 0 terminados sin momio.
Único(s) sin valor: AFC Bournemouth–Coventry City (mejor EV +54.7%, Visita), Manchester City–Hull City (mejor EV +142.5%, Visita), Barcelona–Real Sociedad (mejor EV +71.5%, Empate), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Deportivo–Real Madrid (mejor EV +32.9%, Total 1.5 menos), Olympiacos–Panetolikos (mejor EV +46.1%, Empate), NEC Nijmegen–ADO Den Haag (mejor EV +20.0%, Empate), PSV Eindhoven–PEC Zwolle (mejor EV +55.5%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
