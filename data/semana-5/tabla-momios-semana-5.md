# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-14.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | Bayern Munich vs Werder Bremen | 1.34 / 5.25 / 6.00 | -43.6% / +66.3% / +57.2% | 3.5 (1.65 / 2.20) | -82.8% / +96.9% | -1.5 (1.80 / 1.83) | -44.6% / +26.9% | 48.1% | Total 1.5 menos | +299.3% | 🔴 Rojo |
| 2026-12-18 | Frosinone vs Lazio | 2.80 / 3.70 / 2.15 | +0.2% / -2.9% / -18.4% | 3.5 (1.87 / 1.87) | +26.8% / -39.8% | +0.5 (1.65 / 2.05) | +2.1% / -22.2% | 63.6% | Total 3.5 más | +30.9% | 🟡 Amarillo |
| 2026-12-18 | Lecce vs Internazionale | 7.50 / 5.50 / 1.28 | +138.6% / +39.8% / -45.3% | 3.5 (1.95 / 1.80) | +6.2% / -17.9% | +1.5 (1.95 / 1.74) | +11.7% / -25.5% | 57.8% | Local | +138.6% | 🟡 Amarillo |
| 2026-12-18 | Telstar vs Willem II | 1.69 / 4.10 / 4.00 | -40.9% / +30.8% / +32.4% | 3.5 (2.30 / 1.51) | -80.2% / +38.3% | -0.5 (1.65 / 2.05) | -42.4% / +33.2% | 46.5% | Total 1.5 menos | +142.6% | 🟡 Amarillo |
| 2026-12-18 | Amed SFK vs Goztepe | pendiente | — | — | — | — | — | 54.3% | — | — | ⏳ Pendiente |
| 2026-12-18 | Kasimpasa vs Fenerbahce | 5.50 / 4.50 / 1.48 | +100.5% / +28.0% / -48.2% | 3.5 (2.20 / 1.56) | -26.4% / +3.5% | +1.5 (1.54 / 2.20) | -0.0% / -22.8% | 56.1% | Local | +100.5% | 🟡 Amarillo |
| 2026-12-18 | Vancouver Whitecaps vs New England Revolution | 1.53 / 4.00 / 5.25 | -24.5% / +21.8% / +5.4% | 2.5 (1.67 / 2.10) | -24.4% / +14.7% | -1.5 (2.35 / 1.50) | -16.0% / -3.6% | 42.8% | Total 1.5 menos | +119.0% | 🟡 Amarillo |
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.38 / 4.90 / 7.50 | -34.5% / +36.1% / +87.0% | 3.5 (2.30 / 1.59) | -8.6% / -4.3% | -1.5 (1.95 / 1.74) | -28.3% / +10.2% | 57.4% | Visita | +87.0% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 1.91 / 3.90 / 3.60 | -7.1% / +16.9% / -23.2% | 3.5 (2.40 / 1.54) | -72.8% / +36.6% | -0.5 (1.80 / 1.83) | -12.4% / -5.9% | 45.8% | Total 1.5 menos | +115.8% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.80 / 3.70 / 4.20 | -4.5% / -1.1% / -15.0% | 2.5 (1.95 / 1.83) | +7.4% / -17.5% | -0.5 (1.74 / 1.91) | -7.7% / -10.3% | 49.5% | Más 2.5 | +7.4% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.91 / 3.85 / 3.65 | -31.1% / +27.6% / +12.2% | 2.5 (1.62 / 2.25) | -28.2% / +25.5% | -0.5 (1.83 / 1.83) | -33.8% / +17.2% | 45.3% | Total 1.5 menos | +151.8% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.19 / 7.50 / 12.00 | -56.9% / +117.3% / +317.4% | 3.5 (2.00 / 1.80) | -46.0% / +31.4% | -1.5 (1.54 / 2.25) | -56.5% / +61.5% | 54.2% | Visita | +317.4% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.12 / 10.00 / 15.00 | -30.1% / +106.7% / +158.0% | 4.5 (1.95 / 1.80) | +58.7% / -66.3% | -2.5 (1.77 / 1.91) | -0.9% / -16.0% | 53.1% | Visita | +158.0% | 🔴 Rojo |
| 2026-12-19 | Osasuna vs Villarreal | 2.75 / 3.65 / 2.40 | -10.3% / +7.8% / -9.1% | 2.5 (1.69 / 2.10) | -16.7% / +6.5% | +0.5 (1.56 / 2.25) | -3.3% / -14.8% | 47.6% | Total 1.5 menos | +65.7% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.53 / 4.60 / 5.25 | -25.7% / +31.2% / +19.6% | 3.5 (2.25 / 1.61) | -47.4% / +23.1% | -1.5 (2.25 / 1.54) | -17.0% / -2.8% | 51.4% | Total 1.5 menos | +51.1% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.15 / 3.30 / 3.40 | -26.8% / +28.4% / -8.0% | 2.5 (2.05 / 1.74) | -19.3% / +5.5% | -0.5 (2.05 / 1.65) | -30.2% / +8.5% | 39.6% | Total 1.5 menos | +154.4% | 🟢 Verde |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.47 / 4.80 / 4.90 | -19.9% / +24.2% / -4.6% | 3.5 (1.65 / 2.15) | -51.6% / +51.7% | -1.5 (2.05 / 1.65) | -10.8% / -7.1% | 48.6% | Total 1.5 menos | +94.8% | 🔴 Rojo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.59 / 4.30 / 4.30 | -19.3% / +8.7% / +2.8% | 3.5 (1.87 / 1.87) | +51.7% / -64.7% | -0.5 (1.56 / 2.20) | -21.0% / +8.2% | 65.9% | Total 3.5 más | +51.8% | 🟡 Amarillo |
| 2026-12-19 | Mainz vs FC Cologne | 1.83 / 3.75 / 3.60 | -38.3% / +0.9% / +41.9% | 3.5 (2.30 / 1.57) | -0.2% / -11.0% | -0.5 (1.80 / 1.87) | -39.4% / +24.0% | 57.1% | Visita | +41.9% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 2.10 / 3.85 / 2.75 | -19.3% / +6.7% / -6.9% | 3.5 (1.87 / 1.87) | -8.5% / -4.5% | -0.5 (2.10 / 1.62) | -19.3% / +0.1% | 60.4% | Empate | +6.7% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.80 / 3.80 / 3.65 | -14.8% / +5.1% / -8.8% | 3.5 (2.30 / 1.57) | -4.1% / -8.4% | -0.5 (1.77 / 1.91) | -16.2% / +0.5% | 57.9% | Empate | +5.1% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 4.00 / 1.56 | +66.1% / +11.6% / -37.0% | 2.5 (1.80 / 1.87) | -5.4% / -11.3% | +0.5 (2.30 / 1.50) | +36.9% / -39.3% | 48.9% | Local | +66.1% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | pendiente | — | — | — | — | — | 55.3% | — | — | ⏳ Pendiente |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.80 / 3.15 / 2.45 | -13.5% / +3.1% / -10.9% | 2.5 (2.15 / 1.59) | -8.2% / -9.0% | +0.5 (1.49 / 2.30) | -5.3% / -16.3% | 41.2% | Total 1.5 menos | +78.9% | 🟢 Verde |
| 2026-12-19 | AC Milan vs Como | 2.40 / 3.35 / 2.60 | +21.4% / -4.3% / -45.7% | 2.5 (1.71 / 2.05) | -13.7% / +1.8% | -0.5 (2.40 / 1.49) | +21.4% / -26.5% | 47.2% | Total 1.5 menos | +48.6% | 🟡 Amarillo |
| 2026-12-19 | AS Roma vs Juventus | 2.00 / 3.25 / 3.55 | -2.7% / -10.9% / -15.0% | 2.5 (1.69 / 2.10) | +1.3% / -15.9% | -0.5 (1.91 / 1.74) | -7.1% / -10.6% | 57.1% | Total 3.5 más | +8.1% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.77 / 3.60 / 4.10 | -28.5% / +24.9% / +2.1% | 2.5 (1.80 / 1.95) | -24.0% / +12.8% | -0.5 (1.71 / 1.95) | -30.7% / +16.4% | 43.2% | Total 1.5 menos | +148.6% | 🟢 Verde |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.70 / 3.95 / 1.80 | +21.2% / -0.2% / -24.5% | 3.5 (2.20 / 1.59) | +48.1% / -48.1% | +0.5 (1.91 / 1.71) | +10.8% / -28.1% | 61.8% | Más 3.5 | +48.1% | 🟢 Verde |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.95 / 3.70 / 2.10 | -10.9% / -14.7% / -1.8% | 3.5 (2.10 / 1.62) | +83.1% / -79.2% | +0.5 (1.65 / 2.00) | -12.4% / -6.5% | 64.1% | Más 3.5 | +83.1% | 🟢 Verde |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.45 / 3.55 / 2.55 | +19.7% / -0.0% / -41.4% | 2.5 (1.57 / 2.20) | -13.4% / -1.2% | -0.5 (2.30 / 1.49) | +12.4% / -23.9% | 52.8% | Local | +19.7% | 🟡 Amarillo |
| 2026-12-19 | Alverca vs Gil Vicente | pendiente | — | — | — | — | — | 52.5% | — | — | ⏳ Pendiente |
| 2026-12-19 | Arouca vs Casa Pia | pendiente | — | — | — | — | — | 42.7% | — | — | ⏳ Pendiente |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.21 / 6.50 / 9.50 | -28.5% / +47.8% / +72.6% | 3.5 (1.87 / 1.77) | +16.5% / -33.3% | -1.5 (1.57 / 2.15) | -18.8% / +4.0% | 52.6% | Visita | +72.6% | 🔴 Rojo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.56 / 4.10 / 5.25 | -8.4% / -5.9% / -4.7% | 2.5 (1.59 / 2.15) | +2.1% / -23.2% | -0.5 (1.51 / 2.25) | -10.9% / -7.5% | 50.8% | Total 3.5 más | +38.9% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.31 / 4.90 / 9.00 | -23.8% / +18.5% / +60.1% | 2.5 (1.71 / 1.95) | -5.5% / -12.3% | -1.5 (1.87 / 1.74) | -11.0% / -8.8% | 42.3% | Visita | +60.1% | 🔴 Rojo |
| 2026-12-20 | Arsenal vs Manchester United | 1.36 / 5.25 / 7.50 | -21.9% / +22.6% / +42.9% | 3.5 (2.15 / 1.67) | +48.9% / -48.8% | -1.5 (1.87 / 1.77) | -6.9% / -11.1% | 57.8% | Total 3.5 más | +50.4% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.32 / 5.50 / 8.50 | -46.5% / +100.8% / +95.8% | 3.5 (2.35 / 1.57) | -95.9% / +54.4% | -1.5 (1.83 / 1.83) | -47.6% / +30.9% | 40.9% | Total 1.5 menos | +269.0% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.10 / 3.35 / 3.55 | +0.9% / -6.1% / -15.0% | 2.5 (2.00 / 1.80) | +14.3% / -22.9% | -0.5 (2.00 / 1.69) | -3.9% / -12.2% | 55.0% | Más 2.5 | +14.3% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.30 / 3.35 / 3.10 | -11.4% / -4.6% / +2.4% | 2.5 (1.95 / 1.80) | +14.7% / -25.7% | -0.5 (2.15 / 1.61) | -17.2% / -1.2% | 57.6% | Córners menos 9.5 | +59.6% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.77 / 3.65 / 4.60 | -6.8% / +0.8% / -9.3% | 2.5 (1.87 / 1.87) | -5.1% / -8.0% | -0.5 (1.69 / 2.00) | -11.0% / -5.3% | 45.7% | Total 1.5 menos | +28.6% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 4.10 / 3.50 / 1.91 | +24.0% / -14.0% / -13.7% | 2.5 (1.91 / 1.83) | +20.2% / -32.1% | +0.5 (1.83 / 1.83) | +0.5% / -17.2% | 54.4% | Total 3.5 más | +65.4% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 9.00 / 6.00 / 1.28 | +164.7% / +49.3% / -41.6% | 3.5 (1.91 / 1.87) | -36.8% / +25.1% | +1.5 (2.00 / 1.69) | +8.6% / -22.8% | 47.6% | Local | +164.7% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.30 / 3.35 / 3.05 | -36.3% / +5.4% / +24.5% | 2.5 (2.15 / 1.67) | -10.5% / -2.7% | -0.5 (2.20 / 1.57) | -39.0% / +13.6% | 36.2% | Total 1.5 menos | +99.2% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.65 / 4.00 / 4.90 | -28.0% / +21.6% / +26.6% | 2.5 (1.69 / 2.15) | -15.1% / +6.9% | -0.5 (1.59 / 2.15) | -30.5% / +20.9% | 50.6% | Total 1.5 menos | +53.1% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 3.55 / 4.10 / 1.77 | +21.5% / +21.2% / -35.9% | 3.5 (2.15 / 1.67) | -61.5% / +36.8% | +0.5 (1.95 / 1.71) | +24.5% / -37.9% | 50.1% | Total 1.5 menos | +96.1% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 1.95 / 3.65 / 3.25 | +1.2% / +0.9% / -33.3% | 3.5 (2.20 / 1.62) | -53.7% / +28.3% | -0.5 (1.91 / 1.77) | -1.1% / -14.8% | 48.2% | Total 1.5 menos | +69.6% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.05 / 3.65 / 2.95 | -19.4% / +5.0% / -5.9% | 2.5 (1.59 / 2.30) | -8.5% / -2.6% | -0.5 (2.00 / 1.67) | -21.4% / +1.2% | 56.9% | Empate | +5.0% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | pendiente | — | — | — | — | — | 51.7% | — | — | ⏳ Pendiente |
| 2026-12-20 | OFI Crete vs Kalamata | pendiente | — | — | — | — | — | 42.4% | — | — | ⏳ Pendiente |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.08 / 9.50 / 18.00 | -34.9% / +110.3% / +220.7% | 3.5 (2.00 / 1.69) | +34.8% / -44.9% | -2.5 (1.87 / 1.74) | -11.1% / -8.7% | 51.9% | Visita | +220.7% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.14 / 7.50 / 13.00 | -29.6% / +58.3% / +124.4% | 3.5 (2.10 / 1.62) | +51.7% / -54.9% | -2.5 (2.20 / 1.54) | +14.7% / -26.2% | 46.6% | Visita | +124.4% | 🔴 Rojo |
| 2026-12-20 | Atalanta vs Napoli | 2.85 / 3.60 / 2.15 | +16.1% / +17.3% / -42.6% | 3.5 (2.15 / 1.67) | -83.4% / +53.8% | +0.5 (1.62 / 2.10) | +19.1% / -44.0% | 46.6% | Total 1.5 menos | +178.9% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.20 / 3.20 / 3.05 | -20.4% / +3.7% / -4.2% | 2.5 (1.91 / 1.83) | -13.3% / +0.0% | -0.5 (2.15 / 1.59) | -22.2% / +1.4% | 46.4% | Total 1.5 menos | +78.9% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.15 / 3.15 / 3.25 | +8.2% / -15.4% / -25.9% | 2.5 (2.20 / 1.62) | +33.3% / -36.0% | -0.5 (2.05 / 1.65) | +3.2% / -18.3% | 56.8% | Total 3.5 más | +74.4% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.00 / 3.00 / 3.80 | -2.1% / -10.0% / -20.0% | 2.5 (2.10 / 1.69) | -0.8% / -10.8% | -0.5 (1.95 / 1.71) | -4.4% / -12.5% | 45.2% | Total 1.5 menos | +43.8% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.15 / 3.35 / 3.05 | -14.1% / +6.8% / -14.1% | 2.5 (1.80 / 1.95) | -15.5% / +3.6% | -0.5 (2.10 / 1.62) | -16.1% / -2.4% | 48.2% | Total 1.5 menos | +79.2% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 2.30 / 3.65 / 2.65 | -32.6% / -19.8% / +29.1% | 3.5 (2.00 / 1.67) | +92.0% / -93.4% | -0.5 (2.20 / 1.56) | -35.6% / +10.0% | 66.3% | Más 3.5 | +92.0% | 🟢 Verde |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.50 / 4.40 / 1.59 | +30.9% / +5.0% / -25.3% | 3.5 (1.87 / 1.80) | -19.8% / +2.8% | +0.5 (2.20 / 1.54) | +16.5% / -27.5% | 48.8% | Local | +30.9% | 🟡 Amarillo |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.44 / 4.80 / 5.50 | -27.6% / +30.1% / +25.3% | 3.5 (1.91 / 1.77) | -25.4% / +7.8% | -1.5 (2.05 / 1.62) | -19.4% / -1.4% | 55.8% | Empate | +30.1% | 🟡 Amarillo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.11 / 9.00 / 14.00 | -36.7% / +117.7% / +163.9% | 4.5 (2.05 / 1.65) | -45.4% / +20.7% | -2.5 (1.80 / 1.80) | -28.2% / +8.2% | 51.0% | Visita | +163.9% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.50 / 3.65 / 2.45 | +7.5% / -7.2% / -22.6% | 3.5 (1.95 / 1.71) | +83.8% / -89.9% | +0.5 (1.50 / 2.30) | +2.6% / -27.4% | 69.6% | Total 3.5 más | +86.0% | 🟡 Amarillo |
| 2026-12-20 | C.D. Nacional vs Moreirense | pendiente | — | — | — | — | — | 48.7% | — | — | ⏳ Pendiente |
| 2026-12-20 | Estrela vs Maritimo | pendiente | — | — | — | — | — | 54.0% | — | — | ⏳ Pendiente |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.65 / 3.05 / 2.65 | +6.7% / +4.9% / -32.9% | 2.5 (2.00 / 1.67) | -14.8% / -4.3% | -0.5 (2.45 / 1.43) | -1.3% / -14.3% | 43.7% | Total 1.5 menos | +91.2% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | pendiente | — | — | — | — | — | 63.6% | — | — | ⏳ Pendiente |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.70 / 3.25 / 2.45 | +36.4% / -5.0% / -50.3% | 2.5 (1.83 / 1.83) | -12.4% / -4.3% | +0.5 (1.49 / 2.30) | +18.6% / -53.4% | 44.7% | Total 1.5 menos | +57.0% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK | pendiente | — | — | — | — | — | 42.8% | — | — | ⏳ Pendiente |

**Resumen:** 10 verdes, 36 amarillos, 11 rojos, 10 pendientes, 0 terminados sin momio.
Único(s) sin valor: Bayern Munich–Werder Bremen (mejor EV +299.3%, Total 1.5 menos), AFC Bournemouth–Coventry City (mejor EV +87.0%, Visita), Manchester City–Hull City (mejor EV +317.4%, Visita), Barcelona–Real Sociedad (mejor EV +158.0%, Visita), Bayer Leverkusen–Eintracht Frankfurt (mejor EV +94.8%, Total 1.5 menos), Galatasaray–Alanyaspor (mejor EV +72.6%, Visita), Konyaspor–Eyupspor (mejor EV +60.1%, Visita), Deportivo–Real Madrid (mejor EV +164.7%, Local), Olympiacos–Panetolikos (mejor EV +220.7%, Visita), Panathinaikos–Iraklis (mejor EV +124.4%, Visita), PSV Eindhoven–PEC Zwolle (mejor EV +163.9%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
