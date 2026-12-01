# Tabla de momios y valor esperado — Semana 3 (Football AI Agenda)

**Partidos:** 2026-12-04 al 2026-12-06, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-01.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-3.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 12/05 dic | Cruz Azul vs Toluca | pendiente | — | — | — | — | — | 61.7% | — | — | ⏳ Pendiente |
| 12/06 dic | Guadalajara vs Monterrey | 3.00 / 3.25 / 2.30 | +33.5% / -3.0% / -41.0% | 2.5 (1.83 / 1.80) | -5.0% / -13.3% | +0.5 (1.57 / 2.15) | +16.9% / -44.9% | 51.7% | Local | +33.5% | 🟡 Amarillo |
| 12/05 dic | Chelsea vs Liverpool | 3.10 / 3.80 / 2.10 | -8.5% / -3.2% / -5.5% | 3.5 (2.20 / 1.65) | -39.1% / +19.0% | +0.5 (1.67 / 2.05) | -8.4% / -7.7% | 46.6% | Menos 3.5 | +19.0% | 🟡 Amarillo |
| 12/05 dic | AFC Bournemouth vs Hull City | 1.38 / 5.00 / 7.50 | -26.9% / +37.5% / +45.9% | 2.5 (1.57 / 2.35) | -20.7% / +16.4% | -1.5 (1.95 / 1.71) | -21.0% / +2.1% | 45.0% | Visita | +45.9% | 🔴 Rojo |
| 12/05 dic | Aston Villa vs Crystal Palace | 1.62 / 4.20 / 4.80 | -8.9% / +2.0% / -5.8% | 2.5 (1.57 / 2.35) | +1.8% / -17.2% | -0.5 (1.57 / 2.20) | -11.9% / -3.4% | 56.1% | Empate | +2.0% | 🔴 Rojo |
| 12/05 dic | Leeds United vs Ipswich Town | 1.50 / 4.40 / 6.00 | -19.4% / +18.1% / +16.6% | 2.5 (1.69 / 2.15) | -11.5% / +2.4% | -1.5 (2.30 / 1.53) | -4.2% / -10.9% | 46.2% | Empate | +18.1% | 🟡 Amarillo |
| 12/05 dic | Manchester United vs Coventry City | 1.48 / 4.80 / 5.75 | -52.5% / +23.6% / +142.0% | 3.5 (2.15 / 1.67) | +11.3% / -19.6% | -1.5 (2.15 / 1.61) | -42.7% / +17.8% | 57.7% | Visita | +142.0% | 🟡 Amarillo |
| 12/05 dic | Nottingham Forest vs Brighton & Hove Albion | 2.80 / 3.45 / 2.45 | +20.4% / +13.1% / -40.7% | 2.5 (1.77 / 2.00) | -21.4% / +11.2% | +0.5 (1.53 / 2.30) | +15.7% / -44.3% | 45.1% | Local | +20.4% | 🟡 Amarillo |
| 12/05 dic | Brentford vs Manchester City | 3.50 / 3.85 / 1.95 | +102.8% / -7.8% / -64.7% | 3.5 (2.30 / 1.61) | -19.2% / +4.2% | +0.5 (1.83 / 1.83) | +50.2% / -66.8% | 45.5% | Local | +102.8% | 🟡 Amarillo |
| 12/06 dic | Everton vs Fulham | 2.40 / 3.40 / 2.90 | -11.9% / +10.8% / -11.0% | 2.5 (1.91 / 1.87) | -13.6% / +2.4% | -0.5 (2.25 / 1.56) | -17.4% / -1.5% | 46.4% | Empate | +10.8% | 🟡 Amarillo |
| 12/06 dic | Newcastle United vs Sunderland | 1.87 / 3.65 / 4.00 | -16.0% / +28.7% / -20.7% | 2.5 (1.77 / 2.00) | -28.1% / +18.8% | -0.5 (1.80 / 1.87) | -19.2% / +3.0% | 39.4% | Empate | +28.7% | 🟡 Amarillo |
| 12/06 dic | Tottenham Hotspur vs Arsenal | 3.55 / 3.50 / 2.00 | +62.2% / +21.2% / -60.6% | 2.5 (1.83 / 1.91) | -24.9% / +12.7% | +0.5 (1.74 / 1.91) | +39.8% / -62.4% | 39.5% | Local | +62.2% | 🟡 Amarillo |
| 12/04 dic | Alavés vs Espanyol | 1.95 / 3.45 / 3.95 | -37.5% / +20.4% / +30.6% | 2.5 (2.05 / 1.74) | -15.4% / +2.2% | -0.5 (1.87 / 1.80) | -40.1% / +22.3% | 41.0% | Visita | +30.6% | 🟡 Amarillo |
| 12/05 dic | Racing Santander vs Deportivo | 2.30 / 3.70 / 2.85 | +14.0% / +1.7% / -34.6% | 3.5 (2.30 / 1.59) | -19.8% / +3.5% | -0.5 (2.15 / 1.59) | +6.6% / -19.9% | 54.9% | Local | +14.0% | 🟡 Amarillo |
| 12/05 dic | Rayo Vallecano vs Levante | 1.83 / 3.80 / 4.00 | -26.9% / +35.2% / -1.9% | 2.5 (1.71 / 2.05) | -29.1% / +20.2% | -0.5 (1.71 / 1.95) | -31.6% / +17.4% | 42.2% | Empate | +35.2% | 🟡 Amarillo |
| 12/05 dic | Villarreal vs Real Sociedad | 1.74 / 4.30 / 4.00 | -25.9% / +23.0% / +15.3% | 3.5 (2.05 / 1.74) | -25.4% / +10.7% | -0.5 (1.69 / 2.00) | -28.1% / +14.9% | 57.6% | Empate | +23.0% | 🟡 Amarillo |
| 12/05 dic | Barcelona vs Celta Vigo | 1.11 / 11.00 / 16.00 | -37.4% / +174.4% / +199.0% | 4.5 (2.20 / 1.65) | -65.4% / +38.6% | -2.5 (1.74 / 1.91) | -34.7% / +19.3% | 47.0% | Visita | +199.0% | 🔴 Rojo |
| 12/06 dic | Osasuna vs Elche | 2.05 / 3.55 / 3.40 | -29.3% / +13.1% / +14.4% | 2.5 (1.91 / 1.87) | -12.5% / +1.3% | -0.5 (1.95 / 1.71) | -32.6% / +12.3% | 46.2% | Visita | +14.4% | 🟡 Amarillo |
| 12/06 dic | Athletic Club vs Real Madrid | 4.70 / 4.30 / 1.65 | +57.3% / +19.0% / -36.1% | 3.5 (2.25 / 1.62) | -28.0% / +10.5% | +0.5 (2.20 / 1.57) | +34.5% / -38.9% | 54.0% | Local | +57.3% | 🟡 Amarillo |
| 12/06 dic | Getafe vs Valencia | 2.50 / 2.95 / 3.15 | -20.8% / -7.9% / +16.8% | 1.5 (1.54 / 2.40) | -29.2% / +29.6% | -0.5 (2.30 / 1.51) | -27.1% / +3.3% | 43.7% | Menos 1.5 | +29.6% | 🟡 Amarillo |
| 12/06 dic | Atlético Madrid vs Real Betis | 1.59 / 4.40 / 5.00 | -39.6% / +53.6% / +35.2% | 3.5 (2.25 / 1.61) | -92.3% / +55.1% | -0.5 (1.53 / 2.30) | -41.9% / +42.5% | 43.4% | Menos 3.5 | +55.1% | 🟡 Amarillo |
| 12/04 dic | Bayern Munich vs SC Paderborn 07 | 1.18 / 7.00 / 9.00 | -45.7% / +102.0% / +126.6% | 3.5 (1.69 / 2.10) | -53.9% / +52.7% | -2.5 (2.20 / 1.57) | -35.7% / +11.2% | 54.1% | Visita | +126.6% | 🔴 Rojo |
| 12/05 dic | 1. FC Union Berlin vs Hamburg SV | 2.40 / 3.30 / 2.70 | +0.7% / +3.7% / -28.1% | 2.5 (1.74 / 2.00) | -16.7% / +4.3% | -0.5 (2.30 / 1.53) | -3.5% / -11.4% | 48.8% | Menos 2.5 | +4.3% | 🟡 Amarillo |
| 12/05 dic | Bayer Leverkusen vs Borussia Mönchengladbach | 1.26 / 6.00 / 7.50 | -34.5% / +56.1% / +65.8% | 3.5 (1.74 / 2.00) | -9.1% / -4.5% | -1.5 (1.67 / 2.00) | -30.2% / +16.2% | 58.4% | Visita | +65.8% | 🔴 Rojo |
| 12/05 dic | FC Augsburg vs FC Cologne | 2.00 / 3.75 / 3.05 | -19.3% / +10.5% / -8.0% | 3.5 (2.05 / 1.71) | -45.9% / +26.2% | -0.5 (1.95 / 1.71) | -21.2% / +2.2% | 54.7% | Menos 3.5 | +26.2% | 🟡 Amarillo |
| 12/05 dic | RB Leipzig vs Mainz | 1.53 / 4.50 / 4.60 | -4.8% / -7.8% / -21.2% | 3.5 (1.77 / 2.00) | +66.3% / -88.0% | -1.5 (2.20 / 1.57) | +29.8% / -35.6% | 52.7% | Más 3.5 | +66.3% | 🟡 Amarillo |
| 12/05 dic | SC Freiburg vs TSG Hoffenheim | 1.80 / 3.90 / 3.60 | -6.5% / +7.1% / -26.0% | 3.5 (2.25 / 1.61) | -49.4% / +24.5% | -0.5 (1.74 / 1.91) | -9.5% / -8.3% | 48.7% | Menos 3.5 | +24.5% | 🟡 Amarillo |
| 12/05 dic | Eintracht Frankfurt vs Werder Bremen | 2.05 / 3.75 / 3.00 | -15.1% / +9.6% / -12.0% | 3.5 (2.00 / 1.77) | -42.1% / +25.7% | -0.5 (2.00 / 1.69) | -17.2% / -1.0% | 55.5% | Menos 3.5 | +25.7% | 🟡 Amarillo |
| 12/06 dic | Schalke 04 vs Borussia Dortmund | 4.50 / 4.00 / 1.61 | +35.3% / +14.8% / -33.8% | 3.5 (2.35 / 1.56) | -73.5% / +38.0% | +0.5 (2.20 / 1.57) | +29.3% / -35.2% | 43.2% | Menos 3.5 | +38.0% | 🟡 Amarillo |
| 12/06 dic | SV Elversberg vs VfB Stuttgart | 3.35 / 4.10 / 1.83 | +12.9% / +11.7% / -28.4% | 3.5 (1.91 / 1.83) | -25.9% / +12.1% | +0.5 (1.87 / 1.80) | +13.9% / -29.7% | 56.0% | Spread local +0.5 | +13.9% | 🟡 Amarillo |
| 12/04 dic | Bologna vs AS Roma | 4.40 / 3.85 / 1.65 | +72.8% / +6.3% / -45.5% | 2.5 (1.65 / 2.20) | +4.3% / -19.5% | +0.5 (2.10 / 1.61) | +40.5% / -46.8% | 61.3% | Local | +72.8% | 🟡 Amarillo |
| 12/05 dic | Monza vs Como | 6.50 / 4.40 / 1.39 | +103.1% / +19.8% / -42.2% | 3.5 (2.20 / 1.65) | -46.0% / +24.1% | +1.5 (1.69 / 2.00) | -1.2% / -17.0% | 49.3% | Local | +103.1% | 🟡 Amarillo |
| 12/05 dic | Frosinone vs Internazionale | 4.80 / 4.90 / 1.48 | +137.1% / +27.5% / -63.7% | 3.5 (1.62 / 2.20) | +13.2% / -33.2% | +1.5 (1.67 / 2.05) | +25.7% / -49.6% | 63.8% | Local | +137.1% | 🟡 Amarillo |
| 12/05 dic | Napoli vs Lecce | 1.30 / 5.00 / 7.50 | -22.8% / +15.1% / +33.2% | 2.5 (1.57 / 2.30) | -5.1% / -8.9% | -1.5 (1.87 / 1.77) | -5.3% / -12.7% | 45.1% | Visita | +33.2% | 🔴 Rojo |
| 12/06 dic | Genoa vs Torino | 2.15 / 3.05 / 3.30 | +21.3% / -24.0% / -38.4% | 2.5 (2.20 / 1.62) | +24.8% / -29.7% | -0.5 (2.10 / 1.62) | +18.5% / -29.2% | 47.0% | Más 2.5 | +24.8% | 🟡 Amarillo |
| 12/06 dic | Lazio vs Atalanta | 1.95 / 3.70 / 3.20 | +19.5% / -21.3% / -43.9% | 3.5 (2.15 / 1.65) | +87.2% / -78.7% | -0.5 (1.91 / 1.74) | +16.9% / -32.5% | 56.6% | Más 3.5 | +87.2% | 🟢 Verde |
| 12/06 dic | Juventus vs Udinese | 1.40 / 4.40 / 6.50 | -23.8% / +12.5% / +29.8% | 2.5 (1.80 / 1.95) | +6.5% / -20.3% | -1.5 (2.15 / 1.59) | -5.5% / -11.0% | 52.1% | Visita | +29.8% | 🔴 Rojo |
| 12/06 dic | AC Milan vs Parma | 1.20 / 6.00 / 10.50 | -26.5% / +27.6% / +83.4% | 3.5 (2.35 / 1.56) | +92.2% / -71.7% | -1.5 (1.61 / 2.10) | -9.7% / -8.1% | 53.4% | Más 3.5 | +92.2% | 🟢 Verde |
| 12/04 dic | Galatasaray vs Caykur Rizespor | 1.37 / 5.25 / 6.00 | -37.7% / +43.8% / +63.0% | 3.5 (1.83 / 1.83) | -2.4% / -14.3% | -1.5 (1.87 / 1.74) | -33.2% / +11.9% | 61.2% | Visita | +63.0% | 🟡 Amarillo |
| 12/05 dic | Konyaspor vs Gaziantep FK | 1.87 / 3.55 / 3.85 | -9.3% / +5.1% / -15.6% | 2.5 (1.77 / 1.91) | -13.1% / -2.9% | -0.5 (1.80 / 1.83) | -12.7% / -5.6% | 47.5% | Empate | +5.1% | 🟡 Amarillo |
| 12/05 dic | Amed SFK vs Alanyaspor | 1.50 / 4.20 / 5.75 | -11.5% / -4.6% / +5.0% | 2.5 (1.65 / 2.05) | +9.9% / -31.9% | -1.5 (2.25 / 1.51) | +16.3% / -26.9% | 54.0% | Spread local -1.5 | +16.3% | 🟡 Amarillo |
| 12/05 dic | Istanbul Basaksehir vs Fenerbahce | 3.45 / 4.00 / 1.83 | +38.5% / +6.6% / -39.1% | 3.5 (2.10 / 1.62) | +52.3% / -55.3% | +0.5 (1.87 / 1.77) | +24.9% / -41.3% | 65.4% | Más 3.5 | +52.3% | 🟢 Verde |
| 12/06 dic | Erzurum BB vs Kocaelispor | 2.50 / 3.00 / 2.85 | -25.4% / -19.6% / +23.5% | 2.5 (2.25 / 1.54) | +16.4% / -25.7% | -0.5 (2.35 / 1.48) | -29.8% / +3.5% | 45.2% | Visita | +23.5% | 🟡 Amarillo |
| 12/06 dic | Besiktas vs Samsunspor | pendiente | — | — | — | — | — | 58.2% | — | — | ⏳ Pendiente |
| 12/06 dic | Genclerbirligi vs Eyupspor | 1.45 / 4.20 / 6.50 | -18.6% / +5.8% / +22.6% | 2.5 (1.77 / 1.91) | -0.1% / -16.8% | -1.5 (2.25 / 1.51) | +1.7% / -17.1% | 47.4% | Visita | +22.6% | 🔴 Rojo |
| 12/06 dic | Trabzonspor vs Çorum FK | 1.43 / 4.70 / 5.75 | -15.3% / +8.2% / +3.1% | 3.5 (2.00 / 1.67) | -5.6% / -12.0% | -1.5 (2.05 / 1.62) | +4.0% / -19.9% | 47.4% | Empate | +8.2% | 🔴 Rojo |
| 12/04 dic | Telstar vs FC Groningen | 2.80 / 3.80 / 2.20 | +13.9% / +3.5% / -29.4% | 3.5 (2.10 / 1.61) | +28.6% / -37.8% | +0.5 (1.61 / 2.05) | +9.1% / -34.2% | 63.3% | Más 3.5 | +28.6% | 🟢 Verde |
| 12/05 dic | Willem II vs Feyenoord Rotterdam | 9.50 / 6.50 / 1.21 | +184.6% / +57.6% / -44.6% | 3.5 (1.83 / 1.83) | -3.8% / -12.8% | +1.5 (2.10 / 1.59) | +13.8% / -27.3% | 54.1% | Local | +184.6% | 🔴 Rojo |
| 12/05 dic | Sparta Rotterdam vs NEC Nijmegen | 3.05 / 3.75 / 2.05 | +15.3% / +5.4% / -30.2% | 3.5 (1.95 / 1.71) | -19.7% / +0.9% | +0.5 (1.69 / 1.95) | +11.4% / -33.5% | 58.5% | Local | +15.3% | 🟡 Amarillo |
| 12/05 dic | AZ Alkmaar vs PSV Eindhoven | 2.70 / 3.80 / 2.25 | -22.1% / -13.8% / +9.0% | 3.5 (1.83 / 1.83) | +18.4% / -35.1% | +0.5 (1.57 / 2.10) | -19.0% / +1.8% | 53.4% | Más 3.5 | +18.4% | 🟡 Amarillo |
| 12/05 dic | Fortuna Sittard vs PEC Zwolle | 2.10 / 3.50 / 3.10 | -28.4% / +20.9% / -2.8% | 2.5 (1.65 / 2.10) | -30.8% / +21.6% | -0.5 (2.00 / 1.65) | -31.8% / +8.4% | 42.7% | Menos 2.5 | +21.6% | 🟡 Amarillo |
| 12/06 dic | Heerenveen vs SC Cambuur | 1.59 / 4.40 / 4.40 | -35.1% / +16.9% / +43.4% | 3.5 (1.83 / 1.83) | +37.0% / -53.7% | -0.5 (1.54 / 2.20) | -37.1% / +30.2% | 65.9% | Visita | +43.4% | 🟡 Amarillo |
| 12/06 dic | Ajax Amsterdam vs FC Utrecht | 1.32 / 5.75 / 6.50 | -33.2% / +55.1% / +46.2% | 3.5 (1.80 / 1.87) | -29.4% / +13.6% | -1.5 (1.77 / 1.83) | -29.7% / +10.5% | 55.6% | Empate | +55.1% | 🟡 Amarillo |
| 12/06 dic | Go Ahead Eagles vs FC Twente | 5.25 / 4.50 / 1.50 | +46.5% / -3.8% / -23.9% | 3.5 (1.83 / 1.80) | +8.1% / -26.1% | +1.5 (1.56 / 2.20) | -23.4% / +11.6% | 42.7% | Local | +46.5% | 🟡 Amarillo |
| 12/06 dic | ADO Den Haag vs Excelsior | 2.35 / 3.45 / 2.75 | +10.3% / -2.5% / -31.8% | 2.5 (1.62 / 2.10) | -7.1% / -10.0% | -0.5 (2.20 / 1.54) | +3.3% / -18.3% | 55.4% | Local | +10.3% | 🟡 Amarillo |
| 12/04 dic | Toulouse vs Paris Saint-Germain | 5.50 / 4.90 / 1.49 | +68.5% / +28.9% / -35.9% | 3.5 (2.05 / 1.71) | -40.2% / +21.4% | +1.5 (1.61 / 2.10) | -8.5% / -9.6% | 49.6% | Local | +68.5% | 🟡 Amarillo |
| 12/05 dic | Lille vs AJ Auxerre | 1.54 / 4.20 / 6.00 | -24.7% / +26.4% / +26.1% | 2.5 (1.80 / 1.95) | -15.4% / +3.5% | -1.5 (2.35 / 1.50) | -16.1% / -3.5% | 45.0% | Empate | +26.4% | 🟡 Amarillo |
| 12/05 dic | AS Monaco vs Angers | 1.26 / 6.00 / 10.00 | -28.3% / +48.3% / +85.1% | 3.5 (2.20 / 1.62) | -30.1% / +10.8% | -1.5 (1.69 / 2.00) | -21.7% / +7.3% | 46.5% | Visita | +85.1% | 🔴 Rojo |
| 12/05 dic | Lens vs Le Havre AC | 1.36 / 5.25 / 7.50 | -21.3% / +20.8% / +42.3% | 3.5 (2.25 / 1.61) | +74.1% / -63.7% | -1.5 (1.87 / 1.77) | -5.0% / -12.9% | 59.9% | Más 3.5 | +74.1% | 🟢 Verde |
| 12/05 dic | Paris FC vs Le Mans | 1.44 / 4.70 / 6.50 | -29.9% / +34.1% / +49.0% | 2.5 (1.61 / 2.25) | -13.8% / +4.3% | -1.5 (2.10 / 1.61) | -22.7% / +1.5% | 51.6% | Visita | +49.0% | 🔴 Rojo |
| 12/05 dic | Strasbourg vs Lorient | 2.05 / 3.40 / 3.60 | -9.3% / +4.5% / -9.9% | 2.5 (1.95 / 1.77) | -4.6% / -9.5% | -0.5 (1.95 / 1.71) | -13.6% / -4.4% | 49.2% | Empate | +4.5% | 🟡 Amarillo |
| 12/06 dic | Troyes vs Lyon | — | — | 2.5 (1.77 / 1.91) | -16.3% / +0.6% | +0.5 (1.83 / 1.80) | +38.3% / -55.8% | 47.7% | Spread local +0.5 | +38.3% | 🟡 Amarillo |
| 12/06 dic | Stade Rennais vs Brest | 2.00 / 3.65 / 3.35 | -39.6% / -4.4% / +46.0% | 2.5 (1.62 / 2.15) | -10.8% / -3.0% | -0.5 (1.91 / 1.71) | -42.3% / +19.6% | 48.1% | Visita | +46.0% | 🟡 Amarillo |
| 12/06 dic | Marseille vs Nice | 1.91 / 3.80 / 3.55 | -26.7% / +0.0% / +25.3% | 2.5 (1.54 / 2.30) | +6.3% / -28.7% | -0.5 (1.83 / 1.80) | -29.6% / +10.9% | 65.9% | Visita | +25.3% | 🟡 Amarillo |
| 12/04 dic | Sporting CP vs Maritimo | 1.15 / 7.00 / 12.00 | -30.9% / +56.5% / +113.1% | 3.5 (2.05 / 1.67) | +18.1% / -29.4% | -2.5 (2.25 / 1.51) | +3.6% / -18.4% | 48.8% | Visita | +113.1% | 🔴 Rojo |
| 12/05 dic | C.D. Nacional vs Benfica | 12.00 / 7.50 / 1.15 | +295.2% / +109.3% / -54.8% | 3.5 (1.91 / 1.74) | -48.6% / +27.2% | +2.5 (1.56 / 2.15) | -5.4% / -15.8% | 52.0% | Local | +295.2% | 🔴 Rojo |
| 12/05 dic | Santa Clara vs FC Porto | 7.00 / 4.20 / 1.43 | +134.0% / +26.4% / -47.7% | 2.5 (1.87 / 1.80) | -8.7% / -7.9% | +1.5 (1.51 / 2.25) | -3.9% / -17.9% | 47.9% | Local | +134.0% | 🟡 Amarillo |
| 12/05 dic | Braga vs Arouca | 1.53 / 3.95 / 5.75 | -49.0% / +61.0% / +48.5% | 2.5 (1.83 / 1.83) | -28.9% / +12.2% | -0.5 (1.48 / 2.35) | -50.7% / +56.5% | 38.7% | Empate | +61.0% | 🟡 Amarillo |
| 12/06 dic | Estrela vs Gil Vicente | 2.55 / 3.20 / 2.65 | -20.5% / -15.7% / +12.5% | 2.5 (2.00 / 1.69) | +14.7% / -27.9% | -0.5 (2.40 / 1.47) | -25.2% / +0.8% | 51.7% | Más 2.5 | +14.7% | 🟡 Amarillo |
| 12/06 dic | Rio Ave vs Casa Pia | 2.10 / 3.20 / 3.35 | -21.4% / -0.8% / +5.7% | 2.5 (1.95 / 1.71) | -4.5% / -12.4% | -0.5 (2.00 / 1.65) | -25.1% / +2.9% | 49.7% | Visita | +5.7% | 🟡 Amarillo |
| 12/06 dic | Estoril vs Vitória de Guimaraes | 3.35 / 3.50 / 2.00 | +0.2% / -16.2% / -7.7% | 2.5 (1.62 / 2.10) | +5.7% / -26.6% | +0.5 (1.71 / 1.91) | -7.7% / -11.9% | 55.5% | Más 2.5 | +5.7% | 🟡 Amarillo |
| 12/06 dic | FC Famalicao vs Académico de Viseu | 1.91 / 3.10 / 4.30 | -30.9% / -16.3% / +58.2% | 2.5 (1.91 / 1.74) | +22.4% / -37.6% | -0.5 (1.83 / 1.80) | -33.6% / +14.8% | 61.1% | Visita | +58.2% | 🟡 Amarillo |
| 12/05 dic | AGF vs Randers FC | 1.53 / 4.30 / 5.25 | -11.7% / +2.4% / -3.7% | 2.5 (1.54 / 2.25) | -7.0% / -10.9% | -1.5 (2.30 / 1.49) | +11.7% / -23.5% | 48.4% | Spread local -1.5 | +11.7% | 🟡 Amarillo |
| 12/06 dic | FC Midtjylland vs Silkeborg IF | pendiente | — | — | — | — | — | 52.9% | — | — | ⏳ Pendiente |
| 12/06 dic | FC Nordsjælland vs Lyngby Boldklub | 1.39 / 5.00 / 6.00 | -18.5% / +12.9% / +13.1% | 3.5 (1.83 / 1.80) | +58.2% / -75.3% | -1.5 (1.91 / 1.71) | -0.7% / -17.8% | 62.4% | Más 3.5 | +58.2% | 🟡 Amarillo |
| 12/06 dic | Brøndby IF vs Odense Boldklub | 1.77 / 3.90 / 3.95 | -34.1% / +15.1% / +31.4% | 2.5 (1.54 / 2.25) | -17.3% / +4.3% | -0.5 (1.69 / 1.95) | -37.1% / +22.6% | 53.4% | Visita | +31.4% | 🟡 Amarillo |
| 12/06 dic | AC Horsens vs F.C. København | 5.50 / 4.10 / 1.53 | +155.5% / +22.8% / -64.0% | 2.5 (1.71 / 1.95) | -14.4% / -2.2% | +0.5 (2.35 / 1.48) | +79.6% / -65.2% | 49.3% | Local | +155.5% | 🟡 Amarillo |
| 12/06 dic | Kalamata vs Levadiakos | 2.40 / 3.15 / 2.85 | -17.1% / -2.1% / -2.1% | 2.5 (2.00 / 1.69) | -5.3% / -11.1% | -0.5 (2.25 / 1.51) | -22.2% / -1.0% | 47.5% | Spread visitante +0.5 | -1.0% | 🔴 Rojo |
| 12/06 dic | Asteras Tripoli vs Kifisia | 2.25 / 3.10 / 3.10 | -11.0% / -2.5% / -10.1% | 2.5 (2.20 / 1.59) | +5.8% / -17.5% | -0.5 (2.15 / 1.57) | -15.0% / -5.0% | 49.2% | Más 2.5 | +5.8% | 🟡 Amarillo |
| 12/06 dic | Panathinaikos vs Aris | 1.38 / 4.90 / 6.50 | -18.9% / +15.4% / +14.0% | 2.5 (1.59 / 2.15) | -11.1% / -5.3% | -1.5 (1.95 / 1.67) | -4.1% / -15.2% | 41.1% | Empate | +15.4% | 🔴 Rojo |
| 12/06 dic | OFI Crete vs Iraklis | 1.87 / 3.45 / 3.85 | -4.4% / -4.7% / -18.3% | 2.5 (1.95 / 1.74) | +5.3% / -19.8% | -0.5 (1.80 / 1.80) | -7.9% / -12.1% | 50.2% | Más 2.5 | +5.3% | 🟡 Amarillo |
| 12/06 dic | PAOK vs Volos NFC | 1.17 / 7.00 / 12.00 | -29.1% / +56.1% / +108.1% | 3.5 (2.05 / 1.65) | -14.6% / -4.0% | -1.5 (1.54 / 2.20) | -19.1% / +4.5% | 41.3% | Visita | +108.1% | 🔴 Rojo |
| 12/06 dic | River Plate vs Independiente | pendiente | — | — | — | — | — | 43.8% | — | — | ⏳ Pendiente |
| 12/06 dic | Rosario Central vs Boca Juniors | pendiente | — | — | — | — | — | 43.5% | — | — | ⏳ Pendiente |

**Resumen:** 5 verdes, 57 amarillos, 17 rojos, 5 pendientes, 0 terminados sin momio.
Único(s) sin valor: AFC Bournemouth–Hull City (mejor EV +45.9%, Visita), Aston Villa–Crystal Palace (mejor EV +2.0%, Empate), Barcelona–Celta Vigo (mejor EV +199.0%, Visita), Bayern Munich–SC Paderborn 07 (mejor EV +126.6%, Visita), Bayer Leverkusen–Borussia Mönchengladbach (mejor EV +65.8%, Visita), Napoli–Lecce (mejor EV +33.2%, Visita), Juventus–Udinese (mejor EV +29.8%, Visita), Genclerbirligi–Eyupspor (mejor EV +22.6%, Visita), Trabzonspor–Çorum FK (mejor EV +8.2%, Empate), Willem II–Feyenoord Rotterdam (mejor EV +184.6%, Local), AS Monaco–Angers (mejor EV +85.1%, Visita), Paris FC–Le Mans (mejor EV +49.0%, Visita), Sporting CP–Maritimo (mejor EV +113.1%, Visita), C.D. Nacional–Benfica (mejor EV +295.2%, Local), Kalamata–Levadiakos (mejor EV -1.0%, Spread visitante +0.5), Panathinaikos–Aris (mejor EV +15.4%, Empate), PAOK–Volos NFC (mejor EV +108.1%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
