# Tabla de momios y valor esperado — Semana 3 (Football AI Agenda)

**Partidos:** 2026-12-04 al 2026-12-06, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-11-30.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-3.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 12/05 dic | Cruz Azul vs Toluca | pendiente | — | — | — | — | — | 61.7% | — | — | ⏳ Pendiente |
| 12/05 dic | Guadalajara vs Monterrey | pendiente | — | — | — | — | — | 51.7% | — | — | ⏳ Pendiente |
| 12/05 dic | Chelsea vs Liverpool | 3.10 / 3.80 / 2.10 | -8.5% / -3.2% / -5.5% | 3.5 (2.20 / 1.65) | -39.1% / +19.0% | +0.5 (1.67 / 2.05) | -8.4% / -7.7% | 46.6% | Menos 3.5 | +19.0% | 🟡 Amarillo |
| 12/05 dic | AFC Bournemouth vs Hull City | 1.40 / 5.00 / 7.00 | -25.7% / +37.5% / +36.1% | 2.5 (1.59 / 2.30) | -19.9% / +14.0% | -1.5 (2.00 / 1.69) | -19.1% / +0.6% | 45.0% | Empate | +37.5% | 🟡 Amarillo |
| 12/05 dic | Aston Villa vs Crystal Palace | 1.62 / 4.20 / 4.80 | -8.9% / +2.0% / -5.8% | 2.5 (1.57 / 2.35) | +1.8% / -17.2% | -0.5 (1.57 / 2.20) | -11.9% / -3.4% | 56.1% | Empate | +2.0% | 🔴 Rojo |
| 12/05 dic | Leeds United vs Ipswich Town | 1.50 / 4.40 / 6.00 | -19.4% / +18.1% / +16.6% | 2.5 (1.69 / 2.15) | -11.5% / +2.4% | -1.5 (2.30 / 1.53) | -4.2% / -10.9% | 46.2% | Empate | +18.1% | 🟡 Amarillo |
| 12/05 dic | Manchester United vs Coventry City | 1.48 / 4.80 / 5.75 | -52.5% / +23.6% / +142.0% | 3.5 (2.15 / 1.67) | +11.3% / -19.6% | -1.5 (2.15 / 1.61) | -42.7% / +17.8% | 57.7% | Visita | +142.0% | 🟡 Amarillo |
| 12/05 dic | Nottingham Forest vs Brighton & Hove Albion | 2.80 / 3.45 / 2.45 | +20.4% / +13.1% / -40.7% | 2.5 (1.77 / 2.00) | -21.4% / +11.2% | +0.5 (1.53 / 2.30) | +15.7% / -44.3% | 45.1% | Local | +20.4% | 🟡 Amarillo |
| 12/05 dic | Brentford vs Manchester City | 3.50 / 3.85 / 1.95 | +102.8% / -7.8% / -64.7% | 3.5 (2.30 / 1.61) | -19.2% / +4.2% | +0.5 (1.83 / 1.83) | +50.2% / -66.8% | 45.5% | Local | +102.8% | 🟡 Amarillo |
| 12/06 dic | Everton vs Fulham | 2.40 / 3.40 / 2.90 | -11.9% / +10.8% / -11.0% | 2.5 (1.91 / 1.87) | -13.6% / +2.4% | -0.5 (2.25 / 1.56) | -17.4% / -1.5% | 46.4% | Empate | +10.8% | 🟡 Amarillo |
| 12/06 dic | Newcastle United vs Sunderland | 1.87 / 3.65 / 4.00 | -16.0% / +28.7% / -20.7% | 2.5 (1.77 / 2.00) | -28.1% / +18.8% | -0.5 (1.80 / 1.87) | -19.2% / +3.0% | 39.4% | Empate | +28.7% | 🟡 Amarillo |
| 12/06 dic | Tottenham Hotspur vs Arsenal | 3.55 / 3.50 / 2.00 | +62.2% / +21.2% / -60.6% | 2.5 (1.83 / 1.91) | -24.9% / +12.7% | +0.5 (1.74 / 1.91) | +39.8% / -62.4% | 39.5% | Local | +62.2% | 🟡 Amarillo |
| 12/04 dic | Alavés vs Espanyol | 1.91 / 3.45 / 4.10 | -35.1% / +19.9% / +28.1% | 2.5 (2.00 / 1.77) | -16.3% / +2.9% | -0.5 (1.83 / 1.83) | -37.7% / +21.0% | 42.4% | Visita | +28.1% | 🟡 Amarillo |
| 12/05 dic | Racing Santander vs Deportivo | 2.30 / 3.70 / 2.85 | +13.2% / +2.8% / -34.5% | 3.5 (2.30 / 1.59) | -27.5% / +8.8% | -0.5 (2.15 / 1.59) | +5.8% / -19.4% | 54.0% | Local | +13.2% | 🟡 Amarillo |
| 12/05 dic | Rayo Vallecano vs Levante | 1.83 / 3.80 / 4.00 | -27.5% / +37.0% / -2.5% | 2.5 (1.71 / 2.05) | -29.8% / +21.0% | -0.5 (1.71 / 1.95) | -32.2% / +18.0% | 41.8% | Empate | +37.0% | 🟡 Amarillo |
| 12/05 dic | Villarreal vs Real Sociedad | 1.74 / 4.30 / 4.00 | -26.2% / +24.1% / +15.0% | 3.5 (2.05 / 1.74) | -32.4% / +16.7% | -0.5 (1.69 / 2.00) | -28.4% / +15.2% | 56.6% | Empate | +24.1% | 🟡 Amarillo |
| 12/05 dic | Barcelona vs Celta Vigo | 1.11 / 11.00 / 16.00 | -37.8% / +178.3% / +200.1% | 4.5 (2.20 / 1.65) | -70.1% / +42.2% | -2.5 (1.74 / 1.91) | -36.3% / +21.0% | 46.5% | Visita | +200.1% | 🔴 Rojo |
| 12/06 dic | Osasuna vs Elche | 2.05 / 3.55 / 3.40 | -29.4% / +14.5% / +13.2% | 2.5 (1.91 / 1.87) | -13.9% / +2.7% | -0.5 (1.95 / 1.71) | -32.7% / +12.4% | 45.5% | Empate | +14.5% | 🟡 Amarillo |
| 12/06 dic | Athletic Club vs Real Madrid | 4.70 / 4.30 / 1.65 | +57.6% / +20.3% / -36.7% | 3.5 (2.25 / 1.62) | -35.2% / +15.7% | +0.5 (2.20 / 1.57) | +35.3% / -39.5% | 53.1% | Local | +57.6% | 🟡 Amarillo |
| 12/06 dic | Getafe vs Valencia | 2.40 / 3.00 / 3.30 | -21.9% / -7.5% / +20.9% | 1.5 (1.54 / 2.40) | -21.7% / +18.1% | -0.5 (2.25 / 1.54) | -26.8% / +3.9% | 45.4% | Visita | +20.9% | 🟡 Amarillo |
| 12/06 dic | Atlético Madrid vs Real Betis | 1.59 / 4.40 / 5.00 | -39.9% / +55.5% / +34.1% | 3.5 (2.25 / 1.61) | -93.5% / +55.9% | -0.5 (1.53 / 2.30) | -42.3% / +43.0% | 42.8% | Menos 3.5 | +55.9% | 🟡 Amarillo |
| 12/04 dic | Bayern Munich vs SC Paderborn 07 | 1.17 / 7.50 / 9.50 | -46.0% / +116.4% / +139.1% | 3.5 (1.65 / 2.15) | -55.1% / +56.4% | -2.5 (2.15 / 1.61) | -37.1% / +13.6% | 54.1% | Visita | +139.1% | 🔴 Rojo |
| 12/05 dic | 1. FC Union Berlin vs Hamburg SV | 2.40 / 3.30 / 2.70 | +0.7% / +3.7% / -28.1% | 2.5 (1.74 / 2.00) | -16.7% / +4.3% | -0.5 (2.30 / 1.53) | -3.5% / -11.4% | 48.8% | Menos 2.5 | +4.3% | 🟡 Amarillo |
| 12/05 dic | Bayer Leverkusen vs Borussia Mönchengladbach | 1.26 / 6.00 / 7.50 | -34.5% / +56.1% / +65.8% | 3.5 (1.74 / 2.00) | -9.1% / -4.5% | -1.5 (1.67 / 2.00) | -30.2% / +16.2% | 58.4% | Visita | +65.8% | 🔴 Rojo |
| 12/05 dic | FC Augsburg vs FC Cologne | 2.00 / 3.75 / 3.05 | -19.3% / +10.5% / -8.0% | 3.5 (2.05 / 1.71) | -45.9% / +26.2% | -0.5 (1.95 / 1.71) | -21.2% / +2.2% | 54.7% | Menos 3.5 | +26.2% | 🟡 Amarillo |
| 12/05 dic | RB Leipzig vs Mainz | 1.53 / 4.50 / 4.60 | -4.8% / -7.8% / -21.2% | 3.5 (1.77 / 2.00) | +66.3% / -88.0% | -1.5 (2.20 / 1.57) | +29.8% / -35.6% | 52.7% | Más 3.5 | +66.3% | 🟡 Amarillo |
| 12/05 dic | SC Freiburg vs TSG Hoffenheim | 1.83 / 3.80 / 3.45 | -4.7% / +4.4% / -29.0% | 3.5 (2.25 / 1.59) | -49.4% / +23.1% | -0.5 (1.80 / 1.87) | -6.5% / -10.2% | 48.7% | Menos 3.5 | +23.1% | 🟡 Amarillo |
| 12/05 dic | Eintracht Frankfurt vs Werder Bremen | 2.05 / 3.75 / 3.00 | -15.1% / +9.6% / -12.0% | 3.5 (2.00 / 1.77) | -42.1% / +25.7% | -0.5 (2.00 / 1.69) | -17.2% / -1.0% | 55.5% | Menos 3.5 | +25.7% | 🟡 Amarillo |
| 12/06 dic | Schalke 04 vs Borussia Dortmund | 4.40 / 3.90 / 1.65 | +32.3% / +11.9% / -32.1% | 2.5 (1.56 / 2.35) | -26.0% / +23.2% | +0.5 (2.10 / 1.61) | +23.4% / -33.8% | 43.2% | Local | +32.3% | 🟡 Amarillo |
| 12/06 dic | SV Elversberg vs VfB Stuttgart | 3.35 / 4.10 / 1.83 | +12.9% / +11.7% / -28.4% | 3.5 (1.91 / 1.83) | -25.9% / +12.1% | +0.5 (1.87 / 1.80) | +13.9% / -29.7% | 56.0% | Spread local +0.5 | +13.9% | 🟡 Amarillo |
| 12/04 dic | Bologna vs AS Roma | 4.40 / 3.85 / 1.65 | +78.0% / +7.2% / -47.9% | 2.5 (1.65 / 2.20) | +2.8% / -17.5% | +0.5 (2.10 / 1.61) | +43.5% / -49.1% | 60.7% | Local | +78.0% | 🟡 Amarillo |
| 12/05 dic | Monza vs Como | 6.50 / 4.40 / 1.39 | +106.5% / +23.0% / -43.9% | 3.5 (2.20 / 1.65) | -53.1% / +29.5% | +1.5 (1.69 / 2.00) | +0.9% / -19.5% | 49.1% | Local | +106.5% | 🟡 Amarillo |
| 12/05 dic | Frosinone vs Internazionale | 4.60 / 4.90 / 1.50 | +132.6% / +26.5% / -64.6% | 3.5 (1.65 / 2.15) | +11.7% / -31.0% | +1.5 (1.62 / 2.10) | +24.1% / -50.4% | 63.0% | Local | +132.6% | 🟡 Amarillo |
| 12/05 dic | Napoli vs Lecce | 1.30 / 5.00 / 7.50 | -22.0% / +13.2% / +31.1% | 2.5 (1.59 / 2.30) | -4.8% / -7.9% | -1.5 (1.87 / 1.77) | -3.5% / -14.4% | 42.7% | Visita | +31.1% | 🔴 Rojo |
| 12/06 dic | Genoa vs Torino | 2.20 / 3.10 / 3.20 | +25.0% / -23.4% / -40.9% | 2.5 (2.20 / 1.62) | +24.7% / -29.6% | -0.5 (2.10 / 1.61) | +19.3% / -30.7% | 46.2% | Local | +25.0% | 🟡 Amarillo |
| 12/06 dic | Lazio vs Atalanta | 1.87 / 3.70 / 3.50 | +16.2% / -23.7% / -39.7% | 3.5 (2.30 / 1.57) | +120.7% / -93.6% | -0.5 (1.83 / 1.83) | +14.0% / -30.6% | 58.1% | Más 3.5 | +120.7% | 🟢 Verde |
| 12/06 dic | Juventus vs Udinese | 1.40 / 4.40 / 6.50 | -22.9% / +11.5% / +27.5% | 2.5 (1.80 / 1.95) | +6.2% / -19.9% | -1.5 (2.15 / 1.59) | -4.0% / -12.1% | 51.2% | Visita | +27.5% | 🔴 Rojo |
| 12/06 dic | AC Milan vs Parma | 1.20 / 6.00 / 10.50 | -25.9% / +25.6% / +81.6% | 3.5 (2.35 / 1.56) | +101.0% / -77.5% | -1.5 (1.61 / 2.10) | -7.9% / -10.5% | 52.5% | Más 3.5 | +101.0% | 🟢 Verde |
| 12/04 dic | Galatasaray vs Caykur Rizespor | pendiente | — | — | — | — | — | 58.6% | — | — | ⏳ Pendiente |
| 12/05 dic | Konyaspor vs Gaziantep FK | 1.87 / 3.55 / 3.85 | -9.6% / +5.9% / -16.0% | 2.5 (1.77 / 1.91) | -14.3% / -1.6% | -0.5 (1.80 / 1.83) | -13.0% / -5.3% | 46.9% | Empate | +5.9% | 🟡 Amarillo |
| 12/05 dic | Amed SFK vs Alanyaspor | 1.50 / 4.20 / 5.75 | -11.7% / -4.1% / +5.1% | 2.5 (1.65 / 2.05) | +8.9% / -30.6% | -1.5 (2.25 / 1.51) | +15.6% / -26.4% | 53.3% | Spread local -1.5 | +15.6% | 🟡 Amarillo |
| 12/05 dic | Istanbul Basaksehir vs Fenerbahce | 3.40 / 4.00 / 1.87 | +37.4% / +7.3% / -38.7% | 3.5 (2.10 / 1.61) | +45.8% / -50.9% | +0.5 (1.83 / 1.80) | +23.3% / -41.0% | 64.9% | Más 3.5 | +45.8% | 🟢 Verde |
| 12/06 dic | Erzurum BB vs Kocaelispor | 2.50 / 3.00 / 2.85 | -25.1% / -18.2% / +21.9% | 2.5 (2.25 / 1.54) | +14.2% / -24.1% | -0.5 (2.35 / 1.48) | -29.6% / +3.4% | 44.9% | Visita | +21.9% | 🟡 Amarillo |
| 12/06 dic | Besiktas vs Samsunspor | pendiente | — | — | — | — | — | 59.2% | — | — | ⏳ Pendiente |
| 12/06 dic | Genclerbirligi vs Eyupspor | 1.45 / 4.20 / 6.50 | -18.9% / +6.6% / +22.6% | 2.5 (1.77 / 1.91) | -1.6% / -15.3% | -1.5 (2.25 / 1.51) | +0.7% / -16.4% | 46.9% | Visita | +22.6% | 🔴 Rojo |
| 12/06 dic | Trabzonspor vs Çorum FK | pendiente | — | — | — | — | — | 47.1% | — | — | ⏳ Pendiente |
| 12/04 dic | Telstar vs FC Groningen | 2.80 / 3.80 / 2.20 | +13.9% / +3.5% / -29.4% | 3.5 (2.10 / 1.61) | +28.6% / -37.8% | +0.5 (1.61 / 2.05) | +9.1% / -34.2% | 63.3% | Más 3.5 | +28.6% | 🟢 Verde |
| 12/05 dic | Willem II vs Feyenoord Rotterdam | 9.50 / 6.50 / 1.21 | +184.6% / +57.6% / -44.6% | 3.5 (1.83 / 1.83) | -3.8% / -12.8% | +1.5 (2.10 / 1.59) | +13.8% / -27.3% | 54.1% | Local | +184.6% | 🔴 Rojo |
| 12/05 dic | Sparta Rotterdam vs NEC Nijmegen | 2.95 / 3.75 / 2.10 | +11.6% / +5.4% / -28.5% | 3.5 (1.95 / 1.71) | -19.7% / +0.9% | +0.5 (1.67 / 2.00) | +9.9% / -31.9% | 58.5% | Local | +11.6% | 🟡 Amarillo |
| 12/05 dic | AZ Alkmaar vs PSV Eindhoven | 2.70 / 3.80 / 2.25 | -22.1% / -13.8% / +9.0% | 3.5 (1.83 / 1.83) | +18.4% / -35.1% | +0.5 (1.57 / 2.10) | -19.0% / +1.8% | 53.4% | Más 3.5 | +18.4% | 🟡 Amarillo |
| 12/05 dic | Fortuna Sittard vs PEC Zwolle | 2.10 / 3.50 / 3.10 | -28.4% / +20.9% / -2.8% | 2.5 (1.65 / 2.10) | -30.8% / +21.6% | -0.5 (2.00 / 1.65) | -31.8% / +8.4% | 42.7% | Menos 2.5 | +21.6% | 🟡 Amarillo |
| 12/06 dic | Heerenveen vs SC Cambuur | 1.59 / 4.40 / 4.40 | -35.1% / +16.9% / +43.4% | 3.5 (1.83 / 1.83) | +37.0% / -53.7% | -0.5 (1.54 / 2.20) | -37.1% / +30.2% | 65.9% | Visita | +43.4% | 🟡 Amarillo |
| 12/06 dic | Ajax Amsterdam vs FC Utrecht | 1.32 / 5.75 / 6.50 | -33.2% / +55.1% / +46.2% | 3.5 (1.80 / 1.87) | -29.4% / +13.6% | -1.5 (1.77 / 1.83) | -29.7% / +10.5% | 55.6% | Empate | +55.1% | 🟡 Amarillo |
| 12/06 dic | Go Ahead Eagles vs FC Twente | 5.25 / 4.50 / 1.50 | +46.5% / -3.8% / -23.9% | 3.5 (1.83 / 1.80) | +8.1% / -26.1% | +1.5 (1.56 / 2.20) | -23.4% / +11.6% | 42.7% | Local | +46.5% | 🟡 Amarillo |
| 12/06 dic | ADO Den Haag vs Excelsior | 2.35 / 3.45 / 2.75 | +10.3% / -2.5% / -31.8% | 2.5 (1.62 / 2.10) | -7.1% / -10.0% | -0.5 (2.20 / 1.54) | +3.3% / -18.3% | 55.4% | Local | +10.3% | 🟡 Amarillo |
| 12/04 dic | Toulouse vs Paris Saint-Germain | 5.50 / 4.90 / 1.49 | +68.5% / +28.9% / -35.9% | 3.5 (2.05 / 1.71) | -40.2% / +21.4% | +1.5 (1.61 / 2.15) | -8.5% / -7.4% | 49.6% | Local | +68.5% | 🟡 Amarillo |
| 12/05 dic | Lille vs AJ Auxerre | 1.56 / 4.10 / 5.75 | -23.9% / +23.3% / +20.8% | 2.5 (1.80 / 1.95) | -15.4% / +3.5% | -0.5 (1.50 / 2.35) | -26.6% / +20.1% | 45.0% | Empate | +23.3% | 🟡 Amarillo |
| 12/05 dic | AS Monaco vs Angers | 1.28 / 5.75 / 9.00 | -27.5% / +42.1% / +66.6% | 3.5 (2.20 / 1.61) | -30.1% / +9.5% | -1.5 (1.71 / 1.91) | -20.6% / +2.4% | 46.5% | Visita | +66.6% | 🔴 Rojo |
| 12/05 dic | Lens vs Le Havre AC | 1.39 / 4.90 / 7.00 | -19.2% / +12.7% / +32.9% | 3.5 (2.25 / 1.56) | +74.1% / -64.8% | -1.5 (1.95 / 1.69) | -0.8% / -16.9% | 59.9% | Más 3.5 | +74.1% | 🟢 Verde |
| 12/05 dic | Paris FC vs Le Mans | 1.43 / 4.60 / 6.50 | -30.4% / +31.3% / +49.0% | 2.5 (1.59 / 2.25) | -14.8% / +4.3% | -1.5 (2.05 / 1.61) | -24.6% / +1.5% | 51.6% | Visita | +49.0% | 🔴 Rojo |
| 12/05 dic | Strasbourg vs Lorient | 2.05 / 3.35 / 3.55 | -9.3% / +3.0% / -11.2% | 2.5 (1.95 / 1.77) | -4.6% / -9.5% | -0.5 (1.95 / 1.69) | -13.6% / -5.8% | 49.2% | Empate | +3.0% | 🟡 Amarillo |
| 12/06 dic | Troyes vs Lyon | — | — | 2.5 (1.77 / 1.91) | -16.3% / +0.6% | +0.5 (1.83 / 1.80) | +38.3% / -55.8% | 47.7% | Spread local +0.5 | +38.3% | 🟡 Amarillo |
| 12/06 dic | Stade Rennais vs Brest | 2.00 / 3.65 / 3.40 | -39.6% / -4.4% / +48.2% | 2.5 (1.62 / 2.15) | -10.8% / -3.0% | -0.5 (1.91 / 1.71) | -42.3% / +19.6% | 48.1% | Visita | +48.2% | 🟡 Amarillo |
| 12/06 dic | Marseille vs Nice | 1.91 / 3.80 / 3.55 | -26.7% / +0.0% / +25.3% | 2.5 (1.54 / 2.30) | +6.3% / -28.7% | -0.5 (1.83 / 1.80) | -29.6% / +10.9% | 65.9% | Visita | +25.3% | 🟡 Amarillo |
| 12/04 dic | Sporting CP vs Maritimo | 1.15 / 7.00 / 12.00 | -31.5% / +58.5% / +115.4% | 3.5 (2.05 / 1.67) | +16.9% / -28.4% | -2.5 (2.25 / 1.51) | +1.4% / -16.9% | 50.0% | Visita | +115.4% | 🔴 Rojo |
| 12/05 dic | C.D. Nacional vs Benfica (Bet 365) | 13.00 / 6.50 / 1.15 | +427.0% / +86.1% / -64.6% | — | — | — | — | 57.7% | Local | +427.0% | 🔴 Rojo |
| 12/05 dic | Santa Clara vs FC Porto | 7.00 / 4.20 / 1.43 | +128.4% / +22.6% / -45.2% | 2.5 (1.87 / 1.80) | -6.0% / -10.5% | +1.5 (1.51 / 2.25) | -6.5% / -14.1% | 48.3% | Local | +128.4% | 🟡 Amarillo |
| 12/05 dic | Braga vs Arouca (Bet 365) | 1.46 / 4.00 / 6.25 | -53.0% / +48.8% / +91.4% | — | — | — | — | 39.8% | Visita | +91.4% | 🟡 Amarillo |
| 12/06 dic | Estrela vs Gil Vicente | 2.55 / 3.20 / 2.65 | -22.3% / -18.7% / +17.0% | 2.5 (2.00 / 1.69) | +18.7% / -31.3% | -0.5 (2.40 / 1.47) | -26.9% / +1.9% | 51.8% | Más 2.5 | +18.7% | 🟡 Amarillo |
| 12/06 dic | Rio Ave vs Casa Pia (Bet 365) | 2.05 / 3.30 / 3.40 | -28.8% / -3.8% / +22.9% | — | — | — | — | 51.8% | Visita | +22.9% | 🟡 Amarillo |
| 12/06 dic | Estoril vs Vitória de Guimaraes | 3.35 / 3.50 / 2.00 | -1.8% / -19.1% / -4.9% | 2.5 (1.62 / 2.10) | +8.4% / -30.1% | +0.5 (1.71 / 1.91) | -10.1% / -9.2% | 55.5% | Más 2.5 | +8.4% | 🟡 Amarillo |
| 12/06 dic | FC Famalicao vs Académico de Viseu (Bet 365) | 1.76 / 3.50 / 4.00 | -17.1% / -6.1% / +4.3% | — | — | — | — | 62.5% | Visita | +4.3% | 🟡 Amarillo |
| 12/05 dic | AGF vs Randers FC | 1.53 / 4.30 / 5.25 | -12.1% / +3.1% / -3.2% | 3.5 (2.30 / 1.51) | -4.7% / -11.4% | -1.5 (2.30 / 1.49) | +10.8% / -22.9% | 48.6% | Spread local -1.5 | +10.8% | 🟡 Amarillo |
| 12/06 dic | FC Midtjylland vs Silkeborg IF | pendiente | — | — | — | — | — | 53.2% | — | — | ⏳ Pendiente |
| 12/06 dic | FC Nordsjælland vs Lyngby Boldklub | pendiente | — | — | — | — | — | 64.4% | — | — | ⏳ Pendiente |
| 12/06 dic | Brøndby IF vs Odense Boldklub | pendiente | — | — | — | — | — | 53.5% | — | — | ⏳ Pendiente |
| 12/06 dic | AC Horsens vs F.C. København | 5.50 / 4.10 / 1.53 | +153.3% / +23.3% / -63.6% | 2.5 (1.74 / 1.95) | -13.2% / -2.1% | +0.5 (2.35 / 1.48) | +78.9% / -64.8% | 49.4% | Local | +153.3% | 🟡 Amarillo |
| 12/06 dic | Kalamata vs Levadiakos | 2.40 / 3.15 / 2.85 | -17.1% / -2.1% / -2.1% | 2.5 (2.00 / 1.69) | -5.3% / -11.1% | -0.5 (2.25 / 1.51) | -22.2% / -1.0% | 47.5% | Spread visitante +0.5 | -1.0% | 🔴 Rojo |
| 12/06 dic | Asteras Tripoli vs Kifisia | 2.25 / 3.10 / 3.10 | -11.0% / -2.5% / -10.1% | 2.5 (2.20 / 1.59) | +5.8% / -17.5% | -0.5 (2.15 / 1.57) | -15.0% / -5.0% | 49.2% | Más 2.5 | +5.8% | 🟡 Amarillo |
| 12/06 dic | Panathinaikos vs Aris | 1.36 / 5.00 / 7.00 | -19.7% / +17.8% / +22.8% | 2.5 (1.57 / 2.20) | -12.1% / -3.1% | -1.5 (1.95 / 1.69) | -4.1% / -14.0% | 41.1% | Visita | +22.8% | 🔴 Rojo |
| 12/06 dic | OFI Crete vs Iraklis | 1.87 / 3.45 / 3.85 | -4.4% / -4.7% / -18.3% | 2.5 (1.95 / 1.74) | +5.3% / -19.8% | -0.5 (1.80 / 1.80) | -7.9% / -12.1% | 50.2% | Más 2.5 | +5.3% | 🟡 Amarillo |
| 12/06 dic | PAOK vs Volos NFC | 1.17 / 7.00 / 12.00 | -29.1% / +56.1% / +108.1% | 3.5 (2.05 / 1.65) | -14.6% / -4.0% | -1.5 (1.54 / 2.20) | -19.1% / +4.5% | 41.3% | Visita | +108.1% | 🔴 Rojo |
| 12/06 dic | River Plate vs Independiente | pendiente | — | — | — | — | — | 43.8% | — | — | ⏳ Pendiente |
| 12/06 dic | Rosario Central vs Boca Juniors | pendiente | — | — | — | — | — | 43.5% | — | — | ⏳ Pendiente |

**Resumen:** 5 verdes, 54 amarillos, 15 rojos, 10 pendientes, 0 terminados sin momio.
Único(s) sin valor: Aston Villa–Crystal Palace (mejor EV +2.0%, Empate), Barcelona–Celta Vigo (mejor EV +200.1%, Visita), Bayern Munich–SC Paderborn 07 (mejor EV +139.1%, Visita), Bayer Leverkusen–Borussia Mönchengladbach (mejor EV +65.8%, Visita), Napoli–Lecce (mejor EV +31.1%, Visita), Juventus–Udinese (mejor EV +27.5%, Visita), Genclerbirligi–Eyupspor (mejor EV +22.6%, Visita), Willem II–Feyenoord Rotterdam (mejor EV +184.6%, Local), AS Monaco–Angers (mejor EV +66.6%, Visita), Paris FC–Le Mans (mejor EV +49.0%, Visita), Sporting CP–Maritimo (mejor EV +115.4%, Visita), C.D. Nacional–Benfica (mejor EV +427.0%, Local), Kalamata–Levadiakos (mejor EV -1.0%, Spread visitante +0.5), Panathinaikos–Aris (mejor EV +22.8%, Visita), PAOK–Volos NFC (mejor EV +108.1%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
