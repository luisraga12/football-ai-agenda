# Tabla de momios y valor esperado — Semana 3 (Football AI Agenda)

**Partidos:** 2026-12-04 al 2026-12-06, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-02.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-3.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 12/05 dic | Cruz Azul vs Toluca | pendiente | — | — | — | — | — | 61.7% | — | — | ⏳ Pendiente |
| 12/06 dic | Guadalajara vs Monterrey | 3.00 / 3.25 / 2.30 | +33.5% / -3.0% / -41.0% | 2.5 (1.83 / 1.80) | -5.0% / -13.3% | +0.5 (1.57 / 2.15) | +16.9% / -44.9% | 51.7% | Local | +33.5% | 🟡 Amarillo |
| 12/05 dic | Chelsea vs Liverpool | 3.15 / 3.85 / 2.15 | -6.7% / -1.5% / -3.7% | 3.5 (2.25 / 1.65) | -38.1% / +19.3% | +0.5 (1.67 / 2.05) | -8.0% / -8.2% | 46.9% | Menos 3.5 | +19.3% | 🟡 Amarillo |
| 12/05 dic | AFC Bournemouth vs Hull City | 1.38 / 5.25 / 7.50 | -25.9% / +42.6% / +44.8% | 2.5 (1.59 / 2.40) | -19.0% / +17.6% | -1.5 (2.00 / 1.71) | -17.8% / +1.0% | 45.0% | Visita | +44.8% | 🔴 Rojo |
| 12/05 dic | Aston Villa vs Crystal Palace | 1.65 / 4.30 / 4.90 | -6.9% / +3.3% / -4.9% | 2.5 (1.57 / 2.40) | +2.6% / -16.7% | -0.5 (1.57 / 2.25) | -11.1% / -2.3% | 56.1% | Córners menos 9.5 | +24.8% | 🟢 Verde |
| 12/05 dic | Leeds United vs Ipswich Town | 1.47 / 4.60 / 6.50 | -17.8% / +16.7% / +20.6% | 2.5 (1.69 / 2.15) | -8.1% / -1.9% | -1.5 (2.20 / 1.59) | -1.3% / -12.4% | 45.1% | Córners más 9.5 | +50.2% | 🟢 Verde |
| 12/05 dic | Manchester United vs Coventry City | 1.47 / 5.00 / 6.00 | -55.8% / +19.6% / +175.5% | 3.5 (2.15 / 1.69) | +38.4% / -39.8% | -1.5 (2.15 / 1.62) | -44.4% / +20.5% | 57.6% | Visita | +175.5% | 🟡 Amarillo |
| 12/05 dic | Nottingham Forest vs Brighton & Hove Albion | 2.80 / 3.45 / 2.45 | +21.7% / +12.4% / -41.3% | 2.5 (1.77 / 2.00) | -21.0% / +10.7% | +0.5 (1.53 / 2.30) | +16.1% / -44.9% | 45.2% | Córners menos 9.5 | +29.8% | 🟡 Amarillo |
| 12/05 dic | Brentford vs Manchester City | 3.15 / 3.85 / 2.05 | +83.7% / -8.8% / -63.1% | 3.5 (2.30 / 1.59) | -14.5% / -0.2% | +0.5 (1.71 / 1.95) | +40.6% / -64.9% | 45.5% | DNB local | +100.6% | 🟢 Verde |
| 12/06 dic | Everton vs Fulham | 2.40 / 3.40 / 2.90 | -11.1% / +10.7% / -11.9% | 2.5 (1.91 / 1.87) | -13.4% / +2.1% | -0.5 (2.25 / 1.56) | -16.6% / -2.1% | 46.6% | Empate | +10.7% | 🟡 Amarillo |
| 12/06 dic | Newcastle United vs Sunderland | 1.83 / 3.70 / 4.10 | -16.8% / +29.2% / -19.2% | 2.5 (1.77 / 2.00) | -27.8% / +18.4% | -0.5 (1.74 / 1.95) | -21.0% / +6.7% | 39.4% | Empate | +29.2% | 🟡 Amarillo |
| 12/06 dic | Tottenham Hotspur vs Arsenal | 3.55 / 3.50 / 2.00 | +63.9% / +19.9% / -60.8% | 2.5 (1.87 / 1.91) | -23.1% / +12.3% | +0.5 (1.71 / 1.95) | +37.9% / -61.8% | 39.6% | Local | +63.9% | 🟡 Amarillo |
| 12/04 dic | Alavés vs Espanyol | 1.95 / 3.40 / 4.10 | -37.5% / +18.7% / +35.5% | 2.5 (2.10 / 1.74) | -13.3% / +2.2% | -0.5 (1.87 / 1.83) | -40.1% / +24.6% | 41.0% | DNB visitante | +39.7% | 🟡 Amarillo |
| 12/05 dic | Racing Santander vs Deportivo | 2.30 / 3.75 / 2.90 | +14.0% / +3.1% / -33.5% | 3.5 (2.25 / 1.65) | -21.6% / +7.2% | -0.5 (2.20 / 1.61) | +9.1% / -19.0% | 54.9% | Córners menos 9.5 | +18.6% | 🟡 Amarillo |
| 12/05 dic | Rayo Vallecano vs Levante | 1.77 / 3.90 / 4.50 | -29.4% / +38.8% / +10.4% | 2.5 (1.74 / 2.10) | -28.0% / +23.2% | -0.5 (1.69 / 2.05) | -32.6% / +23.2% | 42.2% | Empate | +38.8% | 🟡 Amarillo |
| 12/05 dic | Villarreal vs Real Sociedad | 1.77 / 4.30 / 3.90 | -24.7% / +23.0% / +12.4% | 3.5 (1.95 / 1.80) | -28.9% / +14.5% | -0.5 (1.69 / 2.00) | -28.1% / +14.9% | 57.6% | Córners menos 9.5 | +67.2% | 🟢 Verde |
| 12/05 dic | Barcelona vs Celta Vigo | 1.12 / 10.50 / 14.00 | -36.6% / +161.9% / +161.6% | 4.5 (2.20 / 1.65) | -65.4% / +38.6% | -2.5 (1.80 / 1.87) | -32.5% / +16.9% | 47.0% | DNB visitante | +323.2% | 🔴 Rojo |
| 12/06 dic | Osasuna vs Elche | 2.05 / 3.50 / 3.50 | -29.3% / +11.5% / +17.7% | 2.5 (2.05 / 1.74) | -6.1% / -5.7% | -0.5 (1.95 / 1.71) | -32.6% / +12.3% | 46.2% | DNB visitante | +23.4% | 🟡 Amarillo |
| 12/06 dic | Athletic Club vs Real Madrid | 4.40 / 4.30 / 1.67 | +47.3% / +19.0% / -35.2% | 3.5 (2.20 / 1.62) | -29.6% / +10.5% | +0.5 (2.15 / 1.59) | +31.5% / -38.3% | 54.0% | Local | +47.3% | 🟡 Amarillo |
| 12/06 dic | Getafe vs Valencia | 2.50 / 2.95 / 3.15 | -20.8% / -7.9% / +16.8% | 1.5 (1.56 / 2.40) | -28.5% / +29.6% | -0.5 (2.35 / 1.50) | -25.5% / +2.5% | 43.7% | Menos 1.5 | +29.6% | 🟡 Amarillo |
| 12/06 dic | Atlético Madrid vs Real Betis | 1.62 / 4.30 / 4.80 | -38.2% / +50.1% / +29.8% | 3.5 (2.25 / 1.61) | -92.3% / +55.1% | -0.5 (1.57 / 2.20) | -40.2% / +36.3% | 43.4% | Menos 3.5 | +55.1% | 🟡 Amarillo |
| 12/04 dic | Bayern Munich vs SC Paderborn 07 | 1.15 / 8.50 / 11.00 | -47.0% / +145.3% / +176.9% | 4.5 (2.20 / 1.65) | -71.8% / +43.4% | -2.5 (2.00 / 1.71) | -41.5% / +21.3% | 54.1% | DNB visitante | +218.5% | 🔴 Rojo |
| 12/05 dic | 1. FC Union Berlin vs Hamburg SV | 2.40 / 3.30 / 2.80 | +0.7% / +3.7% / -25.5% | 2.5 (1.80 / 2.00) | -13.9% / +4.3% | -0.5 (2.30 / 1.54) | -3.5% / -10.6% | 48.8% | DNB local | +10.1% | 🟡 Amarillo |
| 12/05 dic | Bayer Leverkusen vs Borussia Mönchengladbach | 1.26 / 6.00 / 8.00 | -34.5% / +56.1% / +76.9% | 3.5 (1.77 / 2.05) | -7.6% / -2.1% | -1.5 (1.69 / 2.05) | -29.2% / +19.1% | 58.4% | DNB visitante | +109.2% | 🟡 Amarillo |
| 12/05 dic | FC Augsburg vs FC Cologne | 2.00 / 3.80 / 3.10 | -19.3% / +12.0% / -6.5% | 3.5 (2.05 / 1.74) | -45.9% / +28.1% | -0.5 (1.95 / 1.74) | -21.2% / +3.8% | 54.7% | Menos 3.5 | +28.1% | 🟡 Amarillo |
| 12/05 dic | RB Leipzig vs Mainz | 1.54 / 4.60 / 4.70 | -3.9% / -5.7% / -19.5% | 3.5 (1.77 / 2.00) | +66.3% / -88.0% | -1.5 (2.20 / 1.59) | +29.8% / -34.9% | 52.7% | Más 3.5 | +66.3% | 🟡 Amarillo |
| 12/05 dic | SC Freiburg vs TSG Hoffenheim | 1.83 / 3.95 / 3.60 | -4.7% / +8.5% / -26.0% | 3.5 (2.25 / 1.62) | -49.4% / +25.9% | -0.5 (1.80 / 1.91) | -6.5% / -8.3% | 48.7% | Córners más 9.5 | +44.8% | 🟡 Amarillo |
| 12/05 dic | Eintracht Frankfurt vs Werder Bremen | 2.05 / 3.75 / 3.00 | -15.1% / +9.6% / -12.0% | 3.5 (2.00 / 1.74) | -42.1% / +23.7% | -0.5 (1.95 / 1.71) | -19.1% / +0.4% | 55.5% | Menos 3.5 | +23.7% | 🟡 Amarillo |
| 12/06 dic | Schalke 04 vs Borussia Dortmund | 4.60 / 4.10 / 1.59 | +38.3% / +17.6% / -34.5% | 3.5 (2.30 / 1.57) | -74.0% / +39.4% | +0.5 (2.20 / 1.57) | +29.3% / -35.2% | 43.2% | Menos 3.5 | +39.4% | 🟡 Amarillo |
| 12/06 dic | SV Elversberg vs VfB Stuttgart | 3.35 / 4.10 / 1.83 | +12.9% / +11.7% / -28.4% | 3.5 (1.91 / 1.83) | -25.9% / +12.1% | +0.5 (1.87 / 1.80) | +13.9% / -29.7% | 56.0% | Córners más 9.5 | +17.5% | 🟡 Amarillo |
| 12/04 dic | Bologna vs AS Roma | 4.50 / 3.95 / 1.67 | +76.7% / +9.1% / -44.8% | 2.5 (1.67 / 2.20) | +5.7% / -19.5% | +0.5 (2.15 / 1.62) | +43.8% / -46.2% | 61.3% | Local | +76.7% | 🟡 Amarillo |
| 12/05 dic | Monza vs Como | 7.00 / 4.50 / 1.40 | +118.7% / +22.5% / -41.9% | 3.5 (2.25 / 1.65) | -44.8% / +24.1% | +1.5 (1.71 / 2.00) | +0.2% / -17.0% | 49.3% | DNB local | +136.2% | 🟡 Amarillo |
| 12/05 dic | Frosinone vs Internazionale | 4.80 / 5.00 / 1.47 | +137.1% / +30.1% / -64.0% | 3.5 (1.62 / 2.20) | +13.2% / -33.2% | +1.5 (1.67 / 2.00) | +25.7% / -50.8% | 63.8% | DNB local | +167.1% | 🟢 Verde |
| 12/05 dic | Napoli vs Lecce | 1.30 / 5.00 / 7.50 | -22.8% / +15.1% / +33.2% | 3.5 (2.40 / 1.53) | +1.3% / -11.8% | -1.5 (1.83 / 1.83) | -7.1% / -9.5% | 45.1% | DNB visitante | +49.9% | 🔴 Rojo |
| 12/06 dic | Genoa vs Torino | 2.15 / 3.05 / 3.30 | +21.3% / -24.0% / -38.4% | 2.5 (2.20 / 1.62) | +24.8% / -29.7% | -0.5 (2.10 / 1.62) | +18.5% / -29.2% | 47.0% | Más 2.5 | +24.8% | 🟡 Amarillo |
| 12/06 dic | Lazio vs Atalanta | 1.95 / 3.75 / 3.15 | +19.5% / -20.3% / -44.8% | 3.5 (2.15 / 1.65) | +87.2% / -78.7% | -0.5 (1.91 / 1.77) | +16.9% / -31.4% | 56.6% | Más 3.5 | +87.2% | 🟢 Verde |
| 12/06 dic | Juventus vs Udinese | 1.41 / 4.30 / 6.50 | -23.3% / +10.0% / +29.8% | 2.5 (1.80 / 1.95) | +6.5% / -20.3% | -1.5 (2.15 / 1.59) | -5.5% / -11.0% | 52.1% | Córners menos 9.5 | +35.5% | 🟡 Amarillo |
| 12/06 dic | AC Milan vs Parma | 1.19 / 6.00 / 11.00 | -27.1% / +27.6% / +92.1% | 3.5 (2.35 / 1.56) | +92.2% / -71.7% | -1.5 (1.59 / 2.15) | -10.7% / -5.9% | 53.4% | Más 3.5 | +92.2% | 🟢 Verde |
| 12/04 dic | Galatasaray vs Caykur Rizespor | 1.36 / 5.50 / 6.50 | -38.0% / +50.7% / +76.6% | 3.5 (1.80 / 1.91) | -4.2% / -10.7% | -1.5 (1.87 / 1.80) | -33.2% / +15.7% | 61.2% | Visita | +76.6% | 🟡 Amarillo |
| 12/05 dic | Konyaspor vs Gaziantep FK | 1.91 / 3.55 / 3.75 | -7.4% / +5.1% / -17.8% | 2.5 (1.80 / 1.91) | -11.6% / -2.9% | -0.5 (1.83 / 1.83) | -11.1% / -5.6% | 47.5% | Empate | +5.1% | 🟡 Amarillo |
| 12/05 dic | Amed SFK vs Alanyaspor | 1.53 / 4.20 / 5.75 | -9.9% / -4.6% / +5.0% | 2.5 (1.74 / 1.95) | +16.3% / -35.2% | -1.5 (2.35 / 1.50) | +21.5% / -27.5% | 54.0% | Córners más 9.5 | +22.4% | 🟡 Amarillo |
| 12/05 dic | Istanbul Basaksehir vs Fenerbahce | 3.35 / 4.10 / 1.91 | +34.5% / +9.3% / -36.6% | 3.5 (2.15 / 1.62) | +55.9% / -55.3% | +0.5 (1.83 / 1.83) | +22.5% / -39.1% | 65.4% | DNB local | +64.2% | 🟡 Amarillo |
| 12/06 dic | Erzurum BB vs Kocaelispor | 2.60 / 2.95 / 2.80 | -22.4% / -20.9% / +21.3% | 2.5 (2.25 / 1.54) | +16.4% / -25.7% | -0.5 (2.40 / 1.45) | -28.3% / +2.0% | 45.2% | DNB visitante | +30.3% | 🟡 Amarillo |
| 12/06 dic | Besiktas vs Samsunspor | pendiente | — | — | — | — | — | 58.2% | — | — | ⏳ Pendiente |
| 12/06 dic | Genclerbirligi vs Eyupspor | 1.42 / 4.30 / 7.00 | -20.8% / +8.4% / +32.1% | 2.5 (1.80 / 1.87) | +1.6% / -18.6% | -1.5 (2.15 / 1.56) | -2.9% / -14.7% | 47.4% | DNB visitante | +38.7% | 🟡 Amarillo |
| 12/06 dic | Trabzonspor vs Çorum FK | 1.39 / 4.90 / 6.00 | -17.8% / +12.8% / +7.6% | 3.5 (2.00 / 1.69) | -5.6% / -10.8% | -1.5 (1.95 / 1.67) | -1.0% / -17.9% | 47.4% | Córners más 9.5 | +21.4% | 🟡 Amarillo |
| 12/04 dic | Telstar vs FC Groningen | 2.95 / 3.75 / 2.15 | +20.0% / +2.1% / -31.0% | 3.5 (2.15 / 1.62) | +31.7% / -37.0% | +0.5 (1.65 / 2.05) | +11.7% / -34.2% | 63.3% | Más 3.5 | +31.7% | 🟢 Verde |
| 12/05 dic | Willem II vs Feyenoord Rotterdam | 11.00 / 7.50 / 1.19 | +229.5% / +81.8% / -45.5% | 3.5 (1.80 / 1.91) | -5.6% / -9.2% | +2.5 (1.54 / 2.25) | -16.5% / +3.1% | 54.1% | Local | +229.5% | 🔴 Rojo |
| 12/05 dic | Sparta Rotterdam vs NEC Nijmegen | 3.05 / 3.75 / 2.05 | +15.3% / +5.4% / -30.2% | 3.5 (1.95 / 1.71) | -19.7% / +0.9% | +0.5 (1.69 / 1.95) | +11.4% / -33.5% | 58.5% | Córners menos 9.5 | +45.3% | 🟢 Verde |
| 12/05 dic | AZ Alkmaar vs PSV Eindhoven | 2.75 / 3.80 / 2.20 | -20.6% / -13.8% / +6.6% | 3.5 (1.83 / 1.83) | +18.4% / -35.1% | +0.5 (1.59 / 2.10) | -18.1% / +1.8% | 53.4% | Más 3.5 | +18.4% | 🟡 Amarillo |
| 12/05 dic | Fortuna Sittard vs PEC Zwolle | 2.10 / 3.50 / 3.10 | -28.4% / +20.9% / -2.8% | 2.5 (1.65 / 2.05) | -30.8% / +18.7% | -0.5 (2.00 / 1.65) | -31.8% / +8.4% | 42.7% | Empate | +20.9% | 🟡 Amarillo |
| 12/06 dic | Heerenveen vs SC Cambuur | 1.59 / 4.40 / 4.40 | -35.1% / +16.9% / +43.4% | 3.5 (1.77 / 1.91) | +32.2% / -51.7% | -0.5 (1.54 / 2.20) | -37.1% / +30.2% | 65.9% | DNB visitante | +55.3% | 🟡 Amarillo |
| 12/06 dic | Ajax Amsterdam vs FC Utrecht | 1.30 / 5.75 / 7.00 | -34.2% / +55.1% / +57.5% | 3.5 (1.77 / 1.91) | -30.6% / +16.0% | -1.5 (1.74 / 1.87) | -30.8% / +12.7% | 55.6% | DNB visitante | +100.3% | 🟡 Amarillo |
| 12/06 dic | Go Ahead Eagles vs FC Twente | 5.25 / 4.50 / 1.50 | +46.5% / -3.8% / -23.9% | 3.5 (1.83 / 1.80) | +8.1% / -26.1% | +1.5 (1.56 / 2.20) | -23.4% / +11.6% | 42.7% | Local | +46.5% | 🟡 Amarillo |
| 12/06 dic | ADO Den Haag vs Excelsior | 2.35 / 3.45 / 2.75 | +10.3% / -2.5% / -31.8% | 2.5 (1.62 / 2.10) | -7.1% / -10.0% | -0.5 (2.20 / 1.54) | +3.3% / -18.3% | 55.4% | Local | +10.3% | 🟡 Amarillo |
| 12/04 dic | Toulouse vs Paris Saint-Germain | 5.75 / 4.90 / 1.49 | +76.1% / +28.9% / -35.9% | 3.5 (2.10 / 1.71) | -38.7% / +21.4% | +1.5 (1.62 / 2.15) | -7.5% / -7.4% | 49.6% | DNB local | +87.1% | 🟡 Amarillo |
| 12/05 dic | Lille vs AJ Auxerre | 1.54 / 4.30 / 6.00 | -24.7% / +29.4% / +26.1% | 2.5 (1.83 / 1.91) | -13.8% / +1.2% | -1.5 (2.40 / 1.50) | -14.3% / -3.5% | 45.0% | DNB visitante | +30.2% | 🟡 Amarillo |
| 12/05 dic | AS Monaco vs Angers | 1.26 / 6.00 / 10.00 | -28.3% / +48.3% / +85.1% | 3.5 (2.20 / 1.62) | -30.1% / +10.8% | -1.5 (1.69 / 2.00) | -21.7% / +7.3% | 46.5% | DNB visitante | +96.7% | 🔴 Rojo |
| 12/05 dic | Lens vs Le Havre AC | 1.32 / 5.50 / 8.00 | -23.3% / +26.5% / +51.8% | 3.5 (2.10 / 1.69) | +62.5% / -61.8% | -1.5 (1.80 / 1.83) | -8.6% / -9.8% | 59.9% | Más 3.5 | +62.5% | 🟢 Verde |
| 12/05 dic | Paris FC vs Le Mans | 1.47 / 4.60 / 6.00 | -28.9% / +31.3% / +37.5% | 2.5 (1.59 / 2.25) | -14.8% / +4.3% | -1.5 (2.15 / 1.59) | -20.9% / +0.4% | 51.6% | DNB visitante | +76.4% | 🟡 Amarillo |
| 12/05 dic | Strasbourg vs Lorient | 2.05 / 3.40 / 3.60 | -9.3% / +4.5% / -9.9% | 2.5 (1.95 / 1.77) | -4.6% / -9.5% | -0.5 (1.95 / 1.71) | -13.6% / -4.4% | 49.2% | Córners más 9.5 | +15.9% | 🟡 Amarillo |
| 12/06 dic | Troyes vs Lyon | 3.85 / 3.65 / 1.91 | +69.9% / +14.2% / -53.1% | 2.5 (1.83 / 1.91) | -13.3% / +0.6% | +0.5 (1.83 / 1.83) | +38.3% / -54.9% | 47.7% | DNB local | +76.6% | 🟢 Verde |
| 12/06 dic | Stade Rennais vs Brest | 2.05 / 3.65 / 3.40 | -38.1% / -4.4% / +48.2% | 2.5 (1.65 / 2.20) | -9.7% / -0.8% | -0.5 (1.91 / 1.74) | -42.3% / +21.5% | 48.1% | Visita | +48.2% | 🟡 Amarillo |
| 12/06 dic | Marseille vs Nice | 1.95 / 3.85 / 3.50 | -25.1% / +1.3% / +23.5% | 3.5 (2.25 / 1.61) | +70.7% / -61.2% | -0.5 (1.87 / 1.80) | -28.2% / +10.9% | 65.9% | Más 3.5 | +70.7% | 🟢 Verde |
| 12/04 dic | Sporting CP vs Maritimo | 1.17 / 7.50 / 13.00 | -30.1% / +67.7% / +130.9% | 3.5 (2.05 / 1.69) | +18.1% / -28.4% | -2.5 (2.25 / 1.54) | +3.6% / -16.9% | 48.8% | Visita | +130.9% | 🔴 Rojo |
| 12/05 dic | C.D. Nacional vs Benfica | 13.00 / 8.00 / 1.15 | +328.1% / +123.3% / -54.8% | 3.5 (1.91 / 1.80) | -48.6% / +31.6% | +2.5 (1.62 / 2.10) | -1.1% / -17.8% | 52.0% | DNB local | +402.5% | 🔴 Rojo |
| 12/05 dic | Santa Clara vs FC Porto | 7.00 / 4.20 / 1.42 | +134.0% / +26.4% / -48.3% | 2.5 (1.87 / 1.80) | -8.7% / -7.9% | +1.5 (1.56 / 2.15) | -1.2% / -21.6% | 47.9% | DNB local | +186.9% | 🟡 Amarillo |
| 12/05 dic | Braga vs Arouca | 1.53 / 3.95 / 5.75 | -49.0% / +61.0% / +48.5% | 2.5 (1.87 / 1.80) | -27.5% / +10.2% | -0.5 (1.49 / 2.30) | -50.3% / +53.1% | 38.7% | DNB visitante | +117.9% | 🟡 Amarillo |
| 12/06 dic | Estrela vs Gil Vicente | 2.65 / 3.20 / 2.55 | -17.4% / -15.7% / +8.3% | 2.5 (1.95 / 1.71) | +12.0% / -26.9% | +0.5 (1.47 / 2.40) | -15.7% / +1.9% | 51.7% | Córners más 9.5 | +16.2% | 🟡 Amarillo |
| 12/06 dic | Rio Ave vs Casa Pia | 2.20 / 3.20 / 3.20 | -17.6% / -0.8% / +0.9% | 2.5 (1.95 / 1.71) | -4.5% / -12.4% | -0.5 (2.10 / 1.61) | -21.4% / +0.5% | 49.7% | Córners menos 9.5 | +11.3% | 🟡 Amarillo |
| 12/06 dic | Estoril vs Vitória de Guimaraes | 3.30 / 3.45 / 2.05 | -1.3% / -17.4% / -5.4% | 2.5 (1.69 / 2.00) | +9.9% / -30.1% | +0.5 (1.69 / 1.95) | -9.0% / -9.9% | 55.5% | Más 2.5 | +9.9% | 🟡 Amarillo |
| 12/06 dic | FC Famalicao vs Académico de Viseu | 1.95 / 3.10 / 4.00 | -29.3% / -16.3% / +47.1% | 2.5 (1.91 / 1.74) | +22.4% / -37.6% | -0.5 (1.87 / 1.74) | -32.3% / +11.0% | 61.1% | Visita | +47.1% | 🟡 Amarillo |
| 12/05 dic | AGF vs Randers FC | 1.54 / 4.30 / 5.25 | -10.9% / +2.4% / -3.7% | 2.5 (1.54 / 2.30) | -7.0% / -8.9% | -1.5 (2.35 / 1.50) | +14.2% / -22.9% | 48.4% | Spread local -1.5 | +14.2% | 🟡 Amarillo |
| 12/06 dic | FC Midtjylland vs Silkeborg IF | pendiente | — | — | — | — | — | 52.9% | — | — | ⏳ Pendiente |
| 12/06 dic | FC Nordsjælland vs Lyngby Boldklub | 1.39 / 5.00 / 6.00 | -18.5% / +12.9% / +13.1% | 3.5 (1.83 / 1.80) | +58.2% / -75.3% | -1.5 (1.91 / 1.71) | -0.7% / -17.8% | 62.4% | Doble 1X | +68.3% | 🟢 Verde |
| 12/06 dic | Brøndby IF vs Odense Boldklub | 1.71 / 3.90 / 4.10 | -36.2% / +15.1% / +36.4% | 2.5 (1.54 / 2.25) | -17.3% / +4.3% | -0.5 (1.67 / 2.00) | -38.0% / +25.5% | 53.4% | Visita | +36.4% | 🟡 Amarillo |
| 12/06 dic | AC Horsens vs F.C. København | 5.50 / 4.10 / 1.53 | +155.5% / +22.8% / -64.0% | 2.5 (1.71 / 1.95) | -14.4% / -2.2% | +0.5 (2.35 / 1.48) | +79.6% / -65.2% | 49.3% | Local | +155.5% | 🟡 Amarillo |
| 12/06 dic | Kalamata vs Levadiakos | 2.40 / 3.15 / 2.85 | -17.1% / -2.1% / -2.1% | 2.5 (2.05 / 1.65) | -2.9% / -13.4% | -0.5 (2.25 / 1.51) | -22.2% / -1.0% | 47.5% | Córners más 8.5 | +18.6% | 🟡 Amarillo |
| 12/06 dic | Asteras Tripoli vs Kifisia | 2.25 / 3.10 / 3.10 | -11.0% / -2.5% / -10.1% | 2.5 (2.20 / 1.59) | +5.8% / -17.5% | -0.5 (2.15 / 1.57) | -15.0% / -5.0% | 49.2% | Córners más 8.5 | +18.6% | 🟡 Amarillo |
| 12/06 dic | Panathinaikos vs Aris | 1.38 / 4.90 / 6.50 | -18.9% / +15.4% / +14.0% | 2.5 (1.57 / 2.20) | -12.1% / -3.1% | -1.5 (1.95 / 1.67) | -4.1% / -15.2% | 41.1% | Doble X2 | +18.4% | 🟡 Amarillo |
| 12/06 dic | OFI Crete vs Iraklis | 1.87 / 3.45 / 3.85 | -4.4% / -4.7% / -18.3% | 2.5 (1.95 / 1.74) | +5.3% / -19.8% | -0.5 (1.80 / 1.80) | -7.9% / -12.1% | 50.2% | Más 2.5 | +5.3% | 🟡 Amarillo |
| 12/06 dic | PAOK vs Volos NFC | 1.18 / 7.00 / 11.00 | -28.7% / +56.1% / +90.7% | 3.5 (1.91 / 1.77) | -20.5% / +3.2% | -2.5 (2.25 / 1.51) | +1.1% / -16.7% | 41.3% | Visita | +90.7% | 🔴 Rojo |
| 12/06 dic | River Plate vs Independiente | 1.50 / 3.90 / 6.00 | -25.3% / +16.6% / +21.6% | 2.5 (1.95 / 1.71) | -9.2% / -8.3% | -0.5 (1.45 / 2.40) | -27.5% / +20.4% | 43.8% | Visita | +21.6% | 🔴 Rojo |
| 12/06 dic | Rosario Central vs Boca Juniors | 2.80 / 2.95 / 2.60 | -3.0% / +0.5% / -18.7% | 2.5 (2.25 / 1.56) | -3.9% / -10.9% | +0.5 (1.44 / 2.45) | -0.7% / -23.4% | 43.5% | Empate | +0.5% | 🟡 Amarillo |
| 12/05 dic | TBD Home vs Columbus Crew | pendiente | — | — | — | — | — | — | — | — | ⏳ Pendiente |
| 12/06 dic | Charlotte FC vs FC Cincinnati | 1.95 / 3.95 / 3.05 | -8.9% / +17.2% / -27.8% | 3.5 (1.87 / 1.87) | -67.3% / +54.2% | -0.5 (1.91 / 1.77) | -10.9% / -5.6% | 50.0% | Menos 3.5 | +54.2% | 🟡 Amarillo |
| 12/06 dic | FC Dallas vs TBD Away | pendiente | — | — | — | — | — | — | — | — | ⏳ Pendiente |
| 12/06 dic | Vancouver Whitecaps vs TBD Away | pendiente | — | — | — | — | — | — | — | — | ⏳ Pendiente |
| 12/05 dic | Atlético Bucaramanga vs Millonarios | pendiente | — | — | — | — | — | 45.1% | — | — | ⏳ Pendiente |
| 12/05 dic | Deportivo Cali vs América de Cali | pendiente | — | — | — | — | — | 51.4% | — | — | ⏳ Pendiente |
| 12/06 dic | Independiente Medellín vs Atlético Nacional | pendiente | — | — | — | — | — | 49.6% | — | — | ⏳ Pendiente |
| 12/06 dic | Once Caldas vs Independiente Santa Fe | pendiente | — | — | — | — | — | 40.6% | — | — | ⏳ Pendiente |

**Resumen:** 13 verdes, 59 amarillos, 10 rojos, 10 pendientes, 0 terminados sin momio.
Único(s) sin valor: AFC Bournemouth–Hull City (mejor EV +44.8%, Visita), Barcelona–Celta Vigo (mejor EV +323.2%, DNB visitante), Bayern Munich–SC Paderborn 07 (mejor EV +218.5%, DNB visitante), Napoli–Lecce (mejor EV +49.9%, DNB visitante), Willem II–Feyenoord Rotterdam (mejor EV +229.5%, Local), AS Monaco–Angers (mejor EV +96.7%, DNB visitante), Sporting CP–Maritimo (mejor EV +130.9%, Visita), C.D. Nacional–Benfica (mejor EV +402.5%, DNB local), PAOK–Volos NFC (mejor EV +90.7%, Visita), River Plate–Independiente (mejor EV +21.6%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
