# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-16.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.30 / 5.75 / 7.00 | -18.7% / +48.7% / -17.5% | 3.5 (1.65 / 2.20) | -82.8% / +96.9% | -1.5 (1.74 / 1.95) | -46.5% / +35.2% | 48.1% | Total 1.5 menos | +297.3% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 2.85 / 3.75 / 2.15 | -20.2% / -3.3% / -0.6% | 3.5 (1.87 / 1.91) | +25.2% / -36.9% | +0.5 (1.67 / 2.10) | -10.4% / -2.9% | 63.6% | Total 3.5 más | +26.1% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 8.50 / 5.75 / 1.27 | +21.7% / +21.5% / -18.0% | 3.5 (1.95 / 1.83) | +3.9% / -14.2% | +1.5 (2.00 / 1.71) | -16.0% / -0.6% | 57.9% | Córners más 9.5 | +43.8% | 🟡 Amarillo |
| 2026-12-18 | Telstar vs Willem II | 1.77 / 3.95 / 4.00 | -53.1% / +23.8% / +68.6% | 2.5 (1.61 / 2.20) | -26.2% / +18.9% | -0.5 (1.69 / 2.00) | -55.2% / +47.0% | 46.5% | Total 1.5 menos | +124.6% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.1% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 6.00 / 4.60 / 1.45 | +17.3% / +18.7% / -20.5% | 3.5 (2.25 / 1.59) | -25.2% / +6.0% | +1.5 (1.62 / 2.10) | -19.7% / +6.2% | 55.7% | Empate | +18.7% | 🟡 Amarillo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.48 / 4.30 / 5.75 | -23.9% / +28.5% / +6.8% | 2.5 (1.65 / 2.25) | -25.3% / +22.9% | -1.5 (2.25 / 1.59) | -19.6% / +2.1% | 42.8% | Total 1.5 menos | +123.2% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.39 / 5.00 / 8.00 | -24.1% / +30.8% / +54.7% | 3.5 (2.35 / 1.59) | -4.4% / -5.8% | -1.5 (1.95 / 1.74) | -27.3% / +9.3% | 57.4% | Visita | +54.7% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.85 / 3.60 | -6.4% / +15.5% / -20.6% | 2.5 (1.61 / 2.35) | -23.1% / +22.4% | -0.5 (1.87 / 1.83) | -10.4% / -4.6% | 45.8% | Total 1.5 menos | +90.8% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.75 / 4.40 | -2.3% / -1.5% / -14.4% | 2.5 (1.95 / 1.83) | +8.2% / -18.3% | -0.5 (1.74 / 1.95) | -5.5% / -10.7% | 49.5% | Más 2.5 | +8.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.83 / 3.95 / 3.95 | -23.9% / +26.4% / +4.7% | 2.5 (1.65 / 2.25) | -24.1% / +21.3% | -0.5 (1.77 / 1.95) | -26.6% / +14.2% | 47.4% | Total 1.5 menos | +91.1% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.25 / 6.50 / 10.00 | -38.3% / +71.3% / +142.5% | 3.5 (2.00 / 1.80) | -39.8% / +25.8% | -1.5 (1.65 / 2.10) | -56.3% / +54.3% | 52.7% | Visita | +142.5% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.50 / 16.00 | -16.0% / +71.5% / +43.4% | 4.5 (1.91 / 1.87) | +57.9% / -67.7% | -2.5 (1.77 / 1.95) | -0.5% / -14.6% | 53.4% | Empate | +71.5% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 3.05 / 3.60 / 2.25 | -40.0% / -2.9% / +20.0% | 2.5 (1.74 / 2.10) | -13.3% / +5.5% | +0.5 (1.62 / 2.15) | -24.2% / +14.7% | 47.9% | Total 1.5 menos | +49.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.53 / 4.80 / 5.50 | -18.8% / +31.4% / +7.0% | 3.5 (2.15 / 1.69) | -47.2% / +27.5% | -1.5 (2.30 / 1.56) | -14.6% / -2.2% | 51.8% | Empate | +31.4% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.10 / 3.40 / 3.55 | -20.6% / +25.7% / -10.5% | 2.5 (2.10 / 1.74) | -15.3% / +3.9% | -0.5 (2.05 / 1.69) | -22.5% / +5.1% | 41.1% | Total 1.5 menos | +134.9% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.44 / 5.00 / 5.25 | -13.1% / +21.3% / -18.4% | 3.5 (1.61 / 2.30) | -52.7% / +62.3% | -1.5 (2.05 / 1.69) | -10.8% / -4.6% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.61 / 4.40 / 4.30 | +1.7% / -2.9% / -37.1% | 3.5 (1.91 / 1.87) | +54.9% / -64.7% | -0.5 (1.57 / 2.25) | -0.5% / -17.5% | 65.9% | Total 3.5 más | +55.7% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.87 / 3.80 / 3.55 | -36.8% / +2.3% / +39.4% | 3.5 (2.35 / 1.59) | +1.9% / -10.1% | -0.5 (1.83 / 1.87) | -38.0% / +23.8% | 57.1% | Visita | +39.4% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 2.15 / 3.95 / 2.70 | -20.3% / +9.6% / -5.0% | 3.5 (1.83 / 1.91) | -10.3% / -2.5% | -0.5 (2.10 / 1.65) | -22.1% / +3.5% | 60.4% | Córners más 9.5 | +20.6% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.77 / 3.90 / 3.80 | -28.5% / +11.2% / +18.1% | 3.5 (2.30 / 1.61) | -4.1% / -6.4% | -0.5 (1.74 / 1.95) | -29.7% / +16.3% | 57.9% | Córners más 9.5 | +18.5% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 4.00 / 1.57 | +63.3% / +9.8% / -34.9% | 2.5 (1.80 / 1.87) | -4.9% / -11.9% | +0.5 (2.30 / 1.51) | +34.7% / -37.3% | 48.3% | Local | +63.3% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | 2.15 / 3.30 / 3.20 | +21.2% / -22.9% / -35.0% | 2.5 (1.95 / 1.71) | +31.6% / -44.2% | -0.5 (2.05 / 1.62) | +15.5% / -29.1% | 55.0% | Total 3.5 más | +124.3% | 🟢 Verde |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.90 / 3.15 / 2.40 | -19.2% / +1.0% / -3.8% | 2.5 (2.15 / 1.61) | -7.8% / -8.3% | +0.5 (1.51 / 2.30) | -9.3% / -7.8% | 41.0% | Total 1.5 menos | +82.9% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.50 / 3.45 / 2.55 | +24.0% / -0.9% / -44.8% | 2.5 (1.74 / 2.05) | -12.3% / +1.7% | +0.5 (1.49 / 2.45) | +16.6% / -46.9% | 47.0% | Córners más 9.5 | +61.7% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 1.87 / 3.45 / 3.90 | -1.7% / -12.5% / -14.0% | 2.5 (1.71 / 2.10) | +10.7% / -25.6% | -0.5 (1.83 / 1.87) | -3.6% / -11.3% | 57.4% | Total 3.5 más | +51.0% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.83 / 3.55 / 3.95 | -19.6% / +21.0% / -12.9% | 2.5 (1.83 / 1.95) | -22.7% / +12.9% | -0.5 (1.80 / 1.91) | -21.1% / +7.2% | 43.1% | Total 1.5 menos | +117.9% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.80 / 3.95 / 1.80 | -40.3% / -15.4% / +13.2% | 3.5 (2.30 / 1.54) | +54.8% / -49.6% | +0.5 (1.91 / 1.74) | -29.1% / +9.4% | 61.8% | Más 3.5 | +54.8% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 3.00 / 3.75 / 2.15 | -5.8% / -13.2% / -2.3% | 3.5 (2.10 / 1.65) | +83.1% / -78.9% | +0.5 (1.67 / 2.05) | -9.1% / -6.8% | 64.1% | Total 3.5 más | +84.4% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.55 / 3.60 / 2.50 | +13.3% / +4.1% / -33.4% | 2.5 (1.59 / 2.20) | -12.5% / -1.2% | +0.5 (1.50 / 2.35) | +10.0% / -37.4% | 52.8% | Córners menos 9.5 | +33.6% | 🟢 Verde |
| 2026-12-19 | Alverca vs Gil Vicente | 2.55 / 3.15 / 2.75 | +30.2% / -10.5% / -43.6% | 2.5 (2.05 / 1.69) | +7.3% / -19.5% | -0.5 (2.40 / 1.48) | +22.6% / -27.8% | 52.0% | Local | +30.2% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.83 / 3.55 / 4.20 | -22.9% / +23.8% / -3.0% | 2.5 (1.91 / 1.80) | -20.4% / +4.9% | -0.5 (1.77 / 1.91) | -25.6% / +10.7% | 42.5% | Total 1.5 menos | +129.0% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.18 / 7.00 / 12.00 | -8.0% / +10.3% / -22.7% | 3.5 (1.87 / 1.83) | +10.8% / -25.4% | -1.5 (1.51 / 2.30) | -23.4% / +13.6% | 52.9% | AH visitante +1.5 | +16.9% | 🟡 Amarillo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.56 / 4.20 / 5.25 | +6.7% / -16.2% / -40.1% | 2.5 (1.61 / 2.20) | +1.9% / -19.6% | -0.5 (1.53 / 2.30) | +4.7% / -27.8% | 51.0% | Total 3.5 más | +32.3% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.31 / 5.00 / 9.00 | -13.7% / +9.4% / +11.3% | 2.5 (1.71 / 2.00) | -7.3% / -8.2% | -1.5 (1.87 / 1.77) | -12.9% / -5.5% | 42.4% | Córners menos 9.5 | +30.9% | 🟡 Amarillo |
| 2026-12-20 | Arsenal vs Manchester United | 1.35 / 5.25 / 7.50 | -16.6% / +16.0% / +21.1% | 3.5 (2.10 / 1.69) | +48.4% / -50.5% | -1.5 (1.87 / 1.80) | -5.8% / -10.7% | 57.7% | Total 3.5 más | +52.9% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.31 / 5.50 / 9.00 | -38.9% / +92.1% / +66.9% | 3.5 (2.30 / 1.59) | -95.8% / +56.0% | -1.5 (1.80 / 1.83) | -48.2% / +30.6% | 41.0% | Total 1.5 menos | +240.6% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.35 / 3.45 | +9.6% / -8.4% / -25.2% | 2.5 (2.05 / 1.74) | +17.9% / -26.0% | -0.5 (2.00 / 1.69) | +2.0% / -17.2% | 55.0% | Más 2.5 | +17.9% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.30 / 3.35 / 3.10 | -16.8% / -4.3% / +9.3% | 2.5 (1.95 / 1.80) | +15.0% / -26.0% | -0.5 (2.20 / 1.57) | -20.4% / +0.3% | 57.8% | Córners menos 9.5 | +60.7% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.65 / 4.50 | -6.8% / +0.3% / -10.7% | 2.5 (1.87 / 1.87) | -4.2% / -8.8% | -0.5 (1.69 / 2.00) | -11.0% / -5.3% | 46.0% | Córners más 9.5 | +25.8% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 3.95 / 3.60 / 1.91 | -17.9% / -12.3% / +4.7% | 2.5 (1.95 / 1.80) | +20.8% / -31.4% | +0.5 (1.83 / 1.83) | -17.2% / +0.6% | 57.4% | Total 3.5 más | +54.7% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 10.00 / 6.50 / 1.24 | +11.6% / +22.2% / -13.5% | 3.5 (1.87 / 1.91) | -35.0% / +24.6% | +1.5 (2.15 / 1.61) | -16.5% / -1.8% | 47.9% | Total 1.5 menos | +32.5% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.40 / 3.15 / 3.10 | -31.8% / -1.6% / +25.1% | 2.5 (2.15 / 1.67) | -10.0% / -3.1% | -0.5 (2.25 / 1.54) | -36.1% / +10.3% | 36.2% | Total 1.5 menos | +97.1% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.20 / 5.25 | -22.7% / +23.3% / +15.4% | 2.5 (1.65 / 2.20) | -16.5% / +8.4% | -0.5 (1.53 / 2.30) | -25.7% / +18.1% | 51.0% | Total 1.5 menos | +45.7% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.60 / 4.10 / 1.74 | -8.2% / +17.7% / -20.3% | 3.5 (2.10 / 1.69) | -62.4% / +38.7% | +0.5 (1.95 / 1.71) | +5.8% / -21.5% | 50.1% | Total 1.5 menos | +63.9% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.91 / 3.65 / 3.40 | -10.5% / +4.7% / -16.8% | 3.5 (2.15 / 1.65) | -54.8% / +29.9% | -0.5 (1.87 / 1.80) | -12.4% / -4.3% | 48.2% | Total 1.5 menos | +40.9% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.60 / 3.00 | -29.9% / +3.9% / +13.3% | 2.5 (1.57 / 2.30) | -9.4% / -2.6% | -0.5 (2.00 / 1.67) | -33.3% / +11.0% | 56.9% | Córners menos 9.5 | +55.3% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | 3.85 / 3.60 / 1.83 | -3.3% / -2.0% / -12.6% | 2.5 (1.77 / 1.91) | -8.7% / -7.6% | +0.5 (1.87 / 1.77) | -2.2% / -15.7% | 48.0% | Total 1.5 menos | +17.7% | 🟡 Amarillo |
| 2026-12-20 | OFI Crete vs Kalamata | 1.71 / 3.60 / 4.40 | -22.1% / +12.2% / +3.1% | 2.5 (1.74 / 1.91) | -18.8% / +1.8% | -0.5 (1.67 / 2.00) | -24.3% / +9.2% | 47.9% | Total 1.5 menos | +90.3% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.09 / 9.50 / 18.00 | -13.0% / +38.8% / +1.0% | 3.5 (1.95 / 1.71) | +22.5% / -36.1% | -2.5 (1.87 / 1.74) | -14.9% / -5.2% | 52.3% | Empate | +38.8% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -8.0% / +7.5% / -22.4% | 3.5 (2.10 / 1.62) | +41.2% / -46.7% | -2.5 (2.20 / 1.54) | +10.8% / -23.6% | 46.9% | Más 3.5 | +41.2% | 🟢 Verde |
| 2026-12-20 | Atalanta vs Napoli | 2.60 / 3.70 / 2.30 | +22.2% / +15.1% / -49.6% | 3.5 (2.10 / 1.67) | -81.5% / +52.0% | +0.5 (1.57 / 2.20) | +22.7% / -51.8% | 45.5% | Total 1.5 menos | +129.3% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.20 / 3.10 | -10.6% / +2.9% / -15.6% | 2.5 (1.91 / 1.80) | -13.5% / -1.5% | -0.5 (2.10 / 1.61) | -14.7% / -4.6% | 46.4% | Total 1.5 menos | +77.8% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.20 / 3.00 / 3.30 | -2.9% / -13.9% / -10.3% | 2.5 (2.25 / 1.59) | +29.1% / -32.3% | -0.5 (2.10 / 1.61) | -7.4% / -10.2% | 56.5% | Total 3.5 más | +36.1% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.00 / 3.05 / 3.80 | +2.1% / -10.2% / -25.8% | 2.5 (2.05 / 1.71) | -3.1% / -9.6% | -0.5 (1.91 / 1.74) | -2.6% / -14.8% | 45.1% | Total 1.5 menos | +41.2% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.20 / 3.25 / 3.00 | -15.7% / +3.4% / -10.4% | 2.5 (1.80 / 1.95) | -15.6% / +3.6% | -0.5 (2.10 / 1.61) | -19.5% / -0.9% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.05 / 3.80 / 3.00 | -21.1% / -14.4% / +17.0% | 3.5 (1.91 / 1.74) | +83.3% / -93.1% | -0.5 (1.95 / 1.69) | -24.9% / +3.9% | 66.3% | Total 3.5 más | +89.1% | 🟡 Amarillo |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.50 / 4.40 / 1.59 | -44.7% / -17.4% / +9.5% | 3.5 (1.87 / 1.80) | -19.8% / +2.8% | +0.5 (2.20 / 1.54) | -31.7% / +6.2% | 48.8% | Visita | +9.5% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.44 / 4.80 / 5.50 | -13.4% / +17.6% / -14.5% | 3.5 (1.87 / 1.77) | -27.0% / +7.8% | -1.5 (2.05 / 1.62) | -19.4% / -1.4% | 55.8% | Empate | +17.6% | 🔴 Rojo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 14.00 | -14.1% / +55.5% / -11.0% | 4.5 (2.05 / 1.65) | -45.4% / +20.7% | -2.5 (1.80 / 1.83) | -28.2% / +10.2% | 51.0% | Empate | +55.5% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.55 / 3.70 / 2.40 | -20.4% / -6.1% / +4.2% | 3.5 (2.00 / 1.69) | +88.3% / -90.1% | +0.5 (1.51 / 2.25) | -14.4% / -2.3% | 69.6% | Total 3.5 más | +89.2% | 🟢 Verde |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.45 / 3.05 / 2.90 | -3.5% / -2.6% / -16.8% | 2.5 (2.10 / 1.61) | -0.7% / -15.3% | -0.5 (2.30 / 1.50) | -9.4% / -9.1% | 48.3% | Total 1.5 menos | +32.9% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 1.91 / 3.45 / 3.70 | +20.9% / -21.1% / -48.9% | 2.5 (1.87 / 1.77) | +12.5% / -29.6% | -0.5 (1.83 / 1.77) | +16.1% / -35.1% | 53.5% | Total 3.5 más | +38.0% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.35 / 3.20 / 2.95 | -27.1% / +12.6% / -0.3% | 2.5 (2.00 / 1.69) | -15.3% / -2.6% | -0.5 (2.20 / 1.54) | -31.8% / +6.3% | 43.4% | Total 1.5 menos | +96.6% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.37 / 5.25 / 6.50 | -9.4% / +13.2% / -20.0% | 3.5 (1.83 / 1.80) | +17.3% / -35.2% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Total 3.5 más | +21.2% | 🟡 Amarillo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.75 / 3.30 / 2.40 | +17.6% / +2.6% / -37.2% | 2.5 (1.83 / 1.83) | -13.5% / -3.2% | +0.5 (1.51 / 2.25) | +11.7% / -41.2% | 44.7% | Total 1.5 menos | +62.2% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 15 verdes, 41 amarillos, 9 rojos, 2 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +297.3%, Total 1.5 menos), AFC Bournemouth–Coventry City (mejor EV +54.7%, Visita), Manchester City–Hull City (mejor EV +142.5%, Visita), Barcelona–Real Sociedad (mejor EV +71.5%, Empate), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Deportivo–Real Madrid (mejor EV +32.5%, Total 1.5 menos), Olympiacos–Panetolikos (mejor EV +38.8%, Empate), NEC Nijmegen–ADO Den Haag (mejor EV +17.6%, Empate), PSV Eindhoven–PEC Zwolle (mejor EV +55.5%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
