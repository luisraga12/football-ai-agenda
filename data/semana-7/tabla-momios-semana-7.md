# Tabla de momios y valor esperado — Semana 7 (Football AI Agenda)

**Partidos:** 2027-01-01 al 2027-01-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-30.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | Leeds United vs Everton | 1.80 / 3.65 / 4.60 | +0.6% / -6.1% / -15.3% | 2.5 (2.05 / 1.77) | +9.3% / -17.4% | -0.5 (1.71 / 2.00) | -4.2% / -11.7% | 44.9% | Córners más 9.5 | +13.9% | 🟡 Amarillo |
| 2027-01-02 | AFC Bournemouth vs Aston Villa | 2.20 / 3.75 / 3.05 | -38.6% / -17.1% / +52.5% | 2.5 (1.62 / 2.30) | +0.4% / -12.2% | -0.5 (2.10 / 1.65) | -41.4% / +18.6% | 42.6% | Visita | +52.5% | 🟡 Amarillo |
| 2027-01-02 | Arsenal vs Ipswich Town | 1.20 / 7.50 / 13.00 | -14.7% / +41.4% / +30.9% | 3.5 (2.15 / 1.69) | -21.1% / +6.9% | -2.5 (2.30 / 1.54) | -0.6% / -12.5% | 41.3% | Empate | +41.4% | 🔴 Rojo |
| 2027-01-02 | Brentford vs Crystal Palace | 1.65 / 4.30 / 4.80 | -36.2% / +25.4% / +53.9% | 3.5 (2.35 / 1.59) | -34.0% / +14.2% | -0.5 (1.59 / 2.20) | -38.4% / +34.7% | 55.0% | Córners menos 9.5 | +81.5% | 🟢 Verde |
| 2027-01-02 | Brighton & Hove Albion vs Manchester United | 1.67 / 4.30 / 4.60 | -12.7% / +12.7% / -1.6% | 3.5 (2.30 / 1.62) | -28.3% / +11.9% | -0.5 (1.61 / 2.15) | -15.9% / +2.4% | 48.6% | Córners más 9.5 | +14.5% | 🟡 Amarillo |
| 2027-01-02 | Liverpool vs Coventry City | 1.26 / 6.50 / 9.50 | -24.2% / +64.4% / +39.6% | 3.5 (1.91 / 1.91) | -52.0% / +43.0% | -1.5 (1.65 / 2.15) | -39.9% / +36.4% | 52.4% | Total 1.5 menos | +83.9% | 🟡 Amarillo |
| 2027-01-02 | Nottingham Forest vs Fulham | 1.95 / 3.50 / 4.10 | +3.4% / -1.7% / -22.3% | 2.5 (2.05 / 1.77) | +2.4% / -11.4% | -0.5 (1.87 / 1.83) | -1.0% / -13.8% | 47.1% | Córners menos 9.5 | +24.0% | 🟡 Amarillo |
| 2027-01-02 | Sunderland vs Hull City | 2.05 / 3.30 / 3.95 | +4.4% / -8.3% / -16.0% | 2.5 (2.25 / 1.67) | +24.8% / -25.7% | -0.5 (1.95 / 1.77) | -0.5% / -13.2% | 54.2% | Más 2.5 | +24.8% | 🟡 Amarillo |
| 2027-01-02 | Espanyol vs Barcelona | 14.00 / 8.00 / 1.17 | +107.4% / +105.6% / -30.6% | 3.5 (1.71 / 2.05) | -80.8% / +82.0% | +2.5 (1.65 / 2.10) | -7.5% / -8.1% | 46.0% | Total 1.5 menos | +232.4% | 🟡 Amarillo |
| 2027-01-02 | Levante vs Valencia | 2.60 / 3.35 / 2.75 | -24.0% / -3.6% / +15.5% | 2.5 (1.95 / 1.87) | +2.7% / -11.4% | -0.5 (2.45 / 1.49) | -28.4% / +5.3% | 51.4% | Visita | +15.5% | 🟡 Amarillo |
| 2027-01-02 | Rayo Vallecano vs Atlético Madrid | 4.80 / 4.00 / 1.69 | -10.0% / -6.5% / -2.2% | 2.5 (1.71 / 2.10) | +16.5% / -32.7% | +0.5 (2.10 / 1.65) | -11.5% / -4.8% | 64.4% | Total 3.5 más | +95.4% | 🟢 Verde |
| 2027-01-02 | Real Sociedad vs Osasuna | 1.65 / 4.20 / 4.90 | -16.4% / +14.6% / +7.2% | 2.5 (1.62 / 2.30) | -8.8% / +0.9% | -0.5 (1.59 / 2.20) | -19.3% / +8.2% | 55.5% | Empate | +14.6% | 🟡 Amarillo |
| 2027-01-02 | AS Monaco vs Nice | 1.95 / 3.80 / 3.60 | -2.3% / +0.3% / -15.2% | 2.5 (1.62 / 2.20) | +3.4% / -20.0% | -0.5 (1.83 / 1.80) | -8.3% / -10.1% | 61.6% | Total 3.5 más | +36.4% | 🟡 Amarillo |
| 2027-01-02 | Brest vs Marseille | 2.65 / 3.70 / 2.55 | +1.5% / +11.6% / -19.6% | 2.5 (1.67 / 2.20) | -13.8% / +6.2% | +0.5 (1.51 / 2.40) | +3.6% / -24.3% | 52.2% | Total 1.5 menos | +31.1% | 🟡 Amarillo |
| 2027-01-02 | Lorient vs AJ Auxerre | 1.71 / 3.70 / 4.90 | -14.7% / +14.0% / -4.7% | 2.5 (2.00 / 1.77) | -11.3% / -1.6% | -0.5 (1.65 / 2.05) | -18.2% / +3.0% | 41.7% | Total 1.5 menos | +79.3% | 🟡 Amarillo |
| 2027-01-02 | Toulouse vs Angers | 1.50 / 4.50 / 5.75 | -6.2% / +1.1% / -13.8% | 2.5 (1.61 / 2.25) | +2.0% / -17.9% | -1.5 (2.25 / 1.56) | +6.6% / -18.2% | 54.2% | Total 3.5 más | +31.2% | 🟡 Amarillo |
| 2027-01-02 | Troyes vs Stade Rennais | 3.50 / 3.80 / 1.95 | -25.6% / -6.4% / +5.7% | 2.5 (1.57 / 2.30) | +5.5% / -24.4% | +0.5 (1.77 / 1.87) | -18.8% / +1.2% | 64.0% | Total 3.5 más | +63.8% | 🟢 Verde |
| 2027-01-02 | AS Roma vs Frosinone | 1.43 / 5.25 / 5.25 | -4.5% / +8.5% / -33.0% | 4.5 (2.25 / 1.65) | +71.2% / -60.6% | -1.5 (1.95 / 1.77) | -13.5% / -1.5% | 67.0% | Más 4.5 | +71.2% | 🟢 Verde |
| 2027-01-02 | Cagliari vs Genoa | 2.65 / 2.90 / 2.75 | -18.4% / +5.1% / -9.3% | 2.5 (2.45 / 1.54) | -0.9% / -8.3% | -0.5 (2.55 / 1.45) | -21.5% / +0.7% | 40.3% | Total 1.5 menos | +95.2% | 🟢 Verde |
| 2027-01-02 | Fiorentina vs Lazio | 3.25 / 3.70 / 2.00 | +3.5% / -13.5% / -10.5% | 2.5 (1.59 / 2.35) | +1.9% / -15.8% | +0.5 (1.77 / 1.95) | -2.3% / -12.6% | 51.1% | Total 3.5 más | +34.2% | 🟡 Amarillo |
| 2027-01-02 | Monza vs AC Milan | 4.40 / 3.70 / 1.69 | -7.8% / +4.5% / -14.2% | 2.5 (1.71 / 2.05) | -15.8% / +4.3% | +0.5 (2.05 / 1.65) | +0.9% / -16.4% | 48.6% | Total 1.5 menos | +41.0% | 🟡 Amarillo |
| 2027-01-02 | Torino vs Venezia | 2.20 / 3.15 / 3.20 | +7.5% / -4.4% / -33.4% | 2.5 (2.00 / 1.80) | -5.7% / -4.8% | -0.5 (2.20 / 1.61) | +7.5% / -17.9% | 47.1% | Total 1.5 menos | +52.9% | 🟡 Amarillo |
| 2027-01-02 | Sporting CP vs Santa Clara | 1.35 / 4.90 / 7.50 | -8.3% / +6.8% / -22.8% | 2.5 (1.61 / 2.10) | -9.1% / -8.9% | -1.5 (1.91 / 1.71) | -41.8% / +19.2% | 56.2% | AH visitante +1.5 | +33.8% | 🟡 Amarillo |
| 2027-01-03 | Chelsea vs Newcastle United | 1.83 / 3.95 / 3.90 | -21.5% / +9.2% / +15.2% | 2.5 (1.56 / 2.40) | -5.3% / -6.1% | -0.5 (1.74 / 1.91) | -25.5% / +9.2% | 59.1% | Córners más 9.5 | +31.7% | 🟡 Amarillo |
| 2027-01-03 | Manchester City vs Tottenham Hotspur | 1.67 / 4.20 / 4.40 | -14.5% / +23.0% / -14.5% | 2.5 (1.56 / 2.40) | -24.5% / +23.5% | -0.5 (1.62 / 2.10) | -16.7% / +2.3% | 48.4% | Total 1.5 menos | +89.4% | 🟡 Amarillo |
| 2027-01-03 | Celta Vigo vs Deportivo | 1.95 / 3.45 / 3.90 | -11.1% / -0.2% / -0.4% | 2.5 (2.05 / 1.74) | +12.4% / -21.4% | -0.5 (1.87 / 1.80) | -14.9% / -2.0% | 54.7% | Más 2.5 | +12.4% | 🟡 Amarillo |
| 2027-01-03 | Málaga vs Elche | 2.50 / 3.55 / 2.65 | -4.3% / +4.9% / -14.7% | 2.5 (1.71 / 2.10) | -5.9% / -5.3% | -0.5 (2.35 / 1.50) | -10.1% / -7.4% | 54.8% | Córners más 9.5 | +24.2% | 🟡 Amarillo |
| 2027-01-03 | Racing Santander vs Athletic Club | 4.20 / 4.20 / 1.71 | +9.0% / +3.8% / -15.4% | 3.5 (2.10 / 1.71) | +26.3% / -31.7% | +0.5 (2.10 / 1.62) | +6.4% / -19.8% | 60.0% | Total 3.5 más | +28.3% | 🟢 Verde |
| 2027-01-03 | Real Madrid vs Getafe | 1.08 / 11.00 / 21.00 | -12.2% / +53.2% / +5.5% | 3.5 (1.80 / 1.95) | -35.2% / +24.9% | -2.5 (1.77 / 1.91) | -21.3% / +6.0% | 38.4% | Empate | +53.2% | 🔴 Rojo |
| 2027-01-03 | Villarreal vs Sevilla | 1.91 / 3.80 / 3.65 | -16.7% / +3.9% / +6.0% | 2.5 (1.61 / 2.30) | -3.3% / -8.5% | -0.5 (1.83 / 1.80) | -20.0% / +1.5% | 58.0% | Visita | +6.0% | 🟡 Amarillo |
| 2027-01-03 | Le Mans vs Lyon | 3.75 / 3.50 / 1.95 | -4.2% / +4.8% / -13.1% | 2.5 (1.91 / 1.83) | -1.9% / -10.9% | +0.5 (1.80 / 1.87) | -0.1% / -16.8% | 51.1% | Córners más 9.5 | +33.8% | 🟡 Amarillo |
| 2027-01-03 | Lens vs Paris Saint-Germain | 4.80 / 4.60 / 1.59 | -19.9% / +9.2% / -5.4% | 3.5 (2.05 / 1.71) | -52.0% / +31.3% | +0.5 (2.30 / 1.53) | -7.0% / -9.1% | 48.4% | Total 1.5 menos | +38.7% | 🟡 Amarillo |
| 2027-01-03 | Lille vs Strasbourg | 1.95 / 3.55 / 3.80 | -24.8% / +14.7% / +10.8% | 2.5 (1.87 / 1.87) | -13.1% / +0.1% | -0.5 (1.83 / 1.80) | -29.4% / +10.7% | 47.7% | Total 1.5 menos | +70.3% | 🟡 Amarillo |
| 2027-01-03 | Paris FC vs Le Havre AC | 1.34 / 5.25 / 8.50 | -22.8% / +47.7% / +20.6% | 3.5 (2.30 / 1.57) | -82.4% / +45.1% | -1.5 (1.87 / 1.80) | -36.9% / +19.2% | 44.4% | Total 1.5 menos | +125.6% | 🟡 Amarillo |
| 2027-01-03 | Bologna vs Juventus | 3.70 / 3.20 / 1.95 | -2.0% / -3.1% / -15.6% | 2.5 (2.10 / 1.69) | +1.6% / -12.8% | +0.5 (1.77 / 1.91) | +0.4% / -17.5% | 48.8% | Total 1.5 menos | +28.3% | 🟡 Amarillo |
| 2027-01-03 | Como vs Lecce | 1.25 / 5.75 / 9.00 | -9.3% / +11.3% / -26.9% | 3.5 (2.20 / 1.62) | -50.2% / +25.7% | -1.5 (1.69 / 2.00) | -25.0% / +11.3% | 44.1% | Total 1.5 menos | +50.9% | 🟡 Amarillo |
| 2027-01-03 | Internazionale vs Sassuolo | 1.21 / 6.50 / 9.00 | -29.4% / +58.3% / +56.2% | 3.5 (1.80 / 1.95) | +8.9% / -22.8% | -1.5 (1.57 / 2.20) | -42.6% / +39.7% | 62.7% | Doble X2 | +70.5% | 🟡 Amarillo |
| 2027-01-03 | Parma vs Napoli | 7.00 / 4.60 / 1.38 | +54.0% / +33.1% / -32.4% | 2.5 (1.62 / 2.20) | -26.4% / +20.4% | +1.5 (1.67 / 2.00) | -15.1% / -1.9% | 42.6% | Total 1.5 menos | +118.2% | 🟡 Amarillo |
| 2027-01-03 | Udinese vs Atalanta | 3.20 / 3.50 / 2.00 | -22.2% / -11.9% / +1.0% | 2.5 (1.62 / 2.20) | +3.9% / -20.6% | +0.5 (1.71 / 1.95) | -15.1% / -1.4% | 59.8% | Córners menos 9.5 | +61.8% | 🟢 Verde |
| 2027-01-03 | Moreirense vs Académico de Viseu | 2.50 / 3.20 / 2.70 | +13.1% / -4.7% / -32.5% | 2.5 (1.95 / 1.71) | +0.6% / -16.9% | -0.5 (2.35 / 1.48) | +6.3% / -19.2% | 52.0% | Local | +13.1% | 🟡 Amarillo |
| 2027-01-03 | Vitória de Guimaraes vs Rio Ave | 1.54 / 4.10 / 5.25 | -27.2% / +26.9% / +14.2% | 2.5 (1.65 / 2.05) | -23.5% / +9.6% | -0.5 (1.49 / 2.30) | -29.7% / +21.2% | 46.9% | Total 1.5 menos | +91.4% | 🟡 Amarillo |

**Resumen:** 7 verdes, 32 amarillos, 2 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Arsenal–Ipswich Town (mejor EV +41.4%, Empate), Real Madrid–Getafe (mejor EV +53.2%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
