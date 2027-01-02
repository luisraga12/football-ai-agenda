# Tabla de momios y valor esperado — Semana 7 (Football AI Agenda)

**Partidos:** 2027-01-01 al 2027-01-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2027-01-02.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | Leeds United vs Everton | 1.80 / 3.45 / 4.80 | -2.6% / -6.8% / -9.2% | 2.5 (2.35 / 1.61) | +19.6% / -21.1% | -0.5 (1.74 / 1.95) | -5.9% / -10.4% | 44.7% | AH local -1.5 | +35.4% | 🟡 Amarillo |
| 2027-01-02 | AFC Bournemouth vs Aston Villa | 2.20 / 3.65 / 3.20 | -35.9% / -15.0% / +52.2% | 2.5 (1.65 / 2.25) | +7.4% / -21.9% | -0.5 (2.05 / 1.69) | -40.3% / +19.7% | 53.8% | Visita | +52.2% | 🟡 Amarillo |
| 2027-01-02 | Arsenal vs Ipswich Town | 1.18 / 7.00 / 16.00 | -15.1% / +27.5% / +59.7% | 3.5 (2.30 / 1.62) | +4.3% / -11.2% | -1.5 (1.59 / 2.25) | -15.4% / +5.2% | 41.5% | Visita | +59.7% | 🔴 Rojo |
| 2027-01-02 | Brentford vs Crystal Palace | 1.56 / 4.30 / 6.00 | -34.7% / +24.7% / +74.3% | 2.5 (1.67 / 2.20) | -5.7% / -4.5% | -1.5 (2.30 / 1.56) | -27.3% / +6.4% | 56.1% | DNB visitante | +81.4% | 🟡 Amarillo |
| 2027-01-02 | Brighton & Hove Albion vs Manchester United | 1.71 / 4.30 / 4.40 | -21.1% / +28.2% / +6.2% | 3.5 (2.30 / 1.61) | -63.6% / +35.2% | -0.5 (1.65 / 2.10) | -24.2% / +13.3% | 48.1% | Menos 3.5 | +35.2% | 🟡 Amarillo |
| 2027-01-02 | Liverpool vs Coventry City | 1.21 / 7.00 / 12.00 | -18.7% / +46.6% / +42.6% | 3.5 (1.71 / 2.15) | -12.0% / +4.6% | -2.5 (2.25 / 1.57) | -11.8% / -4.5% | 54.4% | Empate | +46.6% | 🔴 Rojo |
| 2027-01-02 | Nottingham Forest vs Fulham | 1.95 / 3.30 / 4.30 | +4.8% / -10.2% / -17.9% | 2.5 (2.20 / 1.67) | +16.3% / -21.4% | -0.5 (1.87 / 1.83) | +0.4% / -15.1% | 49.3% | Córners menos 9.5 | +29.8% | 🟡 Amarillo |
| 2027-01-02 | Sunderland vs Hull City | 1.91 / 3.20 / 4.60 | -10.2% / -6.2% / +8.8% | 1.5 (1.53 / 2.50) | +2.5% / -17.9% | -0.5 (1.83 / 1.87) | -13.8% / -0.9% | 52.4% | Visita | +8.8% | 🔴 Rojo |
| 2027-01-02 | Espanyol vs Barcelona | 12.00 / 8.00 / 1.19 | +77.8% / +105.6% / -29.2% | 3.5 (1.67 / 2.20) | -81.3% / +95.3% | +2.5 (1.61 / 2.20) | -9.7% / -3.7% | 46.0% | Total 1.5 menos | +320.1% | 🔴 Rojo |
| 2027-01-02 | Levante vs Valencia | 2.75 / 3.05 / 2.85 | -19.7% / -12.2% / +19.7% | 2.5 (2.35 / 1.59) | +23.6% / -24.7% | -0.5 (2.55 / 1.45) | -25.5% / +3.0% | 51.4% | Más 2.5 | +23.6% | 🟡 Amarillo |
| 2027-01-02 | Rayo Vallecano vs Atlético Madrid | 5.00 / 4.00 / 1.67 | -6.3% / -6.5% / -3.5% | 2.5 (1.71 / 2.15) | +16.5% / -31.1% | +0.5 (2.15 / 1.62) | -9.4% / -6.0% | 64.4% | Más 2.5 | +16.5% | 🟡 Amarillo |
| 2027-01-02 | Real Sociedad vs Osasuna | 1.65 / 4.20 / 4.90 | -16.4% / +14.6% / +7.2% | 2.5 (1.61 / 2.35) | -9.9% / +3.1% | -0.5 (1.59 / 2.20) | -19.3% / +8.2% | 55.5% | Empate | +14.6% | 🟡 Amarillo |
| 2027-01-02 | AS Monaco vs Nice | 2.05 / 3.60 / 3.45 | +2.6% / -4.9% / -18.7% | 2.5 (1.74 / 2.05) | +10.8% / -25.5% | -0.5 (2.00 / 1.74) | +0.1% / -13.0% | 61.6% | Total 3.5 más | +41.2% | 🟡 Amarillo |
| 2027-01-02 | Brest vs Marseille | 2.90 / 3.65 / 2.35 | +11.1% / +10.1% / -25.9% | 2.5 (1.62 / 2.25) | -16.0% / +8.6% | +0.5 (1.57 / 2.25) | +7.6% / -29.1% | 52.2% | Total 1.5 menos | +49.0% | 🟡 Amarillo |
| 2027-01-02 | Lorient vs AJ Auxerre | 1.62 / 3.85 / 5.75 | -19.2% / +18.6% / +11.8% | 2.5 (2.00 / 1.77) | -11.3% / -1.6% | -0.5 (1.59 / 2.25) | -21.0% / +13.1% | 41.7% | Total 1.5 menos | +75.6% | 🟡 Amarillo |
| 2027-01-02 | Toulouse vs Angers | 1.51 / 4.60 / 6.00 | -5.4% / +3.4% / -10.1% | 2.5 (1.59 / 2.35) | +0.9% / -14.3% | -1.5 (2.25 / 1.57) | +6.6% / -17.3% | 54.2% | Total 3.5 más | +23.9% | 🟡 Amarillo |
| 2027-01-02 | Troyes vs Stade Rennais | 3.50 / 3.90 / 1.95 | -25.6% / -4.0% / +5.7% | 3.5 (2.25 / 1.62) | +51.0% / -46.6% | +0.5 (1.80 / 1.91) | -17.4% / +3.3% | 64.0% | Más 3.5 | +51.0% | 🟢 Verde |
| 2027-01-02 | AS Roma vs Frosinone | 1.38 / 5.25 / 5.75 | -7.8% / +8.5% / -26.6% | 4.5 (2.10 / 1.71) | +59.8% / -59.0% | -1.5 (1.87 / 1.83) | -17.1% / +2.1% | 67.0% | Más 4.5 | +59.8% | 🟢 Verde |
| 2027-01-02 | Cagliari vs Genoa | 2.80 / 2.80 / 2.75 | -13.8% / +1.4% / -9.3% | 2.5 (2.45 / 1.56) | -0.9% / -7.4% | -0.5 (2.65 / 1.43) | -18.4% / -1.3% | 40.3% | Empate | +1.4% | 🟡 Amarillo |
| 2027-01-02 | Fiorentina vs Lazio | 3.30 / 3.70 / 1.95 | +5.1% / -13.5% / -12.6% | 3.5 (2.25 / 1.62) | +24.0% / -27.1% | +0.5 (1.77 / 1.91) | -2.3% / -14.5% | 51.1% | Más 3.5 | +24.0% | 🟡 Amarillo |
| 2027-01-02 | Monza vs AC Milan | 3.85 / 3.45 / 1.87 | -19.3% / -2.6% / -5.0% | 2.5 (1.87 / 1.91) | -8.2% / -2.9% | +0.5 (1.87 / 1.83) | -8.0% / -6.9% | 48.6% | Total 1.5 menos | +45.1% | 🟡 Amarillo |
| 2027-01-02 | Torino vs Venezia | 2.35 / 3.20 / 2.95 | +14.8% / -2.9% / -38.6% | 2.5 (1.87 / 1.91) | -11.9% / +0.9% | -0.5 (2.30 / 1.56) | +12.4% / -20.4% | 47.1% | Total 1.5 menos | +61.8% | 🟡 Amarillo |
| 2027-01-02 | Sporting CP vs Santa Clara | 1.36 / 5.00 / 8.00 | -7.8% / +8.5% / -17.1% | 2.5 (1.62 / 2.20) | -7.0% / -5.9% | -1.5 (2.00 / 1.74) | -38.9% / +20.9% | 56.6% | Córners más 9.5 | +28.5% | 🟡 Amarillo |
| 2027-01-03 | Chelsea vs Newcastle United | 1.80 / 4.00 / 4.20 | -15.6% / +9.6% / +7.9% | 3.5 (2.40 / 1.59) | +11.2% / -14.7% | -0.5 (1.71 / 2.00) | -19.6% / +6.2% | 60.1% | Córners más 9.5 | +22.7% | 🟡 Amarillo |
| 2027-01-03 | Manchester City vs Tottenham Hotspur | 1.69 / 4.10 / 4.60 | -16.6% / +24.0% / -6.0% | 2.5 (1.62 / 2.30) | -23.3% / +21.5% | -0.5 (1.65 / 2.15) | -18.8% / +8.9% | 47.8% | Total 1.5 menos | +103.2% | 🟡 Amarillo |
| 2027-01-03 | Celta Vigo vs Deportivo | 1.95 / 3.50 / 4.00 | -11.1% / +1.2% / +2.1% | 2.5 (2.05 / 1.77) | +12.4% / -20.1% | -0.5 (1.83 / 1.83) | -16.5% / -0.2% | 54.7% | Córners más 9.5 | +12.5% | 🟡 Amarillo |
| 2027-01-03 | Málaga vs Elche | 2.50 / 3.60 / 2.75 | -4.3% / +6.4% / -11.5% | 2.5 (1.71 / 2.10) | -5.9% / -5.3% | -0.5 (2.35 / 1.53) | -10.1% / -5.8% | 54.8% | Córners más 9.5 | +31.6% | 🟡 Amarillo |
| 2027-01-03 | Racing Santander vs Athletic Club | 4.30 / 4.40 / 1.71 | +11.6% / +8.8% / -15.4% | 3.5 (2.05 / 1.77) | +23.3% / -29.5% | +0.5 (2.10 / 1.65) | +6.4% / -18.8% | 60.0% | Más 3.5 | +23.3% | 🟢 Verde |
| 2027-01-03 | Real Madrid vs Getafe | 1.08 / 12.00 / 23.00 | -12.2% / +67.2% / +15.5% | 3.5 (1.83 / 1.95) | -34.0% / +24.9% | -2.5 (1.77 / 1.95) | -21.3% / +8.4% | 38.4% | Empate | +67.2% | 🔴 Rojo |
| 2027-01-03 | Villarreal vs Sevilla | 1.91 / 3.95 / 3.75 | -16.7% / +8.0% / +8.9% | 3.5 (2.40 / 1.57) | +0.1% / -8.4% | -0.5 (1.83 / 1.87) | -20.0% / +5.4% | 58.0% | DNB visitante | +11.7% | 🟡 Amarillo |
| 2027-01-03 | Le Mans vs Lyon | 3.80 / 3.55 / 2.00 | -2.9% / +6.3% / -11.0% | 2.5 (1.91 / 1.87) | -1.9% / -9.1% | +0.5 (1.80 / 1.91) | -0.1% / -15.0% | 51.1% | Córners más 9.5 | +37.0% | 🟡 Amarillo |
| 2027-01-03 | Lens vs Paris Saint-Germain | 5.00 / 4.70 / 1.57 | -16.5% / +11.6% / -6.4% | 3.5 (1.95 / 1.83) | -54.2% / +40.4% | +1.5 (1.54 / 2.30) | -31.6% / +27.8% | 48.4% | Total 1.5 menos | +77.1% | 🟡 Amarillo |
| 2027-01-03 | Lille vs Strasbourg | 1.91 / 3.65 / 4.00 | -26.5% / +17.9% / +16.7% | 2.5 (1.87 / 1.91) | -13.1% / +2.2% | -0.5 (1.83 / 1.87) | -29.4% / +14.9% | 47.7% | Total 1.5 menos | +66.8% | 🟡 Amarillo |
| 2027-01-03 | Paris FC vs Le Havre AC | 1.34 / 5.50 / 8.50 | -22.4% / +54.7% / +20.6% | 3.5 (2.35 / 1.59) | -82.1% / +46.7% | -1.5 (1.91 / 1.80) | -35.6% / +19.2% | 44.4% | Total 1.5 menos | +160.1% | 🟡 Amarillo |
| 2027-01-03 | Bologna vs Juventus | 3.85 / 3.30 / 1.95 | +1.9% / -0.1% / -15.6% | 2.5 (2.10 / 1.71) | +1.6% / -11.5% | +0.5 (1.80 / 1.91) | +2.2% / -17.5% | 48.8% | Total 1.5 menos | +28.9% | 🟡 Amarillo |
| 2027-01-03 | Como vs Lecce | 1.24 / 6.00 / 9.50 | -10.4% / +16.1% / -22.8% | 3.5 (2.20 / 1.67) | -50.2% / +28.9% | -1.5 (1.69 / 2.05) | -25.0% / +14.0% | 44.1% | Total 1.5 menos | +64.0% | 🟡 Amarillo |
| 2027-01-03 | Internazionale vs Sassuolo | 1.22 / 6.50 / 9.00 | -28.8% / +58.3% / +56.2% | 3.5 (1.80 / 2.00) | +8.9% / -21.0% | -1.5 (1.61 / 2.20) | -41.4% / +39.7% | 62.7% | DNB visitante | +88.3% | 🔴 Rojo |
| 2027-01-03 | Parma vs Napoli | 7.00 / 4.60 / 1.39 | +54.0% / +33.1% / -31.7% | 2.5 (1.65 / 2.20) | -25.5% / +20.4% | +1.5 (1.67 / 2.10) | -15.1% / +3.0% | 42.6% | Total 1.5 menos | +134.2% | 🟡 Amarillo |
| 2027-01-03 | Udinese vs Atalanta | 3.25 / 3.55 / 2.05 | -21.0% / -10.6% / +3.5% | 2.5 (1.65 / 2.25) | +5.2% / -18.8% | +0.5 (1.74 / 1.95) | -13.8% / -1.4% | 59.8% | Córners menos 9.5 | +65.6% | 🟢 Verde |
| 2027-01-03 | Moreirense vs Académico de Viseu | 2.60 / 3.25 / 2.75 | +17.8% / -3.7% / -31.0% | 2.5 (2.00 / 1.74) | +4.2% / -16.6% | -0.5 (2.45 / 1.49) | +11.0% / -18.6% | 52.5% | Local | +17.8% | 🟡 Amarillo |
| 2027-01-03 | Vitória de Guimaraes vs Rio Ave | 1.54 / 4.20 / 5.50 | -27.0% / +29.3% / +20.0% | 2.5 (1.67 / 2.10) | -21.8% / +11.4% | -0.5 (1.50 / 2.35) | -28.9% / +23.6% | 47.3% | Total 1.5 menos | +94.1% | 🟡 Amarillo |

**Resumen:** 4 verdes, 31 amarillos, 6 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Arsenal–Ipswich Town (mejor EV +59.7%, Visita), Liverpool–Coventry City (mejor EV +46.6%, Empate), Sunderland–Hull City (mejor EV +8.8%, Visita), Espanyol–Barcelona (mejor EV +320.1%, Total 1.5 menos), Real Madrid–Getafe (mejor EV +67.2%, Empate), Internazionale–Sassuolo (mejor EV +88.3%, DNB visitante).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
