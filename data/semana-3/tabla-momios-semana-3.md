# Tabla de momios y valor esperado — Semana 3 (Football AI Agenda)

**Partidos:** 2026-12-04 al 2026-12-06, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-03.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-3.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 12/05 dic | Cruz Azul vs Toluca | pendiente | — | — | — | — | — | 60.4% | — | — | ⏳ Pendiente |
| 12/06 dic | Guadalajara vs Monterrey | 3.00 / 3.25 / 2.30 | +34.6% / -3.1% / -41.8% | 2.5 (1.83 / 1.80) | -5.2% / -13.1% | +0.5 (1.57 / 2.15) | +17.4% / -45.6% | 51.5% | Local | +34.6% | 🟡 Amarillo |
| 12/05 dic | Chelsea vs Liverpool | 3.35 / 3.85 / 2.05 | +10.2% / +5.0% / -18.3% | 3.5 (2.20 / 1.67) | -25.8% / +10.5% | +0.5 (1.74 / 1.95) | +4.7% / -22.2% | 53.9% | Córners más 9.5 | +38.3% | 🟡 Amarillo |
| 12/05 dic | AFC Bournemouth vs Hull City | 1.38 / 5.25 / 7.50 | -29.8% / +53.1% / +51.2% | 2.5 (1.59 / 2.35) | -24.1% / +22.7% | -1.5 (2.00 / 1.71) | -25.1% / +7.2% | 44.5% | Empate | +53.1% | 🟡 Amarillo |
| 12/05 dic | Aston Villa vs Crystal Palace | 1.69 / 4.20 / 4.70 | -4.1% / -0.3% / -8.2% | 2.5 (1.59 / 2.35) | +7.4% / -23.9% | -0.5 (1.62 / 2.15) | -7.8% / -7.0% | 58.9% | Córners menos 9.5 | +19.5% | 🟡 Amarillo |
| 12/05 dic | Leeds United vs Ipswich Town | 1.47 / 4.60 / 6.50 | -18.8% / +16.1% / +25.9% | 2.5 (1.69 / 2.20) | -1.2% / -8.6% | -1.5 (2.20 / 1.61) | -1.1% / -11.6% | 50.2% | Córners más 9.5 | +42.0% | 🟢 Verde |
| 12/05 dic | Manchester United vs Coventry City | 1.49 / 4.80 / 6.00 | -52.3% / +19.4% / +158.3% | 3.5 (2.20 / 1.67) | +51.7% / -48.2% | -1.5 (2.20 / 1.59) | -41.0% / +16.2% | 61.5% | Visita | +158.3% | 🟡 Amarillo |
| 12/05 dic | Nottingham Forest vs Brighton & Hove Albion | 2.85 / 3.40 / 2.50 | +11.1% / +18.7% / -34.7% | 2.5 (1.83 / 1.95) | -22.8% / +13.0% | +0.5 (1.53 / 2.35) | +12.8% / -38.6% | 43.3% | Córners menos 9.5 | +27.3% | 🟡 Amarillo |
| 12/05 dic | Brentford vs Manchester City | 3.35 / 4.00 / 2.00 | +88.4% / +0.2% / -62.6% | 3.5 (2.30 / 1.61) | -29.4% / +11.3% | +0.5 (1.80 / 1.91) | +46.3% / -64.3% | 46.9% | DNB local | +96.9% | 🟢 Verde |
| 12/06 dic | Everton vs Fulham | 2.40 / 3.40 / 2.90 | -4.8% / +7.4% / -16.5% | 2.5 (1.91 / 1.87) | -8.8% / -2.3% | -0.5 (2.25 / 1.56) | -10.8% / -6.1% | 48.9% | Empate | +7.4% | 🟡 Amarillo |
| 12/06 dic | Newcastle United vs Sunderland | 1.74 / 3.80 / 4.60 | -14.4% / +15.5% / -5.9% | 2.5 (1.77 / 2.00) | -18.8% / +8.3% | -0.5 (1.67 / 2.05) | -18.1% / +4.2% | 43.6% | Córners menos 9.5 | +15.8% | 🟡 Amarillo |
| 12/06 dic | Tottenham Hotspur vs Arsenal | 3.55 / 3.50 / 2.05 | +79.7% / +7.4% / -61.7% | 2.5 (1.87 / 1.91) | -18.3% / +7.5% | +0.5 (1.74 / 1.95) | +41.5% / -63.5% | 39.9% | Local | +79.7% | 🟡 Amarillo |
| 12/04 dic | Alavés vs Espanyol | 1.95 / 3.40 / 4.10 | -37.8% / +18.5% / +36.6% | 2.5 (2.10 / 1.74) | -13.3% / +2.2% | -0.5 (1.87 / 1.83) | -40.5% / +24.9% | 40.9% | DNB visitante | +40.6% | 🟡 Amarillo |
| 12/05 dic | Racing Santander vs Deportivo | 2.30 / 3.75 / 2.90 | +12.5% / +4.1% / -32.3% | 3.5 (2.25 / 1.65) | -24.9% / +9.6% | -0.5 (2.20 / 1.61) | +7.6% / -18.0% | 54.8% | DNB local | +16.9% | 🟡 Amarillo |
| 12/05 dic | Rayo Vallecano vs Levante | 1.80 / 3.90 / 4.30 | -29.0% / +39.5% / +6.5% | 2.5 (1.74 / 2.10) | -28.3% / +23.5% | -0.5 (1.71 / 2.00) | -32.4% / +21.1% | 42.1% | Empate | +39.5% | 🟡 Amarillo |
| 12/05 dic | Villarreal vs Real Sociedad | 1.77 / 4.40 / 3.95 | -14.2% / +21.5% / -5.6% | 3.5 (2.00 / 1.83) | -24.3% / +14.0% | -0.5 (1.69 / 2.05) | -18.1% / +5.6% | 56.3% | Córners menos 9.5 | +72.6% | 🟢 Verde |
| 12/05 dic | Barcelona vs Celta Vigo | 1.14 / 10.00 / 14.00 | -34.8% / +146.1% / +157.3% | 4.5 (2.30 / 1.61) | -64.1% / +35.5% | -2.5 (1.95 / 1.74) | -25.4% / +7.5% | 45.9% | DNB visitante | +314.4% | 🔴 Rojo |
| 12/06 dic | Osasuna vs Elche | 2.05 / 3.50 / 3.50 | -29.9% / +11.3% / +19.0% | 2.5 (2.05 / 1.71) | -6.2% / -7.0% | -0.5 (1.95 / 1.71) | -33.2% / +12.8% | 46.0% | DNB visitante | +24.6% | 🟡 Amarillo |
| 12/06 dic | Athletic Club vs Real Madrid | 5.00 / 4.40 / 1.59 | +53.4% / +13.8% / -31.0% | 3.5 (2.20 / 1.65) | -23.0% / +7.0% | +0.5 (2.30 / 1.53) | +30.0% / -33.7% | 51.2% | Local | +53.4% | 🟡 Amarillo |
| 12/06 dic | Getafe vs Valencia | 2.45 / 2.90 / 3.25 | -22.8% / -9.8% / +21.5% | 1.5 (1.56 / 2.40) | -28.5% / +29.7% | -0.5 (2.30 / 1.53) | -27.5% / +4.6% | 43.5% | Menos 1.5 | +29.7% | 🟡 Amarillo |
| 12/06 dic | Atlético Madrid vs Real Betis | 1.62 / 4.30 / 4.70 | -42.1% / +41.5% / +47.7% | 3.5 (2.30 / 1.61) | -85.3% / +50.3% | -0.5 (1.57 / 2.20) | -44.0% / +41.5% | 45.4% | Menos 3.5 | +50.3% | 🟡 Amarillo |
| 12/04 dic | Bayern Munich vs SC Paderborn 07 | 1.15 / 8.00 / 10.50 | -47.0% / +130.9% / +164.3% | 4.5 (2.20 / 1.65) | -71.8% / +43.4% | -2.5 (2.00 / 1.71) | -41.5% / +21.3% | 54.1% | DNB visitante | +218.5% | 🔴 Rojo |
| 12/05 dic | 1. FC Union Berlin vs Hamburg SV | 2.45 / 3.25 / 2.75 | +2.8% / +2.1% / -26.8% | 2.5 (1.80 / 2.00) | -13.9% / +4.3% | -0.5 (2.30 / 1.54) | -3.5% / -10.6% | 48.8% | DNB local | +10.1% | 🟡 Amarillo |
| 12/05 dic | Bayer Leverkusen vs Borussia Mönchengladbach | 1.26 / 6.00 / 8.00 | -34.5% / +56.1% / +76.9% | 3.5 (1.77 / 2.05) | -7.6% / -2.1% | -1.5 (1.69 / 2.05) | -29.2% / +19.1% | 58.4% | DNB visitante | +109.2% | 🟡 Amarillo |
| 12/05 dic | FC Augsburg vs FC Cologne | 2.00 / 3.80 / 3.10 | -19.3% / +12.0% / -6.5% | 3.5 (2.05 / 1.74) | -45.9% / +28.1% | -0.5 (1.95 / 1.74) | -21.2% / +3.8% | 54.7% | Menos 3.5 | +28.1% | 🟡 Amarillo |
| 12/05 dic | RB Leipzig vs Mainz | 1.51 / 4.70 / 4.90 | -5.6% / -3.7% / -16.1% | 3.5 (1.77 / 2.00) | +66.3% / -88.0% | -1.5 (2.20 / 1.61) | +29.8% / -34.1% | 52.7% | Más 3.5 | +66.3% | 🟡 Amarillo |
| 12/05 dic | SC Freiburg vs TSG Hoffenheim | 1.83 / 3.95 / 3.60 | -4.7% / +8.5% / -26.0% | 3.5 (2.25 / 1.62) | -49.4% / +25.9% | -0.5 (1.77 / 1.95) | -8.1% / -6.2% | 48.7% | Córners más 9.5 | +42.4% | 🟡 Amarillo |
| 12/05 dic | Eintracht Frankfurt vs Werder Bremen | 2.00 / 3.85 / 3.10 | -17.2% / +12.5% / -9.0% | 3.5 (2.05 / 1.77) | -40.6% / +25.7% | -0.5 (1.95 / 1.74) | -19.1% / +2.0% | 55.5% | Menos 3.5 | +25.7% | 🟡 Amarillo |
| 12/06 dic | Schalke 04 vs Borussia Dortmund | 4.60 / 4.10 / 1.59 | +38.3% / +17.6% / -34.5% | 3.5 (2.30 / 1.57) | -74.0% / +39.4% | +0.5 (2.20 / 1.57) | +29.3% / -35.2% | 43.2% | Menos 3.5 | +39.4% | 🟡 Amarillo |
| 12/06 dic | SV Elversberg vs VfB Stuttgart | 3.35 / 4.10 / 1.83 | +12.9% / +11.7% / -28.4% | 3.5 (1.91 / 1.83) | -25.9% / +12.1% | +0.5 (1.87 / 1.80) | +13.9% / -29.7% | 56.0% | Córners más 9.5 | +17.5% | 🟡 Amarillo |
| 12/04 dic | Bologna vs AS Roma | 4.50 / 3.95 / 1.67 | +76.7% / +9.1% / -44.8% | 2.5 (1.69 / 2.15) | +7.1% / -21.3% | +0.5 (2.15 / 1.62) | +43.8% / -46.2% | 61.3% | Local | +76.7% | 🟡 Amarillo |
| 12/05 dic | Monza vs Como | 7.00 / 4.50 / 1.39 | +118.7% / +22.5% / -42.2% | 3.5 (2.25 / 1.65) | -44.8% / +24.1% | +1.5 (1.71 / 2.00) | +0.2% / -17.0% | 49.3% | DNB local | +136.2% | 🟡 Amarillo |
| 12/05 dic | Frosinone vs Internazionale | 5.00 / 5.00 / 1.47 | +146.9% / +30.1% / -64.0% | 3.5 (1.65 / 2.20) | +14.6% / -33.2% | +1.5 (1.69 / 2.05) | +27.4% / -49.6% | 63.8% | DNB local | +167.1% | 🟢 Verde |
| 12/05 dic | Napoli vs Lecce | 1.31 / 5.00 / 8.00 | -22.3% / +15.1% / +42.0% | 2.5 (1.56 / 2.40) | -6.1% / -4.9% | -1.5 (1.87 / 1.83) | -5.3% / -9.5% | 45.1% | DNB visitante | +49.9% | 🔴 Rojo |
| 12/06 dic | Genoa vs Torino | 2.15 / 3.05 / 3.30 | +21.3% / -24.0% / -38.4% | 2.5 (2.20 / 1.62) | +24.8% / -29.7% | -0.5 (2.10 / 1.62) | +18.5% / -29.2% | 47.0% | Más 2.5 | +24.8% | 🟡 Amarillo |
| 12/06 dic | Lazio vs Atalanta | 1.95 / 3.75 / 3.15 | +19.5% / -20.3% / -44.8% | 3.5 (2.15 / 1.65) | +87.2% / -78.7% | -0.5 (1.91 / 1.77) | +16.9% / -31.4% | 56.6% | Más 3.5 | +87.2% | 🟢 Verde |
| 12/06 dic | Juventus vs Udinese | 1.41 / 4.30 / 6.50 | -23.3% / +10.0% / +29.8% | 2.5 (1.77 / 1.95) | +4.7% / -20.3% | -1.5 (2.15 / 1.59) | -5.5% / -11.0% | 52.1% | Córners menos 9.5 | +36.1% | 🟡 Amarillo |
| 12/06 dic | AC Milan vs Parma | 1.19 / 6.00 / 11.00 | -27.1% / +27.6% / +92.1% | 3.5 (2.35 / 1.56) | +92.2% / -71.7% | -1.5 (1.59 / 2.15) | -10.7% / -5.9% | 53.4% | Más 3.5 | +92.2% | 🟢 Verde |
| 12/04 dic | Galatasaray vs Caykur Rizespor | 1.36 / 5.50 / 6.50 | -38.0% / +50.7% / +76.6% | 3.5 (1.80 / 1.87) | -4.2% / -12.6% | -1.5 (1.87 / 1.80) | -33.2% / +15.7% | 61.2% | Visita | +76.6% | 🟡 Amarillo |
| 12/05 dic | Konyaspor vs Gaziantep FK | 1.87 / 3.55 / 3.95 | -9.3% / +5.1% / -13.4% | 2.5 (1.80 / 1.91) | -11.6% / -2.9% | -0.5 (1.80 / 1.87) | -12.7% / -3.7% | 47.5% | Córners más 8.5 | +21.3% | 🟡 Amarillo |
| 12/05 dic | Amed SFK vs Alanyaspor | 1.53 / 4.20 / 5.75 | -9.9% / -4.6% / +5.0% | 2.5 (1.74 / 1.95) | +16.3% / -35.2% | -1.5 (2.35 / 1.50) | +21.5% / -27.5% | 54.0% | Spread local -1.5 | +21.5% | 🟡 Amarillo |
| 12/05 dic | Istanbul Basaksehir vs Fenerbahce | 3.35 / 4.10 / 1.91 | +34.5% / +9.3% / -36.6% | 3.5 (2.15 / 1.62) | +55.9% / -55.3% | +0.5 (1.83 / 1.83) | +22.5% / -39.1% | 65.4% | DNB local | +64.2% | 🟡 Amarillo |
| 12/06 dic | Erzurum BB vs Kocaelispor | 2.60 / 2.95 / 2.80 | -22.4% / -20.9% / +21.3% | 2.5 (2.25 / 1.54) | +16.4% / -25.7% | -0.5 (2.40 / 1.45) | -28.3% / +2.0% | 45.2% | DNB visitante | +30.3% | 🟡 Amarillo |
| 12/06 dic | Besiktas vs Samsunspor | pendiente | — | — | — | — | — | 58.2% | — | — | ⏳ Pendiente |
| 12/06 dic | Genclerbirligi vs Eyupspor | 1.43 / 4.20 / 6.50 | -19.7% / +5.8% / +22.6% | 2.5 (1.80 / 1.87) | +1.6% / -18.6% | -1.5 (2.15 / 1.56) | -2.9% / -14.7% | 47.4% | DNB visitante | +38.7% | 🟡 Amarillo |
| 12/06 dic | Trabzonspor vs Çorum FK | 1.39 / 4.90 / 6.00 | -17.8% / +12.8% / +7.6% | 3.5 (2.00 / 1.69) | -5.6% / -10.8% | -1.5 (1.95 / 1.67) | -1.0% / -17.9% | 47.4% | Córners más 9.5 | +20.7% | 🟡 Amarillo |
| 12/04 dic | Telstar vs FC Groningen | 2.95 / 3.75 / 2.15 | +20.0% / +2.1% / -31.0% | 3.5 (2.15 / 1.62) | +31.7% / -37.0% | +0.5 (1.65 / 2.05) | +11.7% / -34.2% | 63.3% | Más 3.5 | +31.7% | 🟢 Verde |
| 12/05 dic | Willem II vs Feyenoord Rotterdam | 11.00 / 7.50 / 1.18 | +229.5% / +81.8% / -45.9% | 3.5 (1.80 / 1.91) | -5.6% / -9.2% | +2.5 (1.56 / 2.20) | -15.7% / +0.8% | 54.1% | Local | +229.5% | 🔴 Rojo |
| 12/05 dic | Sparta Rotterdam vs NEC Nijmegen | 3.10 / 3.80 / 2.05 | +17.2% / +6.8% / -30.2% | 3.5 (2.00 / 1.74) | -17.7% / +2.4% | +0.5 (1.71 / 2.00) | +13.0% / -31.9% | 58.5% | Córners menos 9.5 | +44.7% | 🟢 Verde |
| 12/05 dic | AZ Alkmaar vs PSV Eindhoven | 2.75 / 3.85 / 2.25 | -20.6% / -12.7% / +9.0% | 3.5 (1.87 / 1.83) | +20.8% / -35.1% | +0.5 (1.61 / 2.10) | -17.2% / +1.8% | 53.4% | Más 3.5 | +20.8% | 🟡 Amarillo |
| 12/05 dic | Fortuna Sittard vs PEC Zwolle | 2.15 / 3.55 / 3.15 | -26.7% / +22.7% / -1.2% | 2.5 (1.65 / 2.10) | -30.8% / +21.6% | -0.5 (2.05 / 1.67) | -30.1% / +9.8% | 42.7% | Empate | +22.7% | 🟡 Amarillo |
| 12/06 dic | Heerenveen vs SC Cambuur | 1.59 / 4.40 / 4.40 | -35.1% / +16.9% / +43.4% | 3.5 (1.77 / 1.91) | +32.2% / -51.7% | -0.5 (1.54 / 2.20) | -37.1% / +30.2% | 65.9% | DNB visitante | +55.3% | 🟡 Amarillo |
| 12/06 dic | Ajax Amsterdam vs FC Utrecht | 1.30 / 5.75 / 7.00 | -34.2% / +55.1% / +57.5% | 3.5 (1.77 / 1.91) | -30.6% / +16.0% | -1.5 (1.74 / 1.87) | -30.8% / +12.7% | 55.6% | DNB visitante | +100.3% | 🟡 Amarillo |
| 12/06 dic | Go Ahead Eagles vs FC Twente | 5.00 / 4.40 / 1.51 | +39.5% / -6.0% / -23.3% | 3.5 (1.83 / 1.80) | +8.1% / -26.1% | +1.5 (1.54 / 2.20) | -24.1% / +11.6% | 42.7% | DNB local | +41.9% | 🟡 Amarillo |
| 12/06 dic | ADO Den Haag vs Excelsior | 2.35 / 3.45 / 2.75 | +10.3% / -2.5% / -31.8% | 2.5 (1.62 / 2.10) | -7.1% / -10.0% | -0.5 (2.20 / 1.54) | +3.3% / -18.3% | 55.4% | Local | +10.3% | 🟡 Amarillo |
| 12/04 dic | Toulouse vs Paris Saint-Germain | 5.75 / 4.90 / 1.49 | +76.1% / +28.9% / -35.9% | 3.5 (2.10 / 1.71) | -38.7% / +21.4% | +1.5 (1.62 / 2.15) | -7.5% / -7.4% | 49.6% | DNB local | +87.1% | 🟡 Amarillo |
| 12/05 dic | Lille vs AJ Auxerre | 1.54 / 4.30 / 6.00 | -24.7% / +29.4% / +26.1% | 2.5 (1.83 / 1.91) | -13.8% / +1.2% | -1.5 (2.40 / 1.50) | -14.3% / -3.5% | 45.0% | DNB visitante | +30.2% | 🟡 Amarillo |
| 12/05 dic | AS Monaco vs Angers | 1.27 / 6.00 / 10.00 | -27.9% / +48.3% / +85.1% | 3.5 (2.25 / 1.62) | -28.5% / +10.8% | -1.5 (1.69 / 2.05) | -21.7% / +10.0% | 46.5% | DNB visitante | +96.7% | 🔴 Rojo |
| 12/05 dic | Lens vs Le Havre AC | 1.34 / 5.75 / 8.00 | -22.3% / +32.3% / +51.8% | 3.5 (2.15 / 1.67) | +66.4% / -62.3% | -1.5 (1.83 / 1.87) | -6.9% / -8.0% | 59.9% | Más 3.5 | +66.4% | 🟢 Verde |
| 12/05 dic | Paris FC vs Le Mans | 1.48 / 4.70 / 6.50 | -28.4% / +34.1% / +49.0% | 2.5 (1.61 / 2.30) | -13.8% / +6.6% | -1.5 (2.20 / 1.61) | -19.1% / +1.5% | 51.6% | DNB visitante | +76.4% | 🟡 Amarillo |
| 12/05 dic | Strasbourg vs Lorient | 2.10 / 3.40 / 3.65 | -7.1% / +4.5% / -8.7% | 2.5 (2.00 / 1.80) | -2.3% / -7.9% | -0.5 (1.95 / 1.74) | -13.6% / -2.9% | 49.2% | Córners más 9.5 | +14.6% | 🟡 Amarillo |
| 12/06 dic | Troyes vs Lyon | 3.85 / 3.65 / 1.91 | +69.9% / +14.2% / -53.1% | 2.5 (1.83 / 1.91) | -13.3% / +0.6% | +0.5 (1.83 / 1.83) | +38.3% / -54.9% | 47.7% | DNB local | +76.6% | 🟢 Verde |
| 12/06 dic | Stade Rennais vs Brest | 2.05 / 3.65 / 3.40 | -38.1% / -4.4% / +48.2% | 2.5 (1.65 / 2.20) | -9.7% / -0.8% | -0.5 (1.91 / 1.74) | -42.3% / +21.5% | 48.1% | Visita | +48.2% | 🟡 Amarillo |
| 12/06 dic | Marseille vs Nice | 1.95 / 3.85 / 3.50 | -25.1% / +1.3% / +23.5% | 3.5 (2.25 / 1.61) | +70.7% / -61.2% | -0.5 (1.87 / 1.80) | -28.2% / +10.9% | 65.9% | Más 3.5 | +70.7% | 🟢 Verde |
| 12/04 dic | Sporting CP vs Maritimo | 1.15 / 7.50 / 14.00 | -30.9% / +67.7% / +148.7% | 3.5 (2.05 / 1.69) | +18.1% / -28.4% | -2.5 (2.20 / 1.56) | +1.3% / -16.1% | 48.8% | Visita | +148.7% | 🔴 Rojo |
| 12/05 dic | C.D. Nacional vs Benfica | 13.00 / 8.00 / 1.15 | +328.1% / +123.3% / -54.8% | 3.5 (1.91 / 1.80) | -48.6% / +31.6% | +2.5 (1.62 / 2.10) | -1.1% / -17.8% | 52.0% | DNB local | +402.5% | 🔴 Rojo |
| 12/05 dic | Santa Clara vs FC Porto | 7.50 / 4.30 / 1.43 | +150.8% / +29.4% / -48.0% | 2.5 (1.87 / 1.80) | -8.7% / -7.9% | +1.5 (1.57 / 2.20) | -0.2% / -19.7% | 47.9% | DNB local | +186.9% | 🟡 Amarillo |
| 12/05 dic | Braga vs Arouca | 1.53 / 4.00 / 6.00 | -49.0% / +63.0% / +54.9% | 2.5 (1.87 / 1.83) | -27.5% / +12.2% | -0.5 (1.50 / 2.35) | -49.9% / +56.5% | 38.7% | DNB visitante | +117.9% | 🟡 Amarillo |
| 12/06 dic | Estrela vs Gil Vicente | 2.65 / 3.20 / 2.55 | -17.4% / -15.7% / +8.3% | 2.5 (1.95 / 1.71) | +12.0% / -26.9% | +0.5 (1.47 / 2.40) | -15.7% / +1.9% | 51.7% | Córners más 9.5 | +14.9% | 🟡 Amarillo |
| 12/06 dic | Rio Ave vs Casa Pia | 2.20 / 3.20 / 3.20 | -17.6% / -0.8% / +0.9% | 2.5 (1.95 / 1.71) | -4.5% / -12.4% | -0.5 (2.10 / 1.59) | -21.4% / -0.6% | 49.7% | Córners menos 9.5 | +12.4% | 🟡 Amarillo |
| 12/06 dic | Estoril vs Vitória de Guimaraes | 3.30 / 3.45 / 2.05 | -1.3% / -17.4% / -5.4% | 2.5 (1.69 / 2.00) | +9.9% / -30.1% | +0.5 (1.69 / 1.95) | -9.0% / -9.9% | 55.5% | Córners más 9.5 | +17.1% | 🟡 Amarillo |
| 12/06 dic | FC Famalicao vs Académico de Viseu | 2.00 / 3.10 / 3.90 | -27.6% / -16.3% / +43.5% | 2.5 (1.91 / 1.74) | +22.4% / -37.6% | -0.5 (1.91 / 1.71) | -30.9% / +9.4% | 61.1% | Visita | +43.5% | 🟡 Amarillo |
| 12/05 dic | AGF vs Randers FC | 1.54 / 4.30 / 5.25 | -10.9% / +2.4% / -3.7% | 2.5 (1.54 / 2.30) | -7.0% / -8.9% | -1.5 (2.35 / 1.50) | +14.2% / -22.9% | 48.4% | Spread local -1.5 | +14.2% | 🟡 Amarillo |
| 12/06 dic | FC Midtjylland vs Silkeborg IF | pendiente | — | — | — | — | — | 52.9% | — | — | ⏳ Pendiente |
| 12/06 dic | FC Nordsjælland vs Lyngby Boldklub | 1.39 / 5.00 / 6.00 | -18.5% / +12.9% / +13.1% | 3.5 (1.83 / 1.80) | +58.2% / -75.3% | -1.5 (1.91 / 1.71) | -0.7% / -17.8% | 62.4% | Doble 1X | +69.9% | 🟢 Verde |
| 12/06 dic | Brøndby IF vs Odense Boldklub | 1.71 / 3.90 / 4.10 | -36.2% / +15.1% / +36.4% | 2.5 (1.54 / 2.25) | -17.3% / +4.3% | -0.5 (1.67 / 2.00) | -38.0% / +25.5% | 53.4% | Visita | +36.4% | 🟡 Amarillo |
| 12/06 dic | AC Horsens vs F.C. København | 5.50 / 4.10 / 1.53 | +155.5% / +22.8% / -64.0% | 2.5 (1.71 / 1.95) | -14.4% / -2.2% | +0.5 (2.35 / 1.48) | +79.6% / -65.2% | 49.3% | Local | +155.5% | 🟡 Amarillo |
| 12/06 dic | Kalamata vs Levadiakos | 2.40 / 3.15 / 2.85 | -17.1% / -2.1% / -2.1% | 2.5 (2.10 / 1.62) | -0.5% / -14.5% | -0.5 (2.25 / 1.51) | -22.2% / -1.0% | 47.5% | Córners más 8.5 | +17.6% | 🟡 Amarillo |
| 12/06 dic | Asteras Tripoli vs Kifisia | 2.25 / 3.10 / 3.10 | -11.0% / -2.5% / -10.1% | 2.5 (2.20 / 1.57) | +5.8% / -18.4% | -0.5 (2.15 / 1.57) | -15.0% / -5.0% | 49.2% | Córners más 8.5 | +17.6% | 🟡 Amarillo |
| 12/06 dic | Panathinaikos vs Aris | 1.38 / 4.90 / 6.50 | -18.9% / +15.4% / +14.0% | 2.5 (1.57 / 2.20) | -12.1% / -3.1% | -1.5 (1.95 / 1.67) | -4.1% / -15.2% | 41.1% | Doble X2 | +18.4% | 🟡 Amarillo |
| 12/06 dic | OFI Crete vs Iraklis | 1.87 / 3.45 / 3.85 | -4.4% / -4.7% / -18.3% | 2.5 (1.95 / 1.74) | +5.3% / -19.8% | -0.5 (1.80 / 1.80) | -7.9% / -12.1% | 50.2% | Más 2.5 | +5.3% | 🟡 Amarillo |
| 12/06 dic | PAOK vs Volos NFC | 1.17 / 7.00 / 11.00 | -29.1% / +56.1% / +90.7% | 3.5 (1.91 / 1.77) | -20.5% / +3.2% | -2.5 (2.25 / 1.53) | +1.1% / -16.0% | 41.3% | Visita | +90.7% | 🔴 Rojo |
| 12/06 dic | River Plate vs Independiente | 1.48 / 4.00 / 6.50 | -26.4% / +19.6% / +31.8% | 2.5 (1.95 / 1.71) | -9.2% / -8.3% | -1.5 (2.30 / 1.49) | -16.4% / -5.3% | 43.8% | DNB visitante | +44.6% | 🟡 Amarillo |
| 12/06 dic | Rosario Central vs Boca Juniors | 2.85 / 2.95 / 2.55 | -1.3% / +0.5% / -20.2% | 2.5 (2.25 / 1.56) | -3.9% / -10.9% | +0.5 (1.47 / 2.40) | +0.7% / -24.9% | 43.5% | Doble 1X | +3.1% | 🟡 Amarillo |
| 12/05 dic | New England Revolution vs Columbus Crew | pendiente | — | — | — | — | — | 46.9% | — | — | ⏳ Pendiente |
| 12/06 dic | Charlotte FC vs FC Cincinnati | 2.05 / 3.80 / 2.95 | -3.1% / +11.9% / -31.4% | 3.5 (1.95 / 1.80) | -64.9% / +47.6% | -0.5 (2.00 / 1.69) | -5.4% / -10.9% | 50.0% | Menos 3.5 | +47.6% | 🟡 Amarillo |
| 12/06 dic | FC Dallas vs St. Louis CITY SC | pendiente | — | — | — | — | — | 49.8% | — | — | ⏳ Pendiente |
| 12/06 dic | Vancouver Whitecaps vs San Jose Earthquakes | pendiente | — | — | — | — | — | 49.2% | — | — | ⏳ Pendiente |
| 12/05 dic | Atlético Bucaramanga vs Millonarios | 2.50 / 3.00 / 2.70 | -18.9% / -7.0% / -1.3% | 2.5 (2.10 / 1.62) | -3.3% / -12.3% | -0.5 (2.40 / 1.47) | -22.1% / -1.0% | 45.0% | Spread visitante +0.5 | -1.0% | 🔴 Rojo |
| 12/05 dic | Deportivo Cali vs América de Cali | 2.30 / 2.85 / 3.15 | -11.6% / -13.1% / -2.1% | 1.5 (1.49 / 2.40) | -5.4% / -12.6% | -0.5 (2.25 / 1.54) | -13.5% / -5.2% | 51.4% | Visita | -2.1% | 🔴 Rojo |
| 12/06 dic | Independiente Medellín vs Atlético Nacional | 3.20 / 3.10 / 2.15 | +36.2% / -0.3% / -45.7% | 2.5 (1.91 / 1.77) | -12.5% / -4.2% | +0.5 (1.62 / 2.05) | +21.4% / -48.2% | 46.7% | Local | +36.2% | 🟡 Amarillo |
| 12/06 dic | Once Caldas vs Independiente Santa Fe | 1.95 / 3.05 / 3.80 | -34.1% / +1.5% / +25.2% | 2.5 (2.15 / 1.59) | -6.8% / -10.0% | -0.5 (1.91 / 1.74) | -35.5% / +15.3% | 43.7% | Visita | +25.2% | 🟡 Amarillo |

**Resumen:** 12 verdes, 64 amarillos, 10 rojos, 6 pendientes, 0 terminados sin momio.
Único(s) sin valor: Barcelona–Celta Vigo (mejor EV +314.4%, DNB visitante), Bayern Munich–SC Paderborn 07 (mejor EV +218.5%, DNB visitante), Napoli–Lecce (mejor EV +49.9%, DNB visitante), Willem II–Feyenoord Rotterdam (mejor EV +229.5%, Local), AS Monaco–Angers (mejor EV +96.7%, DNB visitante), Sporting CP–Maritimo (mejor EV +148.7%, Visita), C.D. Nacional–Benfica (mejor EV +402.5%, DNB local), PAOK–Volos NFC (mejor EV +90.7%, Visita), Atlético Bucaramanga–Millonarios (mejor EV -1.0%, Spread visitante +0.5), Deportivo Cali–América de Cali (mejor EV -2.1%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
