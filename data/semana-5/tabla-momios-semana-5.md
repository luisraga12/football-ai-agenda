# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-16.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.30 / 5.75 / 7.00 | -45.1% / +82.2% / +83.4% | 3.5 (1.65 / 2.20) | -82.8% / +96.9% | -1.5 (1.74 / 1.95) | -46.5% / +35.2% | 48.1% | Total 1.5 menos | +297.3% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 2.85 / 3.75 / 2.15 | +3.1% / -1.0% / -19.6% | 3.5 (1.87 / 1.91) | +25.2% / -36.9% | +0.5 (1.67 / 2.10) | +4.3% / -21.4% | 63.6% | Total 3.5 más | +27.4% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 8.50 / 5.75 / 1.27 | +172.5% / +47.3% / -46.2% | 3.5 (1.95 / 1.83) | +3.9% / -14.2% | +1.5 (2.00 / 1.71) | +15.3% / -27.4% | 57.9% | Local | +172.5% | 🔴 Rojo |
| 2026-12-18 | Telstar vs Willem II | 1.71 / 4.00 / 4.20 | -40.0% / +27.6% / +39.0% | 2.5 (1.61 / 2.20) | -26.2% / +18.9% | -0.5 (1.65 / 2.05) | -42.4% / +33.2% | 46.5% | Total 1.5 menos | +124.6% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.1% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 6.00 / 4.60 / 1.45 | +114.4% / +30.2% / -47.7% | 3.5 (2.25 / 1.59) | -25.2% / +6.0% | +1.5 (1.62 / 2.10) | +4.1% / -24.5% | 55.7% | Local | +114.4% | 🟡 Amarillo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.48 / 4.30 / 5.75 | -27.0% / +30.9% / +15.4% | 2.5 (1.65 / 2.25) | -25.3% / +22.9% | -1.5 (2.25 / 1.57) | -19.6% / +1.0% | 42.8% | Total 1.5 menos | +122.9% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.39 / 5.00 / 8.00 | -33.4% / +38.1% / +96.5% | 3.5 (2.35 / 1.59) | -4.4% / -5.8% | -1.5 (1.95 / 1.74) | -27.3% / +9.3% | 57.4% | Visita | +96.5% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.85 / 3.60 | -4.1% / +14.5% / -23.8% | 2.5 (1.61 / 2.35) | -23.1% / +22.4% | -0.5 (1.87 / 1.83) | -8.2% / -6.7% | 45.8% | Total 1.5 menos | +90.8% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.75 / 4.40 | -3.8% / -0.7% / -11.8% | 2.5 (1.95 / 1.83) | +8.2% / -18.3% | -0.5 (1.74 / 1.95) | -6.9% / -9.2% | 49.5% | Más 2.5 | +8.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.91 / 3.90 / 3.75 | -25.6% / +25.9% / +7.9% | 2.5 (1.65 / 2.25) | -24.1% / +21.3% | -0.5 (1.80 / 1.87) | -29.9% / +14.1% | 47.4% | Total 1.5 menos | +91.1% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.24 / 7.00 / 10.00 | -59.6% / +92.3% / +298.5% | 3.5 (2.00 / 1.80) | -39.8% / +25.8% | -1.5 (1.65 / 2.10) | -56.3% / +54.3% | 52.7% | Visita | +298.5% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.00 / 15.00 | -30.1% / +106.4% / +157.8% | 4.5 (1.91 / 1.87) | +57.9% / -67.7% | -2.5 (1.74 / 1.91) | -2.1% / -16.5% | 53.4% | Visita | +157.8% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 3.05 / 3.60 / 2.25 | -0.7% / +5.6% / -14.3% | 2.5 (1.74 / 2.10) | -13.3% / +5.5% | +0.5 (1.62 / 2.15) | +0.6% / -18.1% | 47.9% | Total 1.5 menos | +49.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.53 / 4.80 / 5.50 | -25.5% / +36.3% / +25.3% | 3.5 (2.15 / 1.69) | -47.2% / +27.5% | -1.5 (2.30 / 1.56) | -14.6% / -2.2% | 51.8% | Empate | +36.3% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.10 / 3.40 / 3.55 | -22.6% / +26.1% / -7.6% | 2.5 (2.10 / 1.74) | -15.3% / +3.9% | -0.5 (2.05 / 1.69) | -24.4% / +6.7% | 41.1% | Total 1.5 menos | +134.9% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.44 / 5.00 / 5.25 | -21.1% / +29.4% / +2.2% | 3.5 (1.61 / 2.30) | -52.7% / +62.3% | -1.5 (2.05 / 1.69) | -10.8% / -4.6% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.61 / 4.40 / 4.30 | -18.4% / +11.2% / +2.8% | 3.5 (1.91 / 1.87) | +54.9% / -64.7% | -0.5 (1.57 / 2.25) | -20.2% / +10.7% | 65.9% | Total 3.5 más | +55.7% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.87 / 3.80 / 3.55 | -37.0% / +2.3% / +39.9% | 3.5 (2.35 / 1.59) | +1.9% / -10.1% | -0.5 (1.83 / 1.87) | -38.3% / +24.0% | 57.1% | Visita | +39.9% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 2.15 / 3.95 / 2.70 | -17.4% / +9.5% / -8.6% | 3.5 (1.83 / 1.91) | -10.3% / -2.5% | -0.5 (2.10 / 1.65) | -19.3% / +1.3% | 60.4% | Córners más 9.5 | +20.6% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.77 / 3.90 / 3.80 | -16.2% / +7.9% / -5.0% | 3.5 (2.30 / 1.61) | -4.1% / -6.4% | -0.5 (1.74 / 1.95) | -17.6% / +2.8% | 57.9% | Córners más 9.5 | +18.5% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 4.00 / 1.57 | +63.3% / +9.8% / -34.9% | 2.5 (1.80 / 1.87) | -4.9% / -11.9% | +0.5 (2.30 / 1.51) | +34.7% / -37.3% | 48.3% | Local | +63.3% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | pendiente | — | — | — | — | — | 54.4% | — | — | ⏳ Pendiente |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.90 / 3.15 / 2.40 | -11.4% / +1.8% / -10.9% | 2.5 (2.15 / 1.61) | -7.8% / -8.3% | +0.5 (1.51 / 2.30) | -4.9% / -14.6% | 41.0% | Total 1.5 menos | +82.9% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.50 / 3.45 / 2.55 | +27.0% / -1.8% / -47.1% | 2.5 (1.74 / 2.05) | -12.3% / +1.7% | +0.5 (1.49 / 2.45) | +17.9% / -49.2% | 47.0% | Córners más 9.5 | +61.8% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 1.83 / 3.40 / 3.85 | +0.3% / -15.4% / -21.4% | 2.5 (1.69 / 2.10) | +9.1% / -25.6% | -0.5 (1.80 / 1.87) | -1.6% / -15.3% | 57.4% | Total 3.5 más | +51.0% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.83 / 3.55 / 3.95 | -25.6% / +23.2% / -2.5% | 2.5 (1.83 / 1.95) | -22.7% / +12.9% | -0.5 (1.80 / 1.91) | -26.9% / +13.4% | 43.1% | Total 1.5 menos | +117.9% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.80 / 3.95 / 1.80 | +24.5% / -0.2% / -24.5% | 3.5 (2.30 / 1.54) | +54.8% / -49.6% | +0.5 (1.91 / 1.74) | +10.8% / -27.0% | 61.8% | Más 3.5 | +54.8% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.95 / 3.70 / 2.10 | -10.9% / -14.7% / -1.8% | 3.5 (2.10 / 1.62) | +83.1% / -79.2% | +0.5 (1.65 / 2.00) | -12.4% / -6.5% | 64.1% | Total 3.5 más | +84.4% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.55 / 3.60 / 2.50 | +24.6% / +1.4% / -42.6% | 2.5 (1.59 / 2.20) | -12.5% / -1.2% | +0.5 (1.50 / 2.35) | +15.6% / -46.0% | 52.8% | Córners menos 9.5 | +33.5% | 🟢 Verde |
| 2026-12-19 | Alverca vs Gil Vicente | 2.55 / 3.15 / 2.75 | +14.8% / -6.6% / -30.4% | 2.5 (2.05 / 1.69) | +7.3% / -19.5% | -0.5 (2.40 / 1.48) | +8.1% / -18.9% | 52.0% | Local | +14.8% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.80 / 3.50 / 4.10 | -26.1% / +22.7% / -2.0% | 2.5 (1.91 / 1.77) | -20.4% / +3.1% | -0.5 (1.74 / 1.87) | -28.6% / +10.2% | 42.5% | Total 1.5 menos | +129.0% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.18 / 7.00 / 12.00 | -30.8% / +61.6% / +120.7% | 3.5 (1.87 / 1.83) | +10.8% / -25.4% | -1.5 (1.51 / 2.30) | -23.4% / +13.6% | 52.9% | Visita | +120.7% | 🔴 Rojo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.56 / 4.20 / 5.25 | -9.3% / -2.0% / -3.6% | 2.5 (1.61 / 2.20) | +1.9% / -19.6% | -0.5 (1.53 / 2.30) | -11.0% / -4.1% | 51.0% | Total 3.5 más | +32.3% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.31 / 5.00 / 9.00 | -24.6% / +23.1% / +61.1% | 2.5 (1.71 / 2.00) | -7.3% / -8.2% | -1.5 (1.87 / 1.77) | -12.9% / -5.5% | 42.4% | Visita | +61.1% | 🔴 Rojo |
| 2026-12-20 | Arsenal vs Manchester United | 1.35 / 5.25 / 7.50 | -21.7% / +21.6% / +41.6% | 3.5 (2.10 / 1.69) | +48.4% / -50.5% | -1.5 (1.87 / 1.80) | -5.8% / -10.7% | 57.7% | Total 3.5 más | +52.9% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.32 / 5.50 / 8.50 | -46.1% / +99.8% / +94.5% | 3.5 (2.30 / 1.59) | -95.8% / +56.0% | -1.5 (1.80 / 1.83) | -48.2% / +30.6% | 41.0% | Total 1.5 menos | +240.6% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.35 / 3.45 | +4.4% / -6.8% / -18.6% | 2.5 (2.05 / 1.74) | +17.9% / -26.0% | -0.5 (2.00 / 1.69) | -2.9% / -13.1% | 55.0% | Más 2.5 | +17.9% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.30 / 3.35 / 3.10 | -10.4% / -4.6% / +1.0% | 2.5 (1.95 / 1.80) | +15.0% / -26.0% | -0.5 (2.20 / 1.57) | -14.3% / -4.1% | 57.8% | Córners menos 9.5 | +60.7% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.65 / 4.50 | -6.5% / +0.1% / -11.3% | 2.5 (1.87 / 1.87) | -4.2% / -8.8% | -0.5 (1.69 / 2.00) | -10.7% / -5.7% | 46.0% | Córners más 9.5 | +25.9% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 3.95 / 3.60 / 1.91 | +30.3% / -4.9% / -22.5% | 2.5 (1.95 / 1.80) | +20.8% / -31.4% | +0.5 (1.83 / 1.83) | +8.9% / -25.5% | 57.4% | Total 3.5 más | +54.7% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 10.00 / 6.50 / 1.24 | +193.7% / +60.6% / -43.3% | 3.5 (1.87 / 1.91) | -35.0% / +24.6% | +1.5 (2.15 / 1.61) | +16.3% / -26.2% | 47.9% | Local | +193.7% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.40 / 3.15 / 3.10 | -33.5% / -1.9% / +27.5% | 2.5 (2.15 / 1.67) | -10.0% / -3.1% | -0.5 (2.25 / 1.54) | -37.7% / +11.4% | 36.2% | Total 1.5 menos | +97.1% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.20 / 5.25 | -30.4% / +27.1% / +36.0% | 2.5 (1.65 / 2.20) | -16.5% / +8.4% | -0.5 (1.53 / 2.30) | -33.1% / +29.2% | 51.0% | Total 1.5 menos | +45.7% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.60 / 4.10 / 1.74 | +23.2% / +21.2% / -37.0% | 3.5 (2.10 / 1.69) | -62.4% / +38.7% | +0.5 (1.95 / 1.71) | +24.5% / -37.9% | 50.1% | Total 1.5 menos | +63.9% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.91 / 3.65 / 3.40 | -1.1% / +0.9% / -30.2% | 3.5 (2.15 / 1.65) | -54.8% / +29.9% | -0.5 (1.87 / 1.80) | -3.1% / -13.3% | 48.2% | Total 1.5 menos | +40.9% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.60 / 3.00 | -17.5% / +3.6% / -4.3% | 2.5 (1.57 / 2.30) | -9.4% / -2.6% | -0.5 (2.00 / 1.67) | -21.4% / +1.2% | 56.9% | Córners menos 9.5 | +55.2% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | pendiente | — | — | — | — | — | 51.3% | — | — | ⏳ Pendiente |
| 2026-12-20 | OFI Crete vs Kalamata | 1.71 / 3.60 / 4.40 | -32.2% / +15.3% / +24.9% | 2.5 (1.74 / 1.91) | -18.8% / +1.8% | -0.5 (1.67 / 2.00) | -34.0% / +20.8% | 47.9% | Total 1.5 menos | +90.3% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.09 / 9.50 / 18.00 | -35.3% / +114.9% / +225.6% | 3.5 (1.95 / 1.71) | +22.5% / -36.1% | -2.5 (1.87 / 1.74) | -14.9% / -5.2% | 52.3% | Visita | +225.6% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -29.3% / +60.6% / +125.6% | 3.5 (2.10 / 1.62) | +41.2% / -46.7% | -2.5 (2.20 / 1.54) | +10.8% / -23.6% | 46.9% | Visita | +125.6% | 🔴 Rojo |
| 2026-12-20 | Atalanta vs Napoli | 2.60 / 3.70 / 2.30 | +20.7% / +15.5% / -48.6% | 3.5 (2.10 / 1.67) | -81.5% / +52.0% | +0.5 (1.57 / 2.20) | +22.0% / -50.8% | 45.5% | Total 1.5 menos | +129.3% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.20 / 3.10 | -19.9% / +4.1% / -3.7% | 2.5 (1.91 / 1.80) | -13.5% / -1.5% | -0.5 (2.10 / 1.61) | -23.6% / +2.1% | 46.4% | Total 1.5 menos | +77.8% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.20 / 3.00 / 3.30 | -3.5% / -13.8% / -9.5% | 2.5 (2.25 / 1.59) | +29.1% / -32.3% | -0.5 (2.10 / 1.61) | -7.9% / -9.8% | 56.5% | Total 3.5 más | +36.1% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.00 / 3.05 / 3.80 | -1.6% / -8.8% / -20.5% | 2.5 (2.05 / 1.71) | -3.1% / -9.6% | -0.5 (1.91 / 1.74) | -6.1% / -11.5% | 45.1% | Total 1.5 menos | +41.2% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.20 / 3.25 / 3.00 | -17.1% / +3.5% / -8.5% | 2.5 (1.80 / 1.95) | -15.6% / +3.6% | -0.5 (2.10 / 1.61) | -20.9% / +0.1% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.05 / 3.80 / 3.00 | -39.9% / -16.5% / +46.2% | 3.5 (1.91 / 1.74) | +83.3% / -93.1% | -0.5 (1.95 / 1.69) | -42.8% / +19.5% | 66.3% | Total 3.5 más | +89.1% | 🟡 Amarillo |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.50 / 4.40 / 1.59 | +30.9% / +5.0% / -25.3% | 3.5 (1.87 / 1.80) | -19.8% / +2.8% | +0.5 (2.20 / 1.54) | +16.5% / -27.5% | 48.8% | Local | +30.9% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.44 / 4.80 / 5.50 | -27.6% / +30.1% / +25.3% | 3.5 (1.87 / 1.77) | -27.0% / +7.8% | -1.5 (2.05 / 1.62) | -19.4% / -1.4% | 55.8% | Doble X2 | +31.1% | 🟡 Amarillo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 14.00 | -36.7% / +129.8% / +163.9% | 4.5 (2.05 / 1.65) | -45.4% / +20.7% | -2.5 (1.80 / 1.83) | -28.2% / +10.2% | 51.0% | Doble X2 | +183.3% | 🟡 Amarillo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.55 / 3.70 / 2.40 | +9.7% / -6.0% / -24.2% | 3.5 (2.00 / 1.69) | +88.3% / -90.1% | +0.5 (1.51 / 2.25) | +3.5% / -28.9% | 69.6% | Total 3.5 más | +89.2% | 🟢 Verde |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.45 / 3.05 / 2.90 | +2.7% / -3.5% / -23.3% | 2.5 (2.10 / 1.61) | -0.7% / -15.3% | -0.5 (2.30 / 1.50) | -3.6% / -12.9% | 48.3% | Total 1.5 menos | +32.9% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 1.91 / 3.45 / 3.70 | +3.2% / -11.6% / -24.8% | 2.5 (1.87 / 1.77) | +12.5% / -29.6% | -0.5 (1.83 / 1.77) | -0.9% / -18.7% | 53.5% | Total 3.5 más | +38.0% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.35 / 3.20 / 2.95 | -5.4% / +10.7% / -25.8% | 2.5 (2.00 / 1.69) | -15.3% / -2.6% | -0.5 (2.20 / 1.54) | -11.4% / -8.0% | 43.4% | Total 1.5 menos | +96.6% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.37 / 5.25 / 6.50 | -31.8% / +37.4% / +56.6% | 3.5 (1.83 / 1.80) | +17.3% / -35.2% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Visita | +56.6% | 🔴 Rojo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.75 / 3.30 / 2.40 | +36.7% / -1.9% / -50.6% | 2.5 (1.83 / 1.83) | -13.5% / -3.2% | +0.5 (1.51 / 2.25) | +20.2% / -53.7% | 44.7% | Total 1.5 menos | +62.2% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 13 verdes, 38 amarillos, 12 rojos, 4 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +297.3%, Total 1.5 menos), Lecce–Internazionale (mejor EV +172.5%, Local), AFC Bournemouth–Coventry City (mejor EV +96.5%, Visita), Manchester City–Hull City (mejor EV +298.5%, Visita), Barcelona–Real Sociedad (mejor EV +157.8%, Visita), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Galatasaray–Alanyaspor (mejor EV +120.7%, Visita), Konyaspor–Eyupspor (mejor EV +61.1%, Visita), Deportivo–Real Madrid (mejor EV +193.7%, Local), Olympiacos–Panetolikos (mejor EV +225.6%, Visita), Panathinaikos–Iraklis (mejor EV +125.6%, Visita), Besiktas–Caykur Rizespor (mejor EV +56.6%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
