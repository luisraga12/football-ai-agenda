# Tabla de momios y valor esperado — Semana 7 (Football AI Agenda)

**Partidos:** 2027-01-01 al 2027-01-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-28.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | Leeds United vs Everton | 1.87 / 3.45 / 4.20 | -11.7% / +3.4% / -4.3% | 2.5 (2.10 / 1.71) | +3.3% / -12.9% | -0.5 (1.80 / 1.87) | -15.0% / -1.4% | 48.4% | Total 1.5 menos | +25.8% | 🟡 Amarillo |
| 2027-01-02 | AFC Bournemouth vs Aston Villa | 2.15 / 3.70 / 3.05 | -39.8% / -16.3% / +50.6% | 2.5 (1.59 / 2.30) | -4.7% / -8.0% | -0.5 (2.05 / 1.65) | -42.6% / +18.4% | 42.7% | Visita | +50.6% | 🟡 Amarillo |
| 2027-01-02 | Arsenal vs Ipswich Town | 1.19 / 7.00 / 12.00 | -15.0% / +30.2% / +20.2% | 3.5 (2.10 / 1.71) | -18.5% / +4.9% | -2.5 (2.30 / 1.53) | +1.6% / -14.8% | 40.9% | Empate | +30.2% | 🔴 Rojo |
| 2027-01-02 | Brentford vs Crystal Palace | 1.61 / 4.30 / 4.90 | -35.8% / +26.5% / +50.0% | 3.5 (2.35 / 1.57) | -38.1% / +15.7% | -0.5 (1.57 / 2.20) | -37.2% / +32.0% | 54.7% | Visita | +50.0% | 🟡 Amarillo |
| 2027-01-02 | Brighton & Hove Albion vs Manchester United | 1.69 / 4.10 / 4.50 | -8.7% / +6.0% / -9.5% | 3.5 (2.25 / 1.61) | -49.5% / +24.6% | -0.5 (1.62 / 2.10) | -12.2% / -3.5% | 42.5% | Total 1.5 menos | +48.7% | 🟡 Amarillo |
| 2027-01-02 | Liverpool vs Coventry City | 1.25 / 6.50 / 9.50 | -23.7% / +61.6% / +33.9% | 3.5 (1.87 / 1.87) | -53.2% / +40.2% | -1.5 (1.62 / 2.10) | -38.9% / +31.1% | 51.7% | Total 1.5 menos | +66.7% | 🟡 Amarillo |
| 2027-01-02 | Nottingham Forest vs Fulham | 1.91 / 3.50 / 4.00 | +2.8% / -3.1% / -26.1% | 2.5 (2.00 / 1.77) | +0.2% / -11.7% | -0.5 (1.83 / 1.83) | -1.3% / -15.4% | 46.5% | Total 1.5 menos | +21.6% | 🟡 Amarillo |
| 2027-01-02 | Sunderland vs Hull City | 2.10 / 3.25 / 3.65 | -11.0% / -0.1% / -1.9% | 2.5 (2.20 / 1.65) | +7.0% / -15.5% | -0.5 (2.00 / 1.69) | -15.2% / -2.6% | 49.6% | Total 1.5 menos | +16.3% | 🟡 Amarillo |
| 2027-01-02 | Espanyol vs Barcelona | 12.00 / 7.50 / 1.19 | +77.8% / +92.8% / -29.2% | 3.5 (1.71 / 2.05) | -80.8% / +82.0% | +2.5 (1.57 / 2.20) | -11.6% / -3.7% | 46.0% | Total 1.5 menos | +231.7% | 🟡 Amarillo |
| 2027-01-02 | Levante vs Valencia | 2.55 / 3.30 / 2.75 | -25.5% / -5.0% / +15.5% | 2.5 (1.91 / 1.83) | +0.4% / -13.1% | -0.5 (2.40 / 1.49) | -29.9% / +5.3% | 51.4% | Visita | +15.5% | 🟡 Amarillo |
| 2027-01-02 | Rayo Vallecano vs Atlético Madrid | 4.50 / 3.95 / 1.71 | -15.6% / -7.6% / -0.8% | 2.5 (1.71 / 2.05) | +16.5% / -34.3% | +0.5 (2.05 / 1.65) | -13.6% / -4.8% | 64.4% | Total 3.5 más | +89.7% | 🟢 Verde |
| 2027-01-02 | Real Sociedad vs Osasuna | 1.67 / 4.10 / 4.70 | -15.3% / +11.8% / +2.9% | 2.5 (1.62 / 2.25) | -8.8% / -1.3% | -0.5 (1.59 / 2.15) | -19.3% / +5.7% | 55.5% | Empate | +11.8% | 🟡 Amarillo |
| 2027-01-02 | AS Monaco vs Nice | 1.91 / 3.65 / 3.60 | -4.5% / -3.6% / -15.2% | 2.5 (1.61 / 2.15) | +2.2% / -21.9% | -0.5 (1.83 / 1.80) | -8.3% / -10.1% | 61.6% | Total 3.5 más | +37.3% | 🟡 Amarillo |
| 2027-01-02 | Brest vs Marseille | 2.60 / 3.65 / 2.50 | -0.4% / +10.1% / -21.2% | 2.5 (1.67 / 2.10) | -13.8% / +1.4% | +0.5 (1.50 / 2.35) | +2.7% / -25.9% | 52.2% | Total 1.5 menos | +37.7% | 🟡 Amarillo |
| 2027-01-02 | Lorient vs AJ Auxerre | 1.71 / 3.65 / 4.70 | -14.7% / +12.5% / -8.6% | 2.5 (1.95 / 1.74) | -13.4% / -3.1% | -0.5 (1.65 / 2.00) | -18.2% / +0.5% | 41.7% | Total 1.5 menos | +82.6% | 🟡 Amarillo |
| 2027-01-02 | Toulouse vs Angers | 1.50 / 4.50 / 5.75 | -6.2% / +1.1% / -13.8% | 2.5 (1.57 / 2.25) | -0.2% / -17.9% | -1.5 (2.20 / 1.54) | +4.3% / -19.0% | 54.2% | Total 3.5 más | +27.4% | 🟡 Amarillo |
| 2027-01-02 | Troyes vs Stade Rennais | 3.45 / 3.70 / 1.95 | -26.6% / -8.9% / +5.7% | 2.5 (1.59 / 2.25) | +6.6% / -26.1% | +0.5 (1.77 / 1.87) | -18.8% / +1.2% | 64.0% | Total 3.5 más | +58.1% | 🟢 Verde |
| 2027-01-02 | AS Roma vs Frosinone | 1.41 / 5.25 / 5.25 | -6.3% / +8.5% / -33.0% | 4.5 (2.25 / 1.61) | +71.2% / -61.6% | -1.5 (1.91 / 1.74) | -15.4% / -3.1% | 67.0% | Más 4.5 | +71.2% | 🟢 Verde |
| 2027-01-02 | Cagliari vs Genoa | 2.65 / 2.85 / 2.75 | -18.4% / +3.2% / -9.3% | 2.5 (2.45 / 1.51) | -0.9% / -9.9% | -0.5 (2.55 / 1.43) | -21.5% / -0.7% | 40.3% | Total 1.5 menos | +88.7% | 🟢 Verde |
| 2027-01-02 | Fiorentina vs Lazio | 3.20 / 3.65 / 1.95 | +1.9% / -14.6% / -12.6% | 2.5 (1.59 / 2.30) | +1.9% / -17.6% | +0.5 (1.77 / 1.91) | -2.3% / -14.5% | 51.1% | Total 3.5 más | +33.7% | 🟡 Amarillo |
| 2027-01-02 | Monza vs AC Milan | 4.30 / 3.70 / 1.69 | -9.9% / +4.5% / -14.2% | 2.5 (1.77 / 2.00) | -13.1% / +1.8% | +0.5 (2.05 / 1.67) | +0.9% / -15.3% | 48.6% | Total 1.5 menos | +55.0% | 🟡 Amarillo |
| 2027-01-02 | Torino vs Venezia | 2.20 / 3.15 / 3.10 | +7.5% / -4.4% / -35.5% | 2.5 (1.95 / 1.77) | -8.0% / -6.5% | -0.5 (2.15 / 1.61) | +5.0% / -17.9% | 47.1% | Total 1.5 menos | +51.8% | 🟡 Amarillo |
| 2027-01-02 | Sporting CP vs Santa Clara | pendiente | — | — | — | — | — | 51.1% | — | — | ⏳ Pendiente |
| 2027-01-03 | Chelsea vs Newcastle United | 1.83 / 3.90 / 3.85 | -19.0% / +8.5% / +7.8% | 2.5 (1.56 / 2.40) | -6.4% / -4.4% | -0.5 (1.74 / 1.91) | -23.1% / +6.6% | 58.8% | AH visitante +0.5 | +8.6% | 🟡 Amarillo |
| 2027-01-03 | Manchester City vs Tottenham Hotspur | 1.61 / 4.40 / 4.70 | -11.2% / +19.5% / -17.5% | 3.5 (2.15 / 1.67) | -59.1% / +35.0% | -0.5 (1.56 / 2.25) | -14.0% / +0.6% | 49.1% | Total 1.5 menos | +79.5% | 🟡 Amarillo |
| 2027-01-03 | Celta Vigo vs Deportivo | 1.91 / 3.55 / 3.95 | -13.1% / +2.7% / +0.8% | 2.5 (2.00 / 1.77) | +9.7% / -20.1% | -0.5 (1.83 / 1.83) | -16.5% / -0.2% | 54.7% | Más 2.5 | +9.7% | 🟡 Amarillo |
| 2027-01-03 | Málaga vs Elche | 2.55 / 3.55 / 2.60 | -2.4% / +4.9% / -16.3% | 2.5 (1.71 / 2.10) | -5.9% / -5.3% | +0.5 (1.48 / 2.40) | +0.1% / -22.7% | 54.8% | Total 1.5 menos | +6.4% | 🟡 Amarillo |
| 2027-01-03 | Racing Santander vs Athletic Club | 4.10 / 4.20 / 1.74 | +6.4% / +3.8% / -14.1% | 3.5 (2.15 / 1.67) | +29.4% / -33.6% | +0.5 (2.00 / 1.67) | +1.3% / -17.8% | 60.0% | Más 3.5 | +29.4% | 🟢 Verde |
| 2027-01-03 | Real Madrid vs Getafe | 1.09 / 11.00 / 19.00 | -11.6% / +53.2% / -4.6% | 3.5 (1.83 / 1.91) | -34.0% / +22.1% | -2.5 (1.83 / 1.83) | -18.4% / +1.8% | 38.4% | Empate | +53.2% | 🔴 Rojo |
| 2027-01-03 | Villarreal vs Sevilla | 1.95 / 3.80 / 3.55 | -14.8% / +3.9% / +3.1% | 2.5 (1.61 / 2.25) | -3.3% / -10.5% | -0.5 (1.83 / 1.80) | -20.0% / +1.5% | 58.0% | Empate | +3.9% | 🟡 Amarillo |
| 2027-01-03 | Le Mans vs Lyon | 3.80 / 3.50 / 1.91 | -2.9% / +4.8% / -15.0% | 2.5 (1.87 / 1.83) | -3.9% / -10.9% | +0.5 (1.80 / 1.83) | -0.1% / -18.4% | 51.1% | Total 1.5 menos | +20.8% | 🟡 Amarillo |
| 2027-01-03 | Lens vs Paris Saint-Germain | 4.50 / 4.50 / 1.59 | -24.9% / +6.8% / -5.4% | 3.5 (2.00 / 1.71) | -53.1% / +31.3% | +0.5 (2.20 / 1.54) | -11.1% / -8.2% | 48.4% | Total 1.5 menos | +56.3% | 🟡 Amarillo |
| 2027-01-03 | Lille vs Strasbourg | 1.95 / 3.50 / 3.70 | -24.8% / +13.1% / +7.9% | 2.5 (1.87 / 1.83) | -13.1% / -1.9% | -0.5 (1.87 / 1.77) | -28.0% / +8.8% | 47.7% | Total 1.5 menos | +71.8% | 🟡 Amarillo |
| 2027-01-03 | Paris FC vs Le Havre AC | 1.34 / 5.00 / 8.00 | -22.8% / +40.7% / +13.5% | 3.5 (2.30 / 1.56) | -82.4% / +43.7% | -1.5 (1.87 / 1.77) | -36.9% / +17.2% | 44.4% | Total 1.5 menos | +154.5% | 🟡 Amarillo |
| 2027-01-03 | Bologna vs Juventus | 3.50 / 3.20 / 2.05 | -7.3% / -3.1% / -11.4% | 2.5 (2.10 / 1.67) | +1.6% / -14.0% | +0.5 (1.71 / 1.95) | -2.7% / -15.6% | 48.8% | Total 1.5 menos | +26.1% | 🟡 Amarillo |
| 2027-01-03 | Como vs Lecce | 1.26 / 5.50 / 8.50 | -8.4% / +6.4% / -30.9% | 3.5 (2.25 / 1.61) | -49.0% / +24.2% | -1.5 (1.74 / 1.91) | -22.8% / +6.2% | 44.1% | Total 1.5 menos | +46.0% | 🟡 Amarillo |
| 2027-01-03 | Internazionale vs Sassuolo | 1.21 / 6.50 / 9.00 | -29.4% / +58.3% / +56.2% | 3.5 (1.80 / 1.95) | +8.9% / -22.8% | -1.5 (1.59 / 2.15) | -42.0% / +36.5% | 62.7% | Empate | +58.3% | 🔴 Rojo |
| 2027-01-03 | Parma vs Napoli | 7.00 / 4.60 / 1.38 | +54.0% / +33.1% / -32.4% | 2.5 (1.65 / 2.20) | -25.5% / +20.4% | +1.5 (1.67 / 2.00) | -15.1% / -1.9% | 42.6% | Total 1.5 menos | +129.7% | 🟡 Amarillo |
| 2027-01-03 | Udinese vs Atalanta | 3.15 / 3.50 / 2.05 | -23.4% / -11.9% / +3.5% | 2.5 (1.62 / 2.20) | +3.9% / -20.6% | +0.5 (1.71 / 1.95) | -15.1% / -1.4% | 59.8% | Total 3.5 más | +32.7% | 🟡 Amarillo |
| 2027-01-03 | Moreirense vs Académico de Viseu | 2.50 / 3.20 / 2.70 | +11.9% / -3.7% / -32.1% | 2.5 (1.95 / 1.71) | -1.2% / -15.3% | -0.5 (2.35 / 1.48) | +5.2% / -18.5% | 51.3% | Total 1.5 menos | +13.3% | 🟡 Amarillo |
| 2027-01-03 | Vitória de Guimaraes vs Rio Ave | 1.54 / 4.10 / 5.25 | -28.0% / +28.7% / +14.9% | 2.5 (1.74 / 1.95) | -20.3% / +5.9% | -0.5 (1.50 / 2.30) | -29.9% / +22.5% | 46.4% | Total 1.5 menos | +92.0% | 🟡 Amarillo |

**Resumen:** 5 verdes, 32 amarillos, 3 rojos, 1 pendientes, 0 terminados sin momio.
Único(s) sin valor: Arsenal–Ipswich Town (mejor EV +30.2%, Empate), Real Madrid–Getafe (mejor EV +53.2%, Empate), Internazionale–Sassuolo (mejor EV +58.3%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
