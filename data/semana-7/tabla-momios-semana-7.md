# Tabla de momios y valor esperado — Semana 7 (Football AI Agenda)

**Partidos:** 2027-01-01 al 2027-01-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2027-01-01.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | Leeds United vs Everton | 1.83 / 3.55 / 4.60 | -0.8% / -4.1% / -13.0% | 2.5 (2.05 / 1.77) | +4.3% / -13.1% | -0.5 (1.74 / 1.95) | -5.9% / -10.4% | 44.7% | Córners más 9.5 | +14.0% | 🟡 Amarillo |
| 2027-01-02 | AFC Bournemouth vs Aston Villa | 2.30 / 3.70 / 2.90 | -33.0% / -13.8% / +37.9% | 2.5 (1.59 / 2.35) | +3.7% / -18.5% | -0.5 (2.15 / 1.61) | -37.4% / +13.8% | 53.8% | Total 3.5 más | +47.8% | 🟡 Amarillo |
| 2027-01-02 | Arsenal vs Ipswich Town | 1.17 / 8.00 / 14.00 | -15.7% / +45.7% / +39.7% | 3.5 (2.10 / 1.74) | -4.8% / -4.9% | -2.5 (2.20 / 1.61) | +1.4% / -13.4% | 41.5% | Empate | +45.7% | 🔴 Rojo |
| 2027-01-02 | Brentford vs Crystal Palace | 1.61 / 4.40 / 5.00 | -32.6% / +27.6% / +45.3% | 3.5 (2.40 / 1.57) | -25.4% / +8.3% | -0.5 (1.56 / 2.30) | -34.7% / +33.5% | 56.1% | Córners menos 9.5 | +75.4% | 🟢 Verde |
| 2027-01-02 | Brighton & Hove Albion vs Manchester United | 1.80 / 4.20 / 3.90 | -17.1% / +25.2% / -5.8% | 3.5 (2.30 / 1.62) | -63.6% / +36.7% | -0.5 (1.74 / 1.95) | -19.8% / +5.3% | 48.1% | Total 1.5 menos | +91.8% | 🟡 Amarillo |
| 2027-01-02 | Liverpool vs Coventry City | 1.24 / 7.00 / 10.50 | -17.0% / +46.6% / +24.7% | 3.5 (1.87 / 1.91) | -4.0% / -7.1% | -1.5 (1.62 / 2.15) | -24.3% / +14.8% | 54.4% | Empate | +46.6% | 🔴 Rojo |
| 2027-01-02 | Nottingham Forest vs Fulham | 1.87 / 3.60 / 4.20 | +0.4% / -2.0% / -19.8% | 2.5 (2.00 / 1.83) | +5.7% / -13.6% | -0.5 (1.80 / 1.87) | -3.4% / -13.4% | 49.3% | Córners menos 9.5 | +29.3% | 🟡 Amarillo |
| 2027-01-02 | Sunderland vs Hull City | 2.05 / 3.30 / 3.95 | -3.6% / -3.2% / -6.5% | 2.5 (2.25 / 1.67) | +17.3% / -20.2% | -0.5 (1.91 / 1.77) | -10.2% / -6.3% | 52.4% | Más 2.5 | +17.3% | 🟡 Amarillo |
| 2027-01-02 | Espanyol vs Barcelona | 14.00 / 8.00 / 1.17 | +107.4% / +105.6% / -30.6% | 3.5 (1.71 / 2.15) | -80.8% / +90.9% | +2.5 (1.67 / 2.05) | -6.3% / -10.3% | 46.0% | Total 1.5 menos | +260.2% | 🟡 Amarillo |
| 2027-01-02 | Levante vs Valencia | 2.65 / 3.30 / 2.70 | -22.6% / -5.0% / +13.4% | 2.5 (2.00 / 1.80) | +5.2% / -14.7% | -0.5 (2.45 / 1.48) | -28.4% / +4.5% | 51.4% | Visita | +13.4% | 🟡 Amarillo |
| 2027-01-02 | Rayo Vallecano vs Atlético Madrid | 4.80 / 4.00 / 1.69 | -10.0% / -6.5% / -2.2% | 2.5 (1.71 / 2.10) | +16.5% / -32.7% | +0.5 (2.10 / 1.65) | -11.5% / -4.8% | 64.4% | Total 3.5 más | +97.4% | 🟢 Verde |
| 2027-01-02 | Real Sociedad vs Osasuna | 1.65 / 4.20 / 4.90 | -16.4% / +14.6% / +7.2% | 2.5 (1.62 / 2.30) | -8.8% / +0.9% | -0.5 (1.59 / 2.25) | -19.3% / +10.6% | 55.5% | Empate | +14.6% | 🟡 Amarillo |
| 2027-01-02 | AS Monaco vs Nice | 1.95 / 3.80 / 3.65 | -2.3% / +0.3% / -14.0% | 2.5 (1.65 / 2.25) | +4.7% / -18.2% | -0.5 (1.87 / 1.83) | -6.5% / -8.4% | 61.6% | Total 3.5 más | +37.6% | 🟡 Amarillo |
| 2027-01-02 | Brest vs Marseille | 2.75 / 3.60 / 2.45 | +5.3% / +8.6% / -22.8% | 2.5 (1.67 / 2.20) | -13.8% / +6.2% | +0.5 (1.54 / 2.30) | +5.5% / -27.5% | 52.2% | Total 1.5 menos | +36.3% | 🟡 Amarillo |
| 2027-01-02 | Lorient vs AJ Auxerre | 1.71 / 3.75 / 5.00 | -14.7% / +15.5% / -2.8% | 2.5 (2.05 / 1.77) | -9.1% / -1.6% | -0.5 (1.67 / 2.10) | -17.1% / +5.5% | 41.7% | Total 1.5 menos | +80.7% | 🟡 Amarillo |
| 2027-01-02 | Toulouse vs Angers | 1.50 / 4.60 / 6.00 | -6.2% / +3.4% / -10.1% | 2.5 (1.62 / 2.25) | +3.2% / -17.9% | -1.5 (2.20 / 1.59) | +4.3% / -16.4% | 54.2% | Total 3.5 más | +31.8% | 🟡 Amarillo |
| 2027-01-02 | Troyes vs Stade Rennais | 3.45 / 3.90 / 2.00 | -26.6% / -4.0% / +8.2% | 2.5 (1.59 / 2.35) | +6.6% / -22.8% | +0.5 (1.80 / 1.91) | -17.4% / +3.3% | 64.0% | Total 3.5 más | +66.0% | 🟢 Verde |
| 2027-01-02 | AS Roma vs Frosinone | 1.43 / 5.25 / 5.25 | -4.5% / +8.5% / -33.0% | 4.5 (2.25 / 1.65) | +71.2% / -60.6% | -1.5 (1.95 / 1.77) | -13.5% / -1.5% | 67.0% | Más 4.5 | +71.2% | 🟢 Verde |
| 2027-01-02 | Cagliari vs Genoa | 2.60 / 2.90 / 2.85 | -20.0% / +5.1% / -6.0% | 2.5 (2.45 / 1.54) | -0.9% / -8.3% | -0.5 (2.55 / 1.47) | -21.5% / +1.4% | 40.3% | Total 1.5 menos | +93.7% | 🟢 Verde |
| 2027-01-02 | Fiorentina vs Lazio | 3.45 / 3.75 / 1.91 | +9.9% / -12.3% / -14.5% | 2.5 (1.59 / 2.35) | +1.9% / -15.8% | +0.5 (1.83 / 1.87) | +1.3% / -16.3% | 51.1% | Total 3.5 más | +34.4% | 🟡 Amarillo |
| 2027-01-02 | Monza vs AC Milan | 4.20 / 3.70 / 1.74 | -12.0% / +4.5% / -11.6% | 2.5 (1.74 / 2.05) | -14.5% / +4.3% | +0.5 (2.00 / 1.71) | -1.6% / -12.9% | 48.6% | Total 1.5 menos | +54.3% | 🟡 Amarillo |
| 2027-01-02 | Torino vs Venezia | 2.20 / 3.15 / 3.20 | +7.5% / -4.4% / -33.4% | 2.5 (2.00 / 1.80) | -5.7% / -4.8% | -0.5 (2.15 / 1.61) | +5.0% / -17.9% | 47.1% | Total 1.5 menos | +54.3% | 🟡 Amarillo |
| 2027-01-02 | Sporting CP vs Santa Clara | 1.32 / 5.25 / 8.50 | -10.1% / +14.0% / -12.0% | 2.5 (1.62 / 2.15) | -7.0% / -8.1% | -1.5 (1.87 / 1.77) | -42.9% / +22.9% | 56.6% | AH visitante +1.5 | +30.7% | 🟡 Amarillo |
| 2027-01-03 | Chelsea vs Newcastle United | 1.77 / 4.10 / 4.20 | -17.0% / +12.4% / +7.9% | 3.5 (2.40 / 1.59) | +11.2% / -14.7% | -0.5 (1.71 / 2.00) | -19.6% / +6.2% | 60.1% | Córners más 9.5 | +24.0% | 🟡 Amarillo |
| 2027-01-03 | Manchester City vs Tottenham Hotspur | 1.69 / 4.30 / 4.50 | -16.6% / +30.0% / -8.1% | 2.5 (1.57 / 2.40) | -25.9% / +26.8% | -0.5 (1.62 / 2.15) | -19.8% / +8.9% | 47.8% | Total 1.5 menos | +107.7% | 🟡 Amarillo |
| 2027-01-03 | Celta Vigo vs Deportivo | 1.95 / 3.50 / 4.00 | -11.1% / +1.2% / +2.1% | 2.5 (2.05 / 1.77) | +12.4% / -20.1% | -0.5 (1.83 / 1.87) | -16.5% / +1.8% | 54.7% | Córners más 9.5 | +12.9% | 🟡 Amarillo |
| 2027-01-03 | Málaga vs Elche | 2.55 / 3.60 / 2.65 | -2.4% / +6.4% / -14.7% | 2.5 (1.71 / 2.10) | -5.9% / -5.3% | -0.5 (2.35 / 1.53) | -10.1% / -5.8% | 54.8% | Córners más 9.5 | +33.5% | 🟡 Amarillo |
| 2027-01-03 | Racing Santander vs Athletic Club | 4.30 / 4.30 / 1.71 | +11.6% / +6.3% / -15.4% | 3.5 (2.10 / 1.71) | +26.3% / -31.7% | +0.5 (2.10 / 1.65) | +6.4% / -18.8% | 60.0% | Total 3.5 más | +28.0% | 🟢 Verde |
| 2027-01-03 | Real Madrid vs Getafe | 1.08 / 12.00 / 23.00 | -12.2% / +67.2% / +15.5% | 3.5 (1.83 / 1.95) | -34.0% / +24.9% | -2.5 (1.77 / 1.95) | -21.3% / +8.4% | 38.4% | Empate | +67.2% | 🔴 Rojo |
| 2027-01-03 | Villarreal vs Sevilla | 1.91 / 3.85 / 3.70 | -16.7% / +5.3% / +7.4% | 2.5 (1.61 / 2.35) | -3.3% / -6.5% | -0.5 (1.83 / 1.87) | -20.0% / +5.4% | 58.0% | Visita | +7.4% | 🟡 Amarillo |
| 2027-01-03 | Le Mans vs Lyon | 3.80 / 3.55 / 2.00 | -2.9% / +6.3% / -11.0% | 2.5 (1.91 / 1.87) | -1.9% / -9.1% | +0.5 (1.80 / 1.91) | -0.1% / -15.0% | 51.1% | Córners más 9.5 | +36.3% | 🟡 Amarillo |
| 2027-01-03 | Lens vs Paris Saint-Germain | 4.90 / 4.60 / 1.61 | -18.2% / +9.2% / -4.3% | 3.5 (2.10 / 1.74) | -50.8% / +33.3% | +0.5 (2.30 / 1.54) | -7.0% / -8.2% | 48.4% | Córners más 9.5 | +39.8% | 🟡 Amarillo |
| 2027-01-03 | Lille vs Strasbourg | 1.95 / 3.60 / 3.85 | -24.8% / +16.3% / +12.3% | 2.5 (1.87 / 1.91) | -13.1% / +2.2% | -0.5 (1.87 / 1.83) | -28.0% / +12.7% | 47.7% | Total 1.5 menos | +70.3% | 🟡 Amarillo |
| 2027-01-03 | Paris FC vs Le Havre AC | 1.34 / 5.50 / 8.50 | -22.4% / +54.7% / +20.6% | 3.5 (2.35 / 1.59) | -82.1% / +46.7% | -1.5 (1.87 / 1.80) | -36.9% / +19.2% | 44.4% | Total 1.5 menos | +125.6% | 🟡 Amarillo |
| 2027-01-03 | Bologna vs Juventus | 3.85 / 3.30 / 1.95 | +1.9% / -0.1% / -15.6% | 2.5 (2.10 / 1.74) | +1.6% / -10.2% | +0.5 (1.80 / 1.91) | +2.2% / -17.5% | 48.8% | Total 1.5 menos | +29.4% | 🟡 Amarillo |
| 2027-01-03 | Como vs Lecce | 1.24 / 6.00 / 9.50 | -10.4% / +16.1% / -22.8% | 3.5 (2.20 / 1.67) | -50.2% / +28.9% | -1.5 (1.71 / 2.00) | -23.9% / +11.3% | 44.1% | Total 1.5 menos | +51.7% | 🟡 Amarillo |
| 2027-01-03 | Internazionale vs Sassuolo | 1.21 / 6.50 / 9.50 | -29.4% / +58.3% / +64.8% | 3.5 (1.80 / 2.00) | +8.9% / -21.0% | -1.5 (1.59 / 2.20) | -42.0% / +39.7% | 62.7% | Doble X2 | +70.6% | 🟡 Amarillo |
| 2027-01-03 | Parma vs Napoli | 7.00 / 4.70 / 1.38 | +54.0% / +36.0% / -32.1% | 2.5 (1.65 / 2.20) | -25.5% / +20.4% | +1.5 (1.67 / 2.05) | -15.1% / +0.6% | 42.6% | Total 1.5 menos | +118.2% | 🟡 Amarillo |
| 2027-01-03 | Udinese vs Atalanta | 3.25 / 3.55 / 2.05 | -21.0% / -10.6% / +3.5% | 2.5 (1.65 / 2.20) | +5.2% / -20.6% | +0.5 (1.71 / 2.00) | -15.1% / +1.0% | 59.8% | Córners menos 9.5 | +64.6% | 🟢 Verde |
| 2027-01-03 | Moreirense vs Académico de Viseu | 2.55 / 3.25 / 2.75 | +15.5% / -3.7% / -31.0% | 2.5 (2.00 / 1.71) | +4.2% / -17.9% | -0.5 (2.40 / 1.49) | +8.7% / -18.6% | 52.5% | Local | +15.5% | 🟡 Amarillo |
| 2027-01-03 | Vitória de Guimaraes vs Rio Ave | 1.54 / 4.20 / 5.50 | -27.0% / +29.3% / +20.0% | 2.5 (1.67 / 2.10) | -21.8% / +11.4% | -0.5 (1.50 / 2.35) | -28.9% / +23.6% | 47.3% | Total 1.5 menos | +88.9% | 🟡 Amarillo |

**Resumen:** 7 verdes, 31 amarillos, 3 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Arsenal–Ipswich Town (mejor EV +45.7%, Empate), Liverpool–Coventry City (mejor EV +46.6%, Empate), Real Madrid–Getafe (mejor EV +67.2%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
