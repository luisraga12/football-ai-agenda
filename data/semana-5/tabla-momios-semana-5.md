# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-14.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.32 / 5.50 / 6.50 | -44.3% / +74.3% / +70.3% | 3.5 (1.67 / 2.15) | -82.5% / +92.5% | -1.5 (1.77 / 1.87) | -45.6% / +29.5% | 48.1% | Total 1.5 menos | +289.8% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 2.80 / 3.70 / 2.15 | +1.3% / -2.4% / -19.6% | 3.5 (1.87 / 1.87) | +25.2% / -38.2% | +0.5 (1.62 / 2.10) | +1.7% / -21.4% | 63.6% | Total 3.5 más | +27.7% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 7.50 / 5.50 / 1.28 | +140.4% / +40.9% / -45.9% | 3.5 (1.95 / 1.80) | +3.9% / -15.8% | +1.5 (1.95 / 1.71) | +12.6% / -27.4% | 57.9% | Local | +140.4% | 🟡 Amarillo |
| 2026-12-18 | Telstar vs Willem II | 1.69 / 4.10 / 4.00 | -40.9% / +30.8% / +32.4% | 2.5 (1.54 / 2.25) | -29.2% / +21.6% | -0.5 (1.65 / 2.05) | -42.4% / +33.2% | 46.5% | Total 1.5 menos | +132.9% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.1% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 5.75 / 4.60 / 1.45 | +105.5% / +30.2% / -47.7% | 3.5 (2.15 / 1.61) | -28.5% / +7.2% | +1.5 (1.61 / 2.10) | +2.8% / -24.5% | 55.7% | Local | +105.5% | 🟡 Amarillo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.53 / 4.10 / 5.25 | -24.5% / +24.8% / +5.4% | 2.5 (1.65 / 2.15) | -25.3% / +17.4% | -1.5 (2.35 / 1.49) | -16.0% / -4.4% | 42.8% | Total 1.5 menos | +118.3% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.37 / 5.00 / 7.50 | -35.2% / +38.9% / +87.0% | 3.5 (2.30 / 1.59) | -8.6% / -4.3% | -1.5 (1.91 / 1.74) | -29.9% / +10.2% | 57.4% | Visita | +87.0% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.95 / 3.80 / 3.60 | -5.0% / +13.9% / -23.2% | 2.5 (1.59 / 2.30) | -24.4% / +20.5% | -0.5 (1.83 / 1.83) | -10.8% / -5.9% | 45.8% | Total 1.5 menos | +74.9% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.70 / 4.30 | -4.5% / -1.1% / -13.0% | 2.5 (1.95 / 1.80) | +7.4% / -19.0% | -0.5 (1.71 / 1.95) | -9.1% / -8.3% | 49.5% | Más 2.5 | +7.4% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.91 / 3.80 / 3.70 | -31.1% / +26.0% / +13.8% | 2.5 (1.62 / 2.20) | -28.2% / +22.7% | -0.5 (1.80 / 1.83) | -35.0% / +17.2% | 45.3% | Total 1.5 menos | +149.3% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.24 / 7.00 / 9.50 | -55.2% / +102.8% / +230.4% | 3.5 (2.00 / 1.80) | -46.0% / +31.4% | -1.5 (1.62 / 2.10) | -54.2% / +50.8% | 54.2% | Visita | +230.4% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.00 / 15.00 | -30.1% / +106.7% / +158.0% | 4.5 (1.91 / 1.87) | +55.2% / -65.0% | -2.5 (1.74 / 1.91) | -2.5% / -16.0% | 53.1% | Visita | +158.0% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 2.85 / 3.60 / 2.30 | -7.1% / +6.3% / -12.9% | 2.5 (1.69 / 2.10) | -16.7% / +6.5% | +0.5 (1.59 / 2.15) | -1.3% / -18.6% | 47.6% | Total 1.5 menos | +63.6% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.53 / 4.60 / 5.25 | -25.7% / +31.2% / +19.6% | 3.5 (2.20 / 1.62) | -48.6% / +24.5% | -1.5 (2.20 / 1.57) | -18.8% / -0.9% | 51.4% | Empate | +31.2% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.10 / 3.35 / 3.55 | -28.5% / +30.4% / -4.0% | 2.5 (2.05 / 1.74) | -19.3% / +5.5% | -0.5 (2.00 / 1.69) | -31.9% / +11.5% | 39.6% | Total 1.5 menos | +152.4% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.43 / 5.00 / 5.00 | -21.6% / +29.4% / -2.7% | 3.5 (1.61 / 2.25) | -52.7% / +58.8% | -1.5 (1.95 / 1.71) | -15.0% / -3.2% | 48.6% | Total 1.5 menos | +112.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.61 / 4.30 / 4.30 | -18.4% / +8.7% / +2.8% | 3.5 (1.91 / 1.83) | +54.9% / -65.4% | -0.5 (1.57 / 2.20) | -20.2% / +8.2% | 65.9% | Más 3.5 | +54.9% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.91 / 3.65 / 3.30 | -35.7% / -1.8% / +30.1% | 3.5 (2.30 / 1.57) | -0.2% / -11.0% | -0.5 (1.87 / 1.77) | -37.0% / +17.3% | 57.1% | Visita | +30.1% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 2.15 / 3.90 / 2.70 | -17.4% / +8.1% / -8.6% | 3.5 (1.83 / 1.91) | -10.3% / -2.5% | -0.5 (2.10 / 1.62) | -19.3% / +0.1% | 60.4% | Empate | +8.1% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.80 / 3.80 / 3.65 | -14.8% / +5.1% / -8.8% | 3.5 (2.30 / 1.59) | -4.1% / -7.4% | -0.5 (1.74 / 1.91) | -17.6% / +0.5% | 57.9% | Córners más 9.5 | +12.0% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 3.95 / 1.56 | +65.8% / +10.5% / -37.1% | 2.5 (1.80 / 1.87) | -6.0% / -10.6% | +0.5 (2.25 / 1.51) | +34.0% / -38.8% | 48.5% | Local | +65.8% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | pendiente | — | — | — | — | — | 53.9% | — | — | ⏳ Pendiente |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.80 / 3.15 / 2.45 | -13.6% / +3.5% / -11.1% | 2.5 (2.15 / 1.59) | -8.6% / -8.7% | +0.5 (1.51 / 2.25) | -3.6% / -18.3% | 41.1% | Total 1.5 menos | +81.0% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.45 / 3.40 / 2.60 | +24.5% / -3.2% / -46.1% | 2.5 (1.74 / 2.05) | -12.3% / +1.7% | -0.5 (2.35 / 1.50) | +19.4% / -26.2% | 47.0% | Total 1.5 menos | +48.0% | 🟡 Amarillo |
| 2026-12-19 | AS Roma vs Juventus | 1.91 / 3.35 / 3.70 | +4.4% / -16.6% / -24.4% | 2.5 (1.69 / 2.10) | +9.1% / -25.6% | -0.5 (1.87 / 1.80) | +2.2% / -18.4% | 57.4% | Total 3.5 más | +49.9% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.77 / 3.60 / 3.95 | -28.2% / +25.0% / -2.5% | 2.5 (1.80 / 1.95) | -24.1% / +12.9% | -0.5 (1.74 / 1.91) | -29.3% / +13.4% | 43.1% | Total 1.5 menos | +121.2% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.75 / 3.90 / 1.80 | +22.9% / -1.4% / -24.5% | 3.5 (2.25 / 1.54) | +51.4% / -49.6% | +0.5 (1.91 / 1.71) | +10.8% / -28.1% | 61.8% | Más 3.5 | +51.4% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.95 / 3.70 / 2.10 | -10.9% / -14.7% / -1.8% | 3.5 (2.10 / 1.61) | +83.1% / -79.4% | +0.5 (1.65 / 2.00) | -12.4% / -6.5% | 64.1% | Más 3.5 | +83.1% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.45 / 3.55 / 2.55 | +19.7% / -0.0% / -41.4% | 2.5 (1.57 / 2.20) | -13.4% / -1.2% | -0.5 (2.30 / 1.49) | +12.4% / -23.9% | 52.8% | Local | +19.7% | 🟡 Amarillo |
| 2026-12-19 | Alverca vs Gil Vicente | 2.70 / 3.05 / 2.60 | +21.5% / -10.0% / -33.7% | 2.5 (2.05 / 1.67) | +8.4% / -21.5% | +0.5 (1.43 / 2.45) | +6.9% / -37.5% | 52.5% | Local | +21.5% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 1.77 / 3.55 / 4.20 | -27.3% / +23.8% / +1.0% | 2.5 (1.91 / 1.77) | -20.0% / +2.8% | -0.5 (1.71 / 1.91) | -29.6% / +12.5% | 42.7% | Total 1.5 menos | +128.8% | 🟢 Verde |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.22 / 6.50 / 9.50 | -28.5% / +50.1% / +74.7% | 3.5 (1.87 / 1.77) | +10.8% / -28.0% | -1.5 (1.57 / 2.15) | -20.5% / +6.2% | 52.9% | Visita | +74.7% | 🔴 Rojo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.56 / 4.10 / 5.25 | -9.3% / -4.4% / -3.6% | 2.5 (1.59 / 2.15) | +0.8% / -21.4% | -0.5 (1.51 / 2.25) | -11.8% / -6.2% | 51.0% | Total 3.5 más | +33.1% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.32 / 4.90 / 8.50 | -24.0% / +20.7% / +52.2% | 2.5 (1.71 / 1.95) | -7.3% / -10.4% | -1.5 (1.87 / 1.74) | -12.9% / -7.1% | 42.4% | Visita | +52.2% | 🔴 Rojo |
| 2026-12-20 | Arsenal vs Manchester United | 1.36 / 5.25 / 7.50 | -21.9% / +22.6% / +42.9% | 3.5 (2.15 / 1.69) | +48.9% / -48.1% | -1.5 (1.87 / 1.77) | -6.9% / -11.1% | 57.8% | Más 3.5 | +48.9% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.32 / 5.50 / 8.50 | -46.5% / +100.8% / +95.8% | 3.5 (2.35 / 1.59) | -95.9% / +56.1% | -1.5 (1.83 / 1.83) | -47.6% / +30.9% | 40.9% | Total 1.5 menos | +267.7% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.15 / 3.35 / 3.45 | +3.3% / -6.1% / -17.4% | 2.5 (2.05 / 1.74) | +17.2% / -25.4% | -0.5 (2.00 / 1.67) | -3.9% / -13.4% | 55.0% | Más 2.5 | +17.2% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.30 / 3.35 / 3.10 | -11.4% / -4.6% / +2.4% | 2.5 (2.00 / 1.77) | +17.5% / -27.0% | -0.5 (2.15 / 1.59) | -17.2% / -2.3% | 57.6% | Córners menos 9.5 | +59.6% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.65 / 4.50 | -6.8% / +0.8% / -11.2% | 2.5 (1.87 / 1.87) | -5.1% / -8.0% | -0.5 (1.69 / 2.00) | -11.0% / -5.3% | 45.7% | Total 1.5 menos | +28.2% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 3.95 / 3.60 / 1.91 | +19.5% / -11.6% / -13.7% | 2.5 (1.95 / 1.80) | +22.9% / -33.3% | +0.5 (1.83 / 1.83) | +0.5% / -17.2% | 54.4% | Total 3.5 más | +65.3% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 9.00 / 6.00 / 1.29 | +164.7% / +49.3% / -41.2% | 3.5 (1.91 / 1.87) | -36.8% / +25.1% | +1.5 (2.00 / 1.69) | +8.6% / -22.8% | 47.6% | Local | +164.7% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.40 / 3.20 / 3.00 | -33.5% / +0.7% / +22.5% | 2.5 (2.15 / 1.67) | -10.5% / -2.7% | -0.5 (2.25 / 1.54) | -37.7% / +11.4% | 36.2% | Total 1.5 menos | +99.3% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.65 / 4.00 / 4.90 | -28.0% / +21.6% / +26.6% | 2.5 (1.69 / 2.10) | -15.1% / +4.4% | -0.5 (1.59 / 2.15) | -30.5% / +20.9% | 50.6% | Total 1.5 menos | +52.1% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.50 / 4.10 / 1.80 | +19.8% / +21.2% / -34.8% | 3.5 (2.10 / 1.67) | -62.4% / +36.8% | +0.5 (1.91 / 1.74) | +21.8% / -37.0% | 50.1% | Total 1.5 menos | +96.7% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.95 / 3.60 / 3.35 | +1.2% / -0.5% / -31.2% | 3.5 (2.15 / 1.65) | -54.8% / +29.9% | -0.5 (1.87 / 1.77) | -3.1% / -14.8% | 48.2% | Total 1.5 menos | +69.2% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.10 / 3.60 / 3.00 | -17.5% / +3.6% / -4.3% | 2.5 (1.57 / 2.30) | -9.4% / -2.6% | -0.5 (2.05 / 1.67) | -19.4% / +1.2% | 56.9% | Empate | +3.6% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | pendiente | — | — | — | — | — | 51.3% | — | — | ⏳ Pendiente |
| 2026-12-20 | OFI Crete vs Kalamata | 1.71 / 3.60 / 4.40 | -30.6% / +15.2% / +21.1% | 2.5 (1.74 / 1.91) | -18.8% / +1.8% | -0.5 (1.67 / 2.00) | -32.5% / +19.0% | 47.9% | Total 1.5 menos | +64.4% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.09 / 9.50 / 18.00 | -34.7% / +111.4% / +221.7% | 3.5 (1.95 / 1.71) | +27.9% / -40.9% | -2.5 (1.87 / 1.74) | -12.2% / -7.7% | 51.8% | Visita | +221.7% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.15 / 7.50 / 13.00 | -29.0% / +58.9% / +124.7% | 3.5 (2.10 / 1.62) | +47.8% / -51.9% | -2.5 (2.20 / 1.54) | +13.5% / -25.4% | 46.5% | Visita | +124.7% | 🔴 Rojo |
| 2026-12-20 | Atalanta vs Napoli | 2.70 / 3.65 / 2.25 | +25.4% / +13.9% / -49.7% | 3.5 (2.20 / 1.65) | -80.6% / +50.0% | +0.5 (1.59 / 2.15) | +23.3% / -51.9% | 45.5% | Total 1.5 menos | +166.0% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.25 / 3.20 / 3.00 | -18.1% / +4.1% / -6.8% | 2.5 (1.91 / 1.80) | -13.5% / -1.5% | -0.5 (2.15 / 1.59) | -21.7% / +1.0% | 46.4% | Total 1.5 menos | +79.6% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.15 / 3.10 / 3.25 | -5.7% / -11.0% / -10.9% | 2.5 (2.25 / 1.61) | +29.1% / -31.5% | -0.5 (2.10 / 1.62) | -7.9% / -8.8% | 56.5% | Total 3.5 más | +34.7% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 1.95 / 3.10 / 3.90 | -4.0% / -7.3% / -18.4% | 2.5 (2.05 / 1.71) | -3.1% / -9.6% | -0.5 (1.91 / 1.77) | -6.1% / -10.1% | 45.1% | Total 1.5 menos | +43.6% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.20 / 3.25 / 3.00 | -11.5% / +3.8% / -16.5% | 2.5 (1.80 / 1.95) | -15.7% / +3.8% | -0.5 (2.15 / 1.61) | -13.5% / -4.0% | 48.1% | Total 1.5 menos | +79.4% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.10 / 3.70 / 2.95 | -38.5% / -18.7% / +43.7% | 3.5 (2.00 / 1.67) | +92.0% / -93.4% | -0.5 (2.00 / 1.65) | -41.4% / +16.3% | 66.3% | Más 3.5 | +92.0% | 🟢 Verde |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.50 / 4.40 / 1.59 | +30.9% / +5.0% / -25.3% | 3.5 (1.87 / 1.80) | -19.8% / +2.8% | +0.5 (2.20 / 1.54) | +16.5% / -27.5% | 48.8% | Local | +30.9% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.44 / 4.80 / 5.50 | -27.6% / +30.1% / +25.3% | 3.5 (1.87 / 1.77) | -27.0% / +7.8% | -1.5 (2.05 / 1.62) | -19.4% / -1.4% | 55.8% | Empate | +30.1% | 🟡 Amarillo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.50 / 14.00 | -36.7% / +129.8% / +163.9% | 4.5 (2.05 / 1.65) | -45.4% / +20.7% | -2.5 (1.80 / 1.83) | -28.2% / +10.2% | 51.0% | Visita | +163.9% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.55 / 3.70 / 2.40 | +9.7% / -6.0% / -24.2% | 3.5 (2.00 / 1.69) | +88.3% / -90.1% | +0.5 (1.51 / 2.25) | +3.5% / -28.9% | 69.6% | Más 3.5 | +88.3% | 🟢 Verde |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.40 / 3.05 / 3.00 | +0.5% / -4.0% / -20.1% | 2.5 (2.10 / 1.61) | +0.2% / -16.0% | -0.5 (2.25 / 1.51) | -5.8% / -12.1% | 48.7% | Total 1.5 menos | +33.3% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 1.95 / 3.35 / 3.70 | +5.6% / -14.4% / -24.6% | 2.5 (1.87 / 1.77) | +13.4% / -30.4% | -0.5 (1.87 / 1.74) | +1.1% / -20.0% | 54.0% | Total 3.5 más | +43.4% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.60 / 3.10 / 2.70 | +4.7% / +6.6% / -31.6% | 2.5 (2.00 / 1.67) | -14.8% / -4.3% | -0.5 (2.40 / 1.45) | -3.3% / -13.1% | 43.7% | Total 1.5 menos | +90.8% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.37 / 5.25 / 6.50 | -31.8% / +37.4% / +56.6% | 3.5 (1.83 / 1.80) | +17.3% / -35.2% | -1.5 (1.91 / 1.74) | -23.2% / +4.0% | 62.4% | Visita | +56.6% | 🔴 Rojo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.75 / 3.30 / 2.40 | +36.7% / -1.9% / -50.6% | 2.5 (1.83 / 1.83) | -13.5% / -3.2% | +0.5 (1.51 / 2.25) | +20.2% / -53.7% | 44.7% | Total 1.5 menos | +62.4% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 48.5% | — | — | ⏳ Pendiente |

**Resumen:** 12 verdes, 39 amarillos, 12 rojos, 4 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +289.8%, Total 1.5 menos), AFC Bournemouth–Coventry City (mejor EV +87.0%, Visita), Manchester City–Hull City (mejor EV +230.4%, Visita), Barcelona–Real Sociedad (mejor EV +158.0%, Visita), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +112.8%, Total 1.5 menos), Galatasaray–Alanyaspor (mejor EV +74.7%, Visita), Konyaspor–Eyupspor (mejor EV +52.2%, Visita), Deportivo–Real Madrid (mejor EV +164.7%, Local), Olympiacos–Panetolikos (mejor EV +221.7%, Visita), Panathinaikos–Iraklis (mejor EV +124.7%, Visita), PSV Eindhoven–PEC Zwolle (mejor EV +163.9%, Visita), Besiktas–Caykur Rizespor (mejor EV +56.6%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
