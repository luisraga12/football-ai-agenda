# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-16.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.30 / 5.75 / 7.00 | -45.1% / +82.2% / +83.4% | 3.5 (1.65 / 2.20) | -82.8% / +96.9% | -1.5 (1.74 / 1.95) | -46.5% / +35.2% | 48.1% | Total 1.5 menos | +374.9% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 2.85 / 3.75 / 2.15 | +3.1% / -1.0% / -19.6% | 3.5 (1.87 / 1.91) | +25.2% / -36.9% | +0.5 (1.65 / 2.10) | +3.0% / -21.4% | 63.6% | Total 3.5 más | +25.6% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 8.50 / 5.75 / 1.27 | +172.5% / +47.3% / -46.2% | 3.5 (2.00 / 1.80) | +6.4% / -15.8% | +1.5 (2.00 / 1.71) | +15.3% / -27.4% | 57.9% | Local | +172.5% | 🔴 Rojo |
| 2026-12-18 | Telstar vs Willem II | 1.71 / 4.10 / 4.10 | -40.0% / +30.8% / +35.7% | 2.5 (1.56 / 2.30) | -28.5% / +24.3% | -0.5 (1.65 / 2.05) | -42.4% / +33.2% | 46.5% | Total 1.5 menos | +132.9% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.1% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 6.00 / 4.60 / 1.45 | +114.4% / +30.2% / -47.7% | 3.5 (2.25 / 1.59) | -25.2% / +6.0% | +1.5 (1.62 / 2.10) | +4.1% / -24.5% | 55.7% | Local | +114.4% | 🟡 Amarillo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.53 / 4.10 / 5.25 | -24.5% / +24.8% / +5.4% | 2.5 (1.65 / 2.15) | -25.3% / +17.4% | -1.5 (2.35 / 1.49) | -16.0% / -4.4% | 42.8% | Total 1.5 menos | +121.3% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.37 / 5.00 / 7.50 | -34.5% / +38.1% / +84.2% | 3.5 (2.30 / 1.59) | -6.4% / -5.8% | -1.5 (1.91 / 1.74) | -28.9% / +9.3% | 57.4% | Visita | +84.2% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.80 / 3.60 | -4.1% / +13.0% / -23.8% | 2.5 (1.59 / 2.30) | -23.9% / +19.8% | -0.5 (1.83 / 1.80) | -10.0% / -8.4% | 45.8% | Total 1.5 menos | +90.8% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.70 / 4.30 | -3.8% / -2.0% / -13.8% | 2.5 (1.95 / 1.80) | +8.2% / -19.8% | -0.5 (1.71 / 1.95) | -8.3% / -9.2% | 49.5% | Más 2.5 | +8.2% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.91 / 3.80 / 3.70 | -25.6% / +22.7% / +6.4% | 2.5 (1.62 / 2.20) | -25.1% / +18.6% | -0.5 (1.80 / 1.87) | -29.9% / +14.1% | 47.4% | Total 1.5 menos | +91.1% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.24 / 7.00 / 9.50 | -59.6% / +92.3% / +278.5% | 3.5 (2.00 / 1.77) | -39.8% / +23.6% | -1.5 (1.61 / 2.10) | -57.4% / +54.3% | 52.7% | Visita | +278.5% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.00 / 15.00 | -30.1% / +106.4% / +157.8% | 4.5 (1.91 / 1.87) | +57.9% / -67.7% | -2.5 (1.74 / 1.91) | -2.1% / -16.5% | 53.4% | Visita | +157.8% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 3.00 / 3.55 / 2.25 | -2.3% / +4.1% / -14.3% | 2.5 (1.71 / 2.05) | -14.7% / +2.9% | +0.5 (1.61 / 2.10) | -0.6% / -20.0% | 47.9% | Total 1.5 menos | +49.9% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.53 / 4.70 / 5.25 | -25.5% / +33.4% / +19.6% | 3.5 (2.15 / 1.69) | -47.2% / +27.5% | -1.5 (2.25 / 1.54) | -16.5% / -3.1% | 51.8% | Empate | +33.4% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.10 / 3.35 / 3.55 | -22.6% / +24.3% / -7.6% | 2.5 (2.10 / 1.71) | -15.3% / +2.3% | -0.5 (2.00 / 1.67) | -26.2% / +5.2% | 41.1% | Total 1.5 menos | +130.7% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.43 / 5.00 / 5.00 | -21.6% / +29.4% / -2.7% | 4.5 (2.30 / 1.57) | -67.2% / +34.7% | -1.5 (2.00 / 1.69) | -13.0% / -4.6% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.61 / 4.30 / 4.30 | -18.4% / +8.7% / +2.8% | 3.5 (1.87 / 1.87) | +51.7% / -64.7% | -0.5 (1.56 / 2.20) | -21.0% / +8.2% | 65.9% | Total 3.5 más | +54.1% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.87 / 3.75 / 3.50 | -37.0% / +0.9% / +37.9% | 3.5 (2.30 / 1.59) | -0.2% / -10.1% | -0.5 (1.80 / 1.87) | -39.4% / +24.0% | 57.1% | Visita | +37.9% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 2.15 / 3.90 / 2.70 | -17.4% / +8.1% / -8.6% | 3.5 (1.83 / 1.91) | -10.3% / -2.5% | -0.5 (2.05 / 1.65) | -21.2% / +1.3% | 60.4% | Córners más 9.5 | +19.9% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.77 / 3.85 / 3.75 | -16.2% / +6.5% / -6.3% | 3.5 (2.25 / 1.61) | -6.2% / -6.4% | -0.5 (1.71 / 1.95) | -18.8% / +2.8% | 57.9% | Córners más 9.5 | +19.3% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 3.95 / 1.56 | +65.8% / +10.5% / -37.1% | 2.5 (1.80 / 1.87) | -6.0% / -10.6% | +0.5 (2.25 / 1.51) | +34.0% / -38.8% | 48.5% | Local | +65.8% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | pendiente | — | — | — | — | — | 53.9% | — | — | ⏳ Pendiente |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.80 / 3.15 / 2.45 | -13.6% / +3.5% / -11.1% | 2.5 (2.15 / 1.59) | -8.6% / -8.7% | +0.5 (1.51 / 2.25) | -3.6% / -18.3% | 41.1% | Total 1.5 menos | +87.5% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.50 / 3.40 / 2.50 | +27.0% / -3.2% / -48.2% | 2.5 (1.74 / 2.05) | -12.3% / +1.7% | +0.5 (1.48 / 2.40) | +17.0% / -50.3% | 47.0% | Córners más 9.5 | +66.4% | 🟢 Verde |
| 2026-12-19 | AS Roma vs Juventus | 1.87 / 3.40 / 3.75 | +2.2% / -15.4% / -23.4% | 2.5 (1.69 / 2.10) | +9.1% / -25.6% | -0.5 (1.83 / 1.83) | +0.3% / -16.9% | 57.4% | Total 3.5 más | +51.9% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.77 / 3.60 / 3.95 | -28.2% / +25.0% / -2.5% | 2.5 (1.80 / 1.95) | -24.1% / +12.9% | -0.5 (1.74 / 1.91) | -29.3% / +13.4% | 43.1% | Total 1.5 menos | +117.9% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.75 / 3.90 / 1.80 | +22.9% / -1.4% / -24.5% | 3.5 (2.25 / 1.54) | +51.4% / -49.6% | +0.5 (1.91 / 1.71) | +10.8% / -28.1% | 61.8% | Total 3.5 más | +54.8% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.95 / 3.70 / 2.10 | -10.9% / -14.7% / -1.8% | 3.5 (2.10 / 1.61) | +83.1% / -79.4% | +0.5 (1.65 / 2.00) | -12.4% / -6.5% | 64.1% | Total 3.5 más | +84.4% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.50 / 3.55 / 2.50 | +22.2% / -0.0% / -42.6% | 2.5 (1.57 / 2.20) | -13.4% / -1.2% | -0.5 (2.35 / 1.48) | +14.8% / -24.5% | 52.8% | Local | +22.2% | 🟡 Amarillo |
| 2026-12-19 | Alverca vs Gil Vicente | 2.70 / 3.05 / 2.60 | +21.6% / -9.6% / -34.1% | 2.5 (2.05 / 1.67) | +7.3% / -20.6% | +0.5 (1.43 / 2.45) | +7.1% / -37.9% | 52.0% | Local | +21.6% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.77 / 3.55 / 4.20 | -27.4% / +24.5% / +0.4% | 2.5 (1.91 / 1.77) | -20.4% / +3.1% | -0.5 (1.71 / 1.91) | -29.6% / +12.6% | 42.5% | Total 1.5 menos | +129.0% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.19 / 7.00 / 10.50 | -30.3% / +61.6% / +93.1% | 3.5 (1.87 / 1.80) | +10.8% / -26.7% | -1.5 (1.51 / 2.25) | -23.4% / +11.1% | 52.9% | Visita | +93.1% | 🔴 Rojo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.56 / 4.10 / 5.25 | -9.3% / -4.4% / -3.6% | 2.5 (1.59 / 2.15) | +0.8% / -21.4% | -0.5 (1.51 / 2.25) | -11.8% / -6.2% | 51.0% | Total 3.5 más | +33.4% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.32 / 4.90 / 8.50 | -24.0% / +20.7% / +52.2% | 2.5 (1.71 / 1.95) | -7.3% / -10.4% | -1.5 (1.87 / 1.74) | -12.9% / -7.1% | 42.4% | Visita | +52.2% | 🔴 Rojo |
| 2026-12-20 | Arsenal vs Manchester United | 1.35 / 5.25 / 7.50 | -21.7% / +21.6% / +41.6% | 3.5 (2.10 / 1.69) | +48.4% / -50.5% | -1.5 (1.87 / 1.80) | -5.8% / -10.7% | 57.7% | Más 3.5 | +48.4% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.32 / 5.50 / 8.50 | -46.1% / +99.8% / +94.5% | 3.5 (2.35 / 1.59) | -95.8% / +56.0% | -1.5 (1.83 / 1.83) | -47.3% / +30.6% | 41.0% | Total 1.5 menos | +215.0% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.35 / 3.45 | +4.4% / -6.8% / -18.6% | 2.5 (2.05 / 1.74) | +17.9% / -26.0% | -0.5 (2.00 / 1.67) | -2.9% / -14.3% | 55.0% | Más 2.5 | +17.9% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.30 / 3.35 / 3.10 | -10.4% / -4.6% / +1.0% | 2.5 (1.95 / 1.80) | +15.0% / -26.0% | -0.5 (2.15 / 1.59) | -16.3% / -3.0% | 57.8% | Córners menos 9.5 | +62.3% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.65 / 4.50 | -6.5% / +0.1% / -11.3% | 2.5 (1.87 / 1.87) | -4.2% / -8.8% | -0.5 (1.69 / 2.00) | -10.7% / -5.7% | 46.0% | Total 1.5 menos | +23.9% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 3.95 / 3.60 / 1.91 | +30.3% / -4.9% / -22.5% | 2.5 (1.95 / 1.80) | +20.8% / -31.4% | +0.5 (1.83 / 1.83) | +8.9% / -25.5% | 57.4% | Total 3.5 más | +53.2% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 9.00 / 6.00 / 1.29 | +164.3% / +48.2% / -41.0% | 3.5 (1.91 / 1.87) | -33.6% / +22.0% | +1.5 (2.00 / 1.69) | +8.2% / -22.4% | 47.9% | Local | +164.3% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.40 / 3.15 / 3.10 | -33.5% / -1.9% / +27.5% | 2.5 (2.15 / 1.67) | -10.0% / -3.1% | -0.5 (2.25 / 1.54) | -37.7% / +11.4% | 36.2% | Total 1.5 menos | +97.3% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.59 / 4.20 / 5.25 | -30.4% / +27.1% / +36.0% | 2.5 (1.67 / 2.15) | -15.4% / +5.9% | -0.5 (1.53 / 2.30) | -33.1% / +29.2% | 51.0% | Total 1.5 menos | +44.8% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.60 / 4.10 / 1.74 | +23.2% / +21.2% / -37.0% | 3.5 (2.10 / 1.67) | -62.4% / +36.8% | +0.5 (1.95 / 1.71) | +24.5% / -37.9% | 50.1% | Total 1.5 menos | +96.8% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.91 / 3.65 / 3.40 | -1.1% / +0.9% / -30.2% | 3.5 (2.15 / 1.65) | -54.8% / +29.9% | -0.5 (1.87 / 1.80) | -3.1% / -13.3% | 48.2% | Total 1.5 menos | +42.5% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.60 / 3.00 | -17.5% / +3.6% / -4.3% | 2.5 (1.57 / 2.30) | -9.4% / -2.6% | -0.5 (2.00 / 1.67) | -21.4% / +1.2% | 56.9% | Empate | +3.6% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | pendiente | — | — | — | — | — | 51.3% | — | — | ⏳ Pendiente |
| 2026-12-20 | OFI Crete vs Kalamata | 1.71 / 3.60 / 4.40 | -30.6% / +15.2% / +21.1% | 2.5 (1.74 / 1.91) | -18.8% / +1.8% | -0.5 (1.67 / 2.00) | -32.5% / +19.0% | 47.9% | Total 1.5 menos | +72.6% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.09 / 9.50 / 18.00 | -34.7% / +111.4% / +221.7% | 3.5 (1.95 / 1.71) | +27.9% / -40.9% | -2.5 (1.87 / 1.74) | -12.2% / -7.7% | 51.8% | Visita | +221.7% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -29.0% / +58.9% / +124.7% | 3.5 (2.10 / 1.62) | +47.8% / -51.9% | -2.5 (2.20 / 1.54) | +13.5% / -25.4% | 46.5% | Visita | +124.7% | 🔴 Rojo |
| 2026-12-20 | Atalanta vs Napoli | 2.60 / 3.70 / 2.30 | +20.7% / +15.5% / -48.6% | 3.5 (2.15 / 1.67) | -81.1% / +52.0% | +0.5 (1.57 / 2.20) | +22.0% / -50.8% | 45.5% | Total 1.5 menos | +168.2% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.20 / 3.10 | -19.9% / +4.1% / -3.7% | 2.5 (1.91 / 1.80) | -13.5% / -1.5% | -0.5 (2.10 / 1.61) | -23.6% / +2.1% | 46.4% | Total 1.5 menos | +77.8% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.15 / 3.10 / 3.25 | -5.7% / -11.0% / -10.9% | 2.5 (2.25 / 1.61) | +29.1% / -31.5% | -0.5 (2.10 / 1.62) | -7.9% / -8.8% | 56.5% | Total 3.5 más | +35.7% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 1.95 / 3.10 / 3.90 | -4.0% / -7.3% / -18.4% | 2.5 (2.05 / 1.71) | -3.1% / -9.6% | -0.5 (1.91 / 1.74) | -6.1% / -11.5% | 45.1% | Total 1.5 menos | +41.3% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.20 / 3.25 / 3.00 | -17.1% / +3.5% / -8.5% | 2.5 (1.80 / 1.95) | -15.6% / +3.6% | -0.5 (2.10 / 1.61) | -20.9% / +0.1% | 48.0% | Total 1.5 menos | +57.1% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.10 / 3.70 / 2.95 | -38.5% / -18.7% / +43.7% | 3.5 (2.00 / 1.67) | +92.0% / -93.4% | -0.5 (2.00 / 1.65) | -41.4% / +16.3% | 66.3% | Total 3.5 más | +97.8% | 🟢 Verde |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.50 / 4.40 / 1.59 | +30.9% / +5.0% / -25.3% | 3.5 (1.87 / 1.80) | -19.8% / +2.8% | +0.5 (2.20 / 1.54) | +16.5% / -27.5% | 48.8% | Local | +30.9% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.44 / 4.80 / 5.50 | -27.6% / +30.1% / +25.3% | 3.5 (1.87 / 1.77) | -27.0% / +7.8% | -1.5 (2.05 / 1.62) | -19.4% / -1.4% | 55.8% | Empate | +30.1% | 🟡 Amarillo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 14.00 | -36.7% / +129.8% / +163.9% | 4.5 (2.05 / 1.65) | -45.4% / +20.7% | -2.5 (1.80 / 1.83) | -28.2% / +10.2% | 51.0% | Visita | +163.9% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.60 / 3.70 / 2.35 | +11.8% / -6.0% / -25.8% | 3.5 (2.00 / 1.69) | +88.3% / -90.1% | +0.5 (1.54 / 2.20) | +5.4% / -30.5% | 69.6% | Total 3.5 más | +90.6% | 🟢 Verde |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.45 / 3.05 / 2.90 | +2.7% / -3.5% / -23.3% | 2.5 (2.10 / 1.61) | -0.7% / -15.3% | -0.5 (2.30 / 1.50) | -3.6% / -12.9% | 48.3% | Total 1.5 menos | +33.0% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 1.95 / 3.35 / 3.70 | +5.5% / -14.1% / -24.8% | 2.5 (1.87 / 1.77) | +12.5% / -29.6% | -0.5 (1.87 / 1.74) | +1.0% / -20.0% | 53.5% | Total 3.5 más | +35.2% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.35 / 3.20 / 2.95 | -5.4% / +10.7% / -25.8% | 2.5 (2.00 / 1.67) | -15.3% / -3.9% | -0.5 (2.20 / 1.54) | -11.4% / -8.0% | 43.4% | Total 1.5 menos | +96.4% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.37 / 5.25 / 6.50 | -31.8% / +37.4% / +56.6% | 3.5 (1.83 / 1.80) | +17.3% / -35.2% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Visita | +56.6% | 🔴 Rojo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.75 / 3.30 / 2.40 | +36.7% / -1.9% / -50.6% | 2.5 (1.83 / 1.83) | -13.5% / -3.2% | +0.5 (1.51 / 2.25) | +20.2% / -53.7% | 44.7% | Total 1.5 menos | +62.2% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 13 verdes, 37 amarillos, 13 rojos, 4 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +374.9%, Total 1.5 menos), Lecce–Internazionale (mejor EV +172.5%, Local), AFC Bournemouth–Coventry City (mejor EV +84.2%, Visita), Manchester City–Hull City (mejor EV +278.5%, Visita), Barcelona–Real Sociedad (mejor EV +157.8%, Visita), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Galatasaray–Alanyaspor (mejor EV +93.1%, Visita), Konyaspor–Eyupspor (mejor EV +52.2%, Visita), Deportivo–Real Madrid (mejor EV +164.3%, Local), Olympiacos–Panetolikos (mejor EV +221.7%, Visita), Panathinaikos–Iraklis (mejor EV +124.7%, Visita), PSV Eindhoven–PEC Zwolle (mejor EV +163.9%, Visita), Besiktas–Caykur Rizespor (mejor EV +56.6%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
