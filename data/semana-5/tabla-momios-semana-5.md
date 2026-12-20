# Tabla de momios y valor esperado — Semana 5 (Football AI Agenda)

**Partidos:** 2026-12-18 al 2026-12-20, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-20.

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
| 2026-12-19 | AFC Bournemouth vs Coventry City | 1.41 / 4.90 / 7.50 | -23.3% / +28.2% / +45.1% | 3.5 (2.30 / 1.62) | -6.4% / -3.6% | -1.5 (2.00 / 1.74) | -25.5% / +9.3% | 57.4% | Visita | +45.1% | 🔴 Rojo |
| 2026-12-19 | Brentford vs Newcastle United | 2.00 / 3.75 / 3.60 | -4.1% / +12.5% / -20.6% | 2.5 (1.62 / 2.30) | -22.2% / +19.8% | -0.5 (1.91 / 1.80) | -8.5% / -6.3% | 45.8% | Menos 2.5 | +19.8% | 🟡 Amarillo |
| 2026-12-19 | Leeds United vs Fulham | 1.91 / 3.30 / 4.50 | +3.6% / -13.3% / -12.4% | 2.5 (2.35 / 1.59) | +30.3% / -29.2% | -0.5 (1.83 / 1.87) | -0.5% / -14.5% | 49.5% | Más 2.5 | +30.3% | 🟡 Amarillo |
| 2026-12-19 | Liverpool vs Tottenham Hotspur | 1.83 / 3.95 / 4.10 | -23.9% / +26.4% / +8.6% | 3.5 (2.05 / 1.77) | -81.8% / +61.2% | -0.5 (1.74 / 1.95) | -27.7% / +14.2% | 47.4% | Menos 3.5 | +61.2% | 🟡 Amarillo |
| 2026-12-19 | Manchester City vs Hull City | 1.20 / 7.50 / 12.00 | -40.7% / +97.7% / +191.0% | 3.5 (1.91 / 1.87) | -42.5% / +30.7% | -2.5 (2.25 / 1.57) | -42.8% / +17.2% | 52.7% | Visita | +191.0% | 🔴 Rojo |
| 2026-12-19 | Barcelona vs Real Sociedad | 1.14 / 9.50 / 15.00 | -14.6% / +55.2% / +34.4% | 4.5 (2.05 / 1.74) | +69.6% / -69.9% | -2.5 (1.91 / 1.80) | +7.4% / -21.2% | 53.4% | Más 4.5 | +69.6% | 🟢 Verde |
| 2026-12-19 | Osasuna vs Villarreal | 3.45 / 3.60 / 2.10 | -32.1% / -2.9% / +12.0% | 2.5 (1.69 / 2.15) | -15.9% / +8.0% | +0.5 (1.74 / 2.00) | -18.8% / +6.7% | 47.9% | Visita | +12.0% | 🟡 Amarillo |
| 2026-12-19 | Sevilla vs Racing Santander | 1.48 / 4.90 / 6.00 | -21.5% / +34.1% / +16.7% | 3.5 (2.05 / 1.80) | -49.6% / +35.8% | -1.5 (2.10 / 1.67) | -22.0% / +4.8% | 51.8% | Menos 3.5 | +35.8% | 🟡 Amarillo |
| 2026-12-19 | Valencia vs Espanyol | 2.25 / 3.20 / 3.40 | -14.9% / +18.3% / -14.3% | 2.5 (2.15 / 1.69) | -13.3% / +0.8% | -0.5 (2.15 / 1.62) | -18.7% / +1.1% | 41.1% | Empate | +18.3% | 🟡 Amarillo |
| 2026-12-19 | Bayer Leverkusen vs Eintracht Frankfurt | 1.40 / 5.25 / 5.75 | -15.7% / +27.4% / -10.6% | 4.5 (2.15 / 1.69) | -69.3% / +44.8% | -1.5 (1.87 / 1.83) | -18.6% / +3.5% | 48.6% | Menos 4.5 | +44.8% | 🟡 Amarillo |
| 2026-12-19 | FC Augsburg vs SC Paderborn 07 | 1.49 / 4.60 / 5.25 | -5.8% / +1.5% / -23.2% | 3.5 (2.00 / 1.77) | +62.2% / -66.6% | -1.5 (2.15 / 1.61) | -9.2% / -7.2% | 65.9% | Más 3.5 | +62.2% | 🟢 Verde |
| 2026-12-19 | Mainz vs FC Cologne | 2.20 / 3.55 / 2.95 | -25.6% / -4.4% / +15.9% | 3.5 (2.30 / 1.61) | -0.2% / -9.1% | -0.5 (2.10 / 1.65) | -29.0% / +8.9% | 57.1% | Visita | +15.9% | 🟡 Amarillo |
| 2026-12-19 | RB Leipzig vs Borussia Dortmund | 1.80 / 4.20 / 3.45 | -33.3% / +16.6% / +21.4% | 3.5 (1.65 / 2.20) | -19.5% / +12.4% | -0.5 (1.77 / 1.95) | -34.4% / +22.9% | 60.4% | Spread visitante +0.5 | +22.9% | 🟡 Amarillo |
| 2026-12-19 | SV Elversberg vs Hamburg SV | 1.65 / 4.00 / 4.50 | -33.5% / +14.0% / +39.9% | 3.5 (2.30 / 1.61) | -4.1% / -6.4% | -0.5 (1.61 / 2.15) | -35.1% / +28.1% | 57.9% | Visita | +39.9% | 🟡 Amarillo |
| 2026-12-19 | Asteras Tripoli vs PAOK | 5.25 / 4.00 / 1.61 | +63.3% / +9.8% / -33.4% | 2.5 (1.71 / 2.05) | -9.4% / -3.4% | +0.5 (2.25 / 1.57) | +31.7% / -34.9% | 48.3% | Local | +63.3% | 🟡 Amarillo |
| 2026-12-19 | Kifisia vs Atromitos | 2.00 / 3.40 / 3.80 | +12.7% / -20.6% / -22.9% | 2.5 (2.00 / 1.77) | +34.9% / -42.4% | -0.5 (1.91 / 1.77) | +7.6% / -22.8% | 55.0% | Más 2.5 | +34.9% | 🟢 Verde |
| 2026-12-19 | Volos NFC vs Levadiakos | 2.75 / 3.00 / 2.75 | -23.4% / -3.8% / +10.2% | 2.5 (2.30 / 1.57) | -1.4% / -10.2% | +0.5 (1.43 / 2.60) | -14.0% / +4.2% | 41.0% | Visita | +10.2% | 🟡 Amarillo |
| 2026-12-19 | AC Milan vs Como | 2.55 / 3.30 / 2.60 | +26.5% / -5.2% / -43.7% | 2.5 (1.71 / 2.10) | -13.6% / +4.2% | -0.5 (2.45 / 1.49) | +21.5% / -25.0% | 47.0% | Local | +26.5% | 🟡 Amarillo |
| 2026-12-19 | AS Roma vs Juventus | 2.10 / 3.20 / 3.45 | +10.4% / -18.9% / -23.9% | 2.5 (1.74 / 2.05) | +12.4% / -27.4% | -0.5 (2.05 / 1.69) | +7.8% / -19.9% | 57.4% | Más 2.5 | +12.4% | 🟡 Amarillo |
| 2026-12-19 | Sassuolo vs Parma | 1.69 / 3.60 / 4.60 | -25.9% / +22.7% / +1.4% | 2.5 (1.83 / 1.95) | -22.7% / +12.9% | -0.5 (1.67 / 2.05) | -26.9% / +15.1% | 43.1% | Empate | +22.7% | 🟡 Amarillo |
| 2026-12-19 | Excelsior vs AZ Alkmaar | 3.70 / 3.65 / 1.95 | -41.9% / -21.8% / +22.8% | 2.5 (1.59 / 2.30) | +6.7% / -24.5% | +0.5 (1.83 / 1.87) | -31.9% / +17.5% | 61.8% | Visita | +22.8% | 🟡 Amarillo |
| 2026-12-19 | FC Utrecht vs Heerenveen | 2.90 / 3.60 / 2.30 | -9.0% / -16.6% / +4.5% | 2.5 (1.57 / 2.30) | +11.8% / -33.6% | +0.5 (1.61 / 2.20) | -12.4% / +0.0% | 64.1% | Más 2.5 | +11.8% | 🟡 Amarillo |
| 2026-12-19 | Fortuna Sittard vs Sparta Rotterdam | 2.95 / 3.45 / 2.30 | +31.0% / -0.2% / -38.7% | 2.5 (1.71 / 2.05) | -5.5% / -8.0% | +0.5 (1.59 / 2.20) | +16.5% / -41.4% | 52.8% | Local | +31.0% | 🟡 Amarillo |
| 2026-12-19 | Alverca vs Gil Vicente | 2.40 / 3.10 / 3.15 | +22.6% / -11.9% / -35.4% | 2.5 (2.20 / 1.62) | +15.2% / -22.6% | -0.5 (2.30 / 1.56) | +17.5% / -23.9% | 52.0% | Local | +22.6% | 🟡 Amarillo |
| 2026-12-19 | Arouca vs Casa Pia | 2.25 / 3.30 / 3.25 | -5.4% / +15.1% / -25.0% | 2.5 (1.91 / 1.83) | -20.4% / +6.9% | -0.5 (2.10 / 1.65) | -11.7% / -4.6% | 42.5% | Empate | +15.1% | 🟡 Amarillo |
| 2026-12-19 | Galatasaray vs Alanyaspor | 1.21 / 7.00 / 11.00 | -5.8% / +10.3% / -29.2% | 3.5 (2.00 / 1.74) | +18.6% / -29.1% | -1.5 (1.61 / 2.15) | -18.7% / +6.2% | 52.9% | Más 3.5 | +18.6% | 🟡 Amarillo |
| 2026-12-19 | Istanbul Basaksehir vs Erzurum BB | 1.62 / 4.20 / 5.00 | +11.5% / -16.2% / -42.9% | 2.5 (1.56 / 2.35) | -1.3% / -14.1% | -0.5 (1.57 / 2.25) | +7.8% / -29.4% | 51.0% | Local | +11.5% | 🟡 Amarillo |
| 2026-12-19 | Konyaspor vs Eyupspor | 1.31 / 5.00 / 10.50 | -13.7% / +9.4% / +29.8% | 2.5 (1.87 / 1.87) | +1.1% / -14.2% | -1.5 (1.95 / 1.77) | -9.0% / -5.5% | 42.4% | Visita | +29.8% | 🔴 Rojo |
| 2026-12-20 | Arsenal vs Manchester United | 1.40 / 5.25 / 7.00 | -13.5% / +16.0% / +13.0% | 3.5 (2.05 / 1.77) | +44.9% / -48.1% | -1.5 (1.95 / 1.74) | -1.6% / -13.6% | 57.7% | Total 3.5 más | +49.1% | 🟢 Verde |
| 2026-12-20 | Brighton & Hove Albion vs Ipswich Town | 1.28 / 6.00 / 10.00 | -40.6% / +109.6% / +85.5% | 3.5 (2.30 / 1.62) | -95.8% / +59.6% | -1.5 (1.74 / 1.95) | -49.9% / +39.1% | 41.0% | Total 1.5 menos | +211.3% | 🟢 Verde |
| 2026-12-20 | Nottingham Forest vs Everton | 2.45 / 3.15 / 3.15 | +24.9% / -13.9% / -31.7% | 2.5 (2.10 / 1.71) | +20.8% / -27.1% | -0.5 (2.25 / 1.57) | +14.7% / -23.0% | 55.0% | Local | +24.9% | 🟡 Amarillo |
| 2026-12-20 | Sunderland vs Crystal Palace | 2.65 / 3.10 / 2.90 | -4.2% / -11.4% / +2.3% | 2.5 (2.30 / 1.62) | +35.4% / -33.2% | -0.5 (2.45 / 1.49) | -11.4% / -5.0% | 57.8% | Córners menos 9.5 | +74.2% | 🟡 Amarillo |
| 2026-12-20 | Alavés vs Elche | 1.80 / 3.65 / 4.50 | -5.2% / +0.3% / -10.7% | 2.5 (1.87 / 1.91) | -4.2% / -6.9% | -0.5 (1.74 / 1.95) | -8.3% / -7.6% | 46.0% | Córners más 9.5 | +22.9% | 🟡 Amarillo |
| 2026-12-20 | Celta Vigo vs Atlético Madrid | 4.20 / 3.40 / 1.95 | -12.7% / -17.2% / +7.1% | 2.5 (2.20 / 1.67) | +36.1% / -36.4% | +0.5 (1.83 / 1.87) | -17.2% / +2.6% | 57.4% | Total 3.5 más | +45.7% | 🟡 Amarillo |
| 2026-12-20 | Deportivo vs Real Madrid | 13.00 / 7.50 / 1.19 | +45.1% / +41.1% / -16.6% | 3.5 (1.83 / 1.95) | -36.3% / +27.4% | +2.5 (1.59 / 2.20) | -25.3% / +16.6% | 47.9% | Local | +45.1% | 🔴 Rojo |
| 2026-12-20 | Getafe vs Levante | 2.30 / 3.20 / 3.35 | -34.7% / -0.1% / +35.2% | 2.5 (2.05 / 1.80) | -14.2% / +4.7% | -0.5 (2.20 / 1.61) | -37.5% / +15.0% | 36.2% | Total 1.5 menos | +102.5% | 🟢 Verde |
| 2026-12-20 | Rayo Vallecano vs Málaga | 1.50 / 4.50 / 6.00 | -27.0% / +32.1% / +31.9% | 2.5 (1.61 / 2.30) | -18.5% / +13.3% | -1.5 (2.25 / 1.57) | -26.9% / +6.1% | 51.0% | Empate | +32.1% | 🟡 Amarillo |
| 2026-12-20 | 1. FC Union Berlin vs TSG Hoffenheim | 4.00 / 4.10 / 1.71 | +2.1% / +17.7% / -21.5% | 3.5 (2.05 / 1.74) | -63.3% / +42.9% | +0.5 (2.10 / 1.67) | +13.8% / -23.7% | 50.1% | Total 1.5 menos | +74.6% | 🟡 Amarillo |
| 2026-12-20 | SC Freiburg vs VfB Stuttgart | 2.05 / 3.50 / 3.20 | -3.9% / +0.4% / -21.7% | 2.5 (1.61 / 2.30) | -15.7% / +9.3% | -0.5 (2.00 / 1.71) | -6.3% / -8.9% | 48.2% | Total 1.5 menos | +54.7% | 🟡 Amarillo |
| 2026-12-20 | Schalke 04 vs Borussia Mönchengladbach | 2.35 / 3.50 / 2.75 | -21.6% / +1.0% / +3.9% | 2.5 (1.61 / 2.30) | -7.4% / -2.6% | -0.5 (2.25 / 1.57) | -24.9% / +4.7% | 56.9% | Córners menos 9.5 | +54.1% | 🟡 Amarillo |
| 2026-12-20 | Aris vs AEK Athens | 4.50 / 3.60 / 1.80 | +13.0% / -2.0% / -14.2% | 2.5 (2.00 / 1.77) | +3.3% / -14.4% | +0.5 (2.00 / 1.74) | +4.7% / -17.0% | 48.0% | Córners más 9.5 | +50.7% | 🟢 Verde |
| 2026-12-20 | OFI Crete vs Kalamata | 1.77 / 3.55 / 4.70 | -19.6% / +10.6% / +10.1% | 2.5 (2.05 / 1.74) | -4.3% / -7.2% | -0.5 (1.71 / 2.00) | -22.1% / +9.2% | 47.9% | Total 1.5 menos | +44.8% | 🟡 Amarillo |
| 2026-12-20 | Olympiacos vs Panetolikos | 1.07 / 11.00 / 23.00 | -14.5% / +60.8% / +29.1% | 3.5 (1.95 / 1.80) | +22.5% / -33.0% | -2.5 (1.77 / 1.95) | -19.5% / +6.4% | 52.3% | Doble X2 | +63.2% | 🔴 Rojo |
| 2026-12-20 | Panathinaikos vs Iraklis | 1.14 / 8.50 / 16.00 | -8.9% / +21.8% / -4.4% | 3.5 (2.10 / 1.69) | +41.2% / -44.6% | -2.5 (2.15 / 1.61) | +8.3% / -20.3% | 46.9% | Total 3.5 más | +47.0% | 🟢 Verde |
| 2026-12-20 | Atalanta vs Napoli | 2.35 / 3.65 / 2.60 | +10.4% / +13.5% / -43.0% | 3.5 (2.00 / 1.80) | -82.4% / +64.1% | -0.5 (2.30 / 1.56) | +8.1% / -17.5% | 45.5% | Total 1.5 menos | +172.2% | 🟡 Amarillo |
| 2026-12-20 | Fiorentina vs Bologna | 2.00 / 3.30 / 3.60 | -18.8% / +6.1% / -2.0% | 2.5 (1.74 / 2.05) | -21.2% / +12.2% | -0.5 (1.95 / 1.74) | -20.7% / +3.4% | 46.4% | Menos 2.5 | +12.2% | 🟡 Amarillo |
| 2026-12-20 | Genoa vs Udinese | 2.15 / 3.00 / 3.55 | -5.2% / -13.9% / -3.5% | 2.5 (2.30 / 1.61) | +31.9% / -31.5% | -0.5 (2.10 / 1.67) | -7.4% / -6.9% | 56.5% | Más 2.5 | +31.9% | 🟡 Amarillo |
| 2026-12-20 | Torino vs Cagliari | 2.05 / 3.10 / 3.75 | +4.6% / -8.8% / -26.7% | 2.5 (2.15 / 1.69) | +1.6% / -10.9% | -0.5 (2.00 / 1.74) | +2.1% / -14.8% | 45.1% | Total 1.5 menos | +36.2% | 🟡 Amarillo |
| 2026-12-20 | Venezia vs Monza | 2.45 / 3.15 / 2.80 | -6.1% / +0.2% / -16.3% | 2.5 (1.91 / 1.87) | -10.4% / -0.7% | -0.5 (2.40 / 1.51) | -8.0% / -6.7% | 48.0% | Total 1.5 menos | +52.3% | 🟡 Amarillo |
| 2026-12-20 | Feyenoord Rotterdam vs FC Twente | 1.95 / 3.90 / 3.40 | -24.9% / -12.1% / +32.5% | 3.5 (2.05 / 1.71) | +96.8% / -93.2% | -0.5 (1.87 / 1.80) | -28.1% / +10.7% | 66.3% | Más 3.5 | +96.8% | 🟢 Verde |
| 2026-12-20 | Go Ahead Eagles vs Ajax Amsterdam | 4.70 / 4.30 / 1.62 | -42.2% / -19.3% / +12.0% | 3.5 (1.95 / 1.80) | -16.2% / +2.8% | +0.5 (2.25 / 1.59) | -30.1% / +9.5% | 48.8% | AH visitante -1.5 | +37.9% | 🟢 Verde |
| 2026-12-20 | NEC Nijmegen vs ADO Den Haag | 1.50 / 4.80 / 5.50 | -10.1% / +17.6% / -14.5% | 3.5 (1.91 / 1.83) | -25.4% / +11.7% | -1.5 (2.20 / 1.59) | -13.5% / -3.6% | 55.8% | Empate | +17.6% | 🔴 Rojo |
| 2026-12-20 | PSV Eindhoven vs PEC Zwolle | 1.09 / 11.00 / 19.00 | -15.7% / +80.0% / +20.8% | 4.5 (2.10 / 1.69) | -44.1% / +23.9% | -2.5 (1.71 / 2.00) | -31.6% / +20.2% | 51.0% | Empate | +80.0% | 🔴 Rojo |
| 2026-12-20 | SC Cambuur vs FC Groningen | 2.60 / 3.85 / 2.40 | -18.9% / -2.3% / +4.2% | 3.5 (1.77 / 1.95) | +66.6% / -88.6% | +0.5 (1.56 / 2.30) | -12.0% / -0.1% | 69.6% | Más 3.5 | +66.6% | 🟡 Amarillo |
| 2026-12-20 | C.D. Nacional vs Moreirense | 2.45 / 3.00 / 3.15 | -3.5% / -4.2% / -9.6% | 2.5 (2.35 / 1.54) | +11.1% / -18.8% | -0.5 (2.30 / 1.54) | -9.4% / -6.6% | 48.3% | Total 1.5 menos | +30.8% | 🟡 Amarillo |
| 2026-12-20 | Estrela vs Maritimo | 2.15 / 3.30 / 3.40 | +36.2% / -24.6% / -53.1% | 2.5 (2.05 / 1.74) | +23.4% / -30.7% | -0.5 (2.10 / 1.67) | +33.0% / -38.9% | 53.5% | Total 3.5 más | +55.4% | 🟡 Amarillo |
| 2026-12-20 | Santa Clara vs Vitória de Guimaraes | 2.60 / 3.15 / 2.85 | -19.3% / +10.8% / -3.7% | 2.5 (2.20 / 1.65) | -6.8% / -5.2% | -0.5 (2.50 / 1.48) | -22.5% / +1.8% | 43.4% | Total 1.5 menos | +92.5% | 🟢 Verde |
| 2026-12-20 | Besiktas vs Caykur Rizespor | 1.33 / 5.75 / 7.50 | -11.8% / +24.0% / -7.7% | 3.5 (1.91 / 1.83) | +22.1% / -34.0% | -1.5 (1.80 / 1.87) | -27.6% / +11.7% | 62.4% | Córners más 9.5 | +30.7% | 🟡 Amarillo |
| 2026-12-20 | Genclerbirligi vs Çorum FK | 2.70 / 3.25 / 2.65 | +15.5% / +1.0% / -30.7% | 2.5 (1.95 / 1.80) | -7.8% / -5.0% | +0.5 (1.49 / 2.45) | +9.9% / -35.9% | 44.7% | Local | +15.5% | 🟡 Amarillo |
| 2026-12-20 | Samsunspor vs Gaziantep FK (Final 1–1) | pendiente | — | — | — | — | — | 48.5% | — | — | 🏁 Terminado sin momio |

**Resumen:** 11 verdes, 45 amarillos, 9 rojos, 0 pendientes, 2 terminados sin momio.
Único(s) sin valor: Lecce–Internazionale (mejor EV +28.8%, Local), Kasimpasa–Fenerbahce (mejor EV +36.9%, Local), AFC Bournemouth–Coventry City (mejor EV +45.1%, Visita), Manchester City–Hull City (mejor EV +191.0%, Visita), Konyaspor–Eyupspor (mejor EV +29.8%, Visita), Deportivo–Real Madrid (mejor EV +45.1%, Local), Olympiacos–Panetolikos (mejor EV +63.2%, Doble X2), NEC Nijmegen–ADO Den Haag (mejor EV +17.6%, Empate), PSV Eindhoven–PEC Zwolle (mejor EV +80.0%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
