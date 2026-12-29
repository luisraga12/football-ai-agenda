# Tabla de momios y valor esperado — Semana 7 (Football AI Agenda)

**Partidos:** 2027-01-01 al 2027-01-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-29.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | Leeds United vs Everton | 1.87 / 3.45 / 4.20 | -11.7% / +3.4% / -4.3% | 2.5 (2.10 / 1.71) | +3.3% / -12.9% | -0.5 (1.80 / 1.87) | -15.0% / -1.4% | 48.4% | Total 1.5 menos | +25.8% | 🟡 Amarillo |
| 2027-01-02 | AFC Bournemouth vs Aston Villa | 2.20 / 3.70 / 3.00 | -38.4% / -16.3% / +48.1% | 2.5 (1.59 / 2.30) | -4.7% / -8.0% | -0.5 (2.10 / 1.62) | -41.2% / +17.0% | 42.7% | Visita | +48.1% | 🟡 Amarillo |
| 2027-01-02 | Arsenal vs Ipswich Town | 1.19 / 7.00 / 12.00 | -15.0% / +30.2% / +20.2% | 3.5 (2.15 / 1.69) | -16.5% / +3.4% | -2.5 (2.30 / 1.53) | +1.6% / -14.8% | 40.9% | Doble X2 | +34.5% | 🟡 Amarillo |
| 2027-01-02 | Brentford vs Crystal Palace | 1.62 / 4.30 / 4.70 | -35.0% / +26.5% / +43.9% | 3.5 (2.35 / 1.57) | -38.1% / +15.7% | -0.5 (1.57 / 2.20) | -37.2% / +32.0% | 54.7% | Córners menos 9.5 | +81.5% | 🟢 Verde |
| 2027-01-02 | Brighton & Hove Albion vs Manchester United | 1.69 / 4.10 / 4.50 | -8.7% / +6.0% / -9.5% | 3.5 (2.25 / 1.62) | -49.5% / +26.1% | -0.5 (1.62 / 2.10) | -12.2% / -3.5% | 42.5% | Total 1.5 menos | +40.6% | 🟡 Amarillo |
| 2027-01-02 | Liverpool vs Coventry City | 1.25 / 6.50 / 9.50 | -23.7% / +61.6% / +33.9% | 3.5 (1.87 / 1.87) | -53.2% / +40.2% | -1.5 (1.62 / 2.10) | -38.9% / +31.1% | 51.7% | Total 1.5 menos | +84.5% | 🟡 Amarillo |
| 2027-01-02 | Nottingham Forest vs Fulham | 1.91 / 3.50 / 4.00 | +2.8% / -3.1% / -26.1% | 2.5 (2.00 / 1.77) | +0.2% / -11.7% | -0.5 (1.83 / 1.83) | -1.3% / -15.4% | 46.5% | Córners menos 9.5 | +23.9% | 🟡 Amarillo |
| 2027-01-02 | Sunderland vs Hull City | 2.10 / 3.25 / 3.65 | -11.0% / -0.1% / -1.9% | 2.5 (2.20 / 1.65) | +7.0% / -15.5% | -0.5 (2.00 / 1.69) | -15.2% / -2.6% | 49.6% | Total 1.5 menos | +20.2% | 🟡 Amarillo |
| 2027-01-02 | Espanyol vs Barcelona | 13.00 / 7.50 / 1.17 | +92.6% / +92.8% / -30.2% | 3.5 (1.71 / 2.05) | -80.8% / +82.0% | +2.5 (1.62 / 2.10) | -8.6% / -8.1% | 46.0% | Total 1.5 menos | +234.2% | 🟡 Amarillo |
| 2027-01-02 | Levante vs Valencia | 2.55 / 3.30 / 2.80 | -25.5% / -5.0% / +17.6% | 2.5 (1.91 / 1.83) | +0.4% / -13.1% | -0.5 (2.35 / 1.50) | -31.3% / +6.2% | 51.4% | Visita | +17.6% | 🟡 Amarillo |
| 2027-01-02 | Rayo Vallecano vs Atlético Madrid | 4.50 / 3.95 / 1.71 | -15.6% / -7.6% / -0.8% | 2.5 (1.71 / 2.10) | +16.5% / -32.7% | +0.5 (2.05 / 1.65) | -13.6% / -4.8% | 64.4% | Total 3.5 más | +94.0% | 🟢 Verde |
| 2027-01-02 | Real Sociedad vs Osasuna | 1.65 / 4.20 / 4.80 | -16.4% / +14.6% / +5.1% | 2.5 (1.61 / 2.25) | -9.9% / -1.3% | -0.5 (1.57 / 2.20) | -20.1% / +8.2% | 55.5% | Empate | +14.6% | 🟡 Amarillo |
| 2027-01-02 | AS Monaco vs Nice | 1.95 / 3.80 / 3.60 | -2.3% / +0.3% / -15.2% | 2.5 (1.62 / 2.20) | +3.4% / -20.0% | -0.5 (1.83 / 1.80) | -8.3% / -10.1% | 61.6% | Total 3.5 más | +36.6% | 🟡 Amarillo |
| 2027-01-02 | Brest vs Marseille | 2.60 / 3.65 / 2.50 | -0.4% / +10.1% / -21.2% | 2.5 (1.65 / 2.15) | -14.9% / +3.8% | +0.5 (1.50 / 2.35) | +2.7% / -25.9% | 52.2% | Total 1.5 menos | +31.1% | 🟡 Amarillo |
| 2027-01-02 | Lorient vs AJ Auxerre | 1.71 / 3.70 / 4.90 | -14.7% / +14.0% / -4.7% | 2.5 (2.00 / 1.77) | -11.3% / -1.6% | -0.5 (1.65 / 2.05) | -18.2% / +3.0% | 41.7% | Total 1.5 menos | +78.2% | 🟡 Amarillo |
| 2027-01-02 | Toulouse vs Angers | 1.50 / 4.50 / 5.75 | -6.2% / +1.1% / -13.8% | 2.5 (1.61 / 2.25) | +2.0% / -17.9% | -1.5 (2.25 / 1.56) | +6.6% / -18.2% | 54.2% | Total 3.5 más | +30.3% | 🟡 Amarillo |
| 2027-01-02 | Troyes vs Stade Rennais | 3.50 / 3.75 / 2.00 | -25.6% / -7.7% / +8.2% | 2.5 (1.57 / 2.30) | +5.5% / -24.4% | +0.5 (1.80 / 1.87) | -17.4% / +1.2% | 64.0% | Total 3.5 más | +65.1% | 🟢 Verde |
| 2027-01-02 | AS Roma vs Frosinone | 1.43 / 5.00 / 5.25 | -5.1% / +3.4% / -33.0% | 4.5 (2.25 / 1.61) | +71.2% / -61.6% | -1.5 (1.91 / 1.74) | -15.4% / -3.1% | 67.0% | Más 4.5 | +71.2% | 🟢 Verde |
| 2027-01-02 | Cagliari vs Genoa | 2.60 / 2.90 / 2.75 | -20.0% / +5.1% / -9.3% | 2.5 (2.45 / 1.51) | -0.9% / -9.9% | -0.5 (2.50 / 1.44) | -23.0% / -0.0% | 40.3% | Total 1.5 menos | +94.4% | 🟢 Verde |
| 2027-01-02 | Fiorentina vs Lazio | 3.25 / 3.65 / 1.95 | +3.5% / -14.6% / -12.6% | 2.5 (1.57 / 2.30) | +0.8% / -17.6% | +0.5 (1.74 / 1.91) | -3.8% / -14.5% | 51.1% | Total 3.5 más | +34.5% | 🟡 Amarillo |
| 2027-01-02 | Monza vs AC Milan | 4.40 / 3.70 / 1.69 | -7.8% / +4.5% / -14.2% | 2.5 (1.71 / 2.05) | -15.8% / +4.3% | +0.5 (2.05 / 1.65) | +0.9% / -16.4% | 48.6% | Total 1.5 menos | +41.0% | 🟡 Amarillo |
| 2027-01-02 | Torino vs Venezia | 2.20 / 3.10 / 3.15 | +7.5% / -6.0% / -34.5% | 2.5 (1.95 / 1.77) | -8.0% / -6.5% | -0.5 (2.15 / 1.59) | +5.0% / -18.8% | 47.1% | Total 1.5 menos | +52.9% | 🟡 Amarillo |
| 2027-01-02 | Sporting CP vs Santa Clara | pendiente | — | — | — | — | — | 52.2% | — | — | ⏳ Pendiente |
| 2027-01-03 | Chelsea vs Newcastle United | 1.83 / 3.90 / 3.85 | -19.0% / +8.5% / +7.8% | 2.5 (1.56 / 2.40) | -6.4% / -4.4% | -0.5 (1.74 / 1.91) | -23.1% / +6.6% | 58.8% | AH visitante +0.5 | +8.8% | 🟡 Amarillo |
| 2027-01-03 | Manchester City vs Tottenham Hotspur | 1.61 / 4.40 / 4.70 | -11.2% / +19.5% / -17.5% | 3.5 (2.20 / 1.65) | -58.2% / +33.2% | -0.5 (1.56 / 2.25) | -14.0% / +0.6% | 49.1% | Total 1.5 menos | +79.5% | 🟡 Amarillo |
| 2027-01-03 | Celta Vigo vs Deportivo | 1.91 / 3.55 / 3.95 | -13.1% / +2.7% / +0.8% | 2.5 (2.00 / 1.77) | +9.7% / -20.1% | -0.5 (1.83 / 1.83) | -16.5% / -0.2% | 54.7% | Más 2.5 | +9.7% | 🟡 Amarillo |
| 2027-01-03 | Málaga vs Elche | 2.50 / 3.55 / 2.65 | -4.3% / +4.9% / -14.7% | 2.5 (1.71 / 2.10) | -5.9% / -5.3% | -0.5 (2.35 / 1.50) | -10.1% / -7.4% | 54.8% | Total 1.5 menos | +6.6% | 🟡 Amarillo |
| 2027-01-03 | Racing Santander vs Athletic Club | 4.20 / 4.20 / 1.71 | +9.0% / +3.8% / -15.4% | 3.5 (2.15 / 1.67) | +29.4% / -33.6% | +0.5 (2.05 / 1.65) | +3.9% / -18.8% | 60.0% | Más 3.5 | +29.4% | 🟢 Verde |
| 2027-01-03 | Real Madrid vs Getafe | 1.09 / 11.00 / 20.00 | -11.6% / +53.2% / +0.4% | 3.5 (1.80 / 1.95) | -35.2% / +24.9% | -2.5 (1.80 / 1.87) | -19.9% / +3.8% | 38.4% | Empate | +53.2% | 🔴 Rojo |
| 2027-01-03 | Villarreal vs Sevilla | 1.91 / 3.80 / 3.65 | -16.7% / +3.9% / +6.0% | 2.5 (1.61 / 2.30) | -3.3% / -8.5% | -0.5 (1.83 / 1.80) | -20.0% / +1.5% | 58.0% | AH visitante +0.5 | +6.5% | 🟡 Amarillo |
| 2027-01-03 | Le Mans vs Lyon | 3.85 / 3.55 / 1.95 | -1.7% / +6.3% / -13.1% | 2.5 (1.91 / 1.83) | -1.9% / -10.9% | +0.5 (1.80 / 1.83) | -0.1% / -18.4% | 51.1% | Total 1.5 menos | +20.7% | 🟡 Amarillo |
| 2027-01-03 | Lens vs Paris Saint-Germain | 4.60 / 4.40 / 1.61 | -23.2% / +4.5% / -4.3% | 3.5 (2.05 / 1.69) | -52.0% / +29.4% | +0.5 (2.20 / 1.54) | -11.1% / -8.2% | 48.4% | Total 1.5 menos | +68.9% | 🟡 Amarillo |
| 2027-01-03 | Lille vs Strasbourg | 1.95 / 3.55 / 3.75 | -24.8% / +14.7% / +9.4% | 2.5 (1.87 / 1.87) | -13.1% / +0.1% | -0.5 (1.87 / 1.80) | -28.0% / +10.7% | 47.7% | Total 1.5 menos | +71.5% | 🟡 Amarillo |
| 2027-01-03 | Paris FC vs Le Havre AC | 1.34 / 5.25 / 8.50 | -22.8% / +47.7% / +20.6% | 3.5 (2.30 / 1.57) | -82.4% / +45.1% | -1.5 (1.87 / 1.80) | -36.9% / +19.2% | 44.4% | Total 1.5 menos | +153.7% | 🟡 Amarillo |
| 2027-01-03 | Bologna vs Juventus | 3.60 / 3.20 / 2.00 | -4.7% / -3.1% / -13.5% | 2.5 (2.10 / 1.69) | +1.6% / -12.8% | +0.5 (1.74 / 1.95) | -1.2% / -15.6% | 48.8% | Total 1.5 menos | +27.9% | 🟡 Amarillo |
| 2027-01-03 | Como vs Lecce | 1.25 / 5.75 / 9.00 | -9.3% / +11.3% / -26.9% | 3.5 (2.20 / 1.62) | -50.2% / +25.7% | -1.5 (1.71 / 1.95) | -23.9% / +8.6% | 44.1% | Total 1.5 menos | +48.6% | 🟡 Amarillo |
| 2027-01-03 | Internazionale vs Sassuolo | 1.21 / 6.50 / 9.00 | -29.4% / +58.3% / +56.2% | 3.5 (1.80 / 1.95) | +8.9% / -22.8% | -1.5 (1.57 / 2.20) | -42.6% / +39.7% | 62.7% | Empate | +58.3% | 🔴 Rojo |
| 2027-01-03 | Parma vs Napoli | 7.00 / 4.60 / 1.38 | +54.0% / +33.1% / -32.4% | 2.5 (1.62 / 2.20) | -26.4% / +20.4% | +1.5 (1.67 / 2.00) | -15.1% / -1.9% | 42.6% | Total 1.5 menos | +128.4% | 🟡 Amarillo |
| 2027-01-03 | Udinese vs Atalanta | 3.15 / 3.50 / 2.05 | -23.4% / -11.9% / +3.5% | 2.5 (1.62 / 2.20) | +3.9% / -20.6% | +0.5 (1.71 / 1.95) | -15.1% / -1.4% | 59.8% | Total 3.5 más | +32.4% | 🟡 Amarillo |
| 2027-01-03 | Moreirense vs Académico de Viseu | 2.50 / 3.20 / 2.70 | +12.0% / -4.9% / -31.2% | 2.5 (1.95 / 1.71) | +1.3% / -17.5% | -0.5 (2.35 / 1.48) | +5.2% / -18.5% | 52.4% | Local | +12.0% | 🟡 Amarillo |
| 2027-01-03 | Vitória de Guimaraes vs Rio Ave | 1.54 / 4.00 / 5.25 | -27.7% / +23.9% / +16.1% | 2.5 (1.67 / 2.00) | -22.1% / +6.6% | -0.5 (1.49 / 2.30) | -30.2% / +22.1% | 47.2% | Total 1.5 menos | +83.0% | 🟡 Amarillo |

**Resumen:** 6 verdes, 32 amarillos, 2 rojos, 1 pendientes, 0 terminados sin momio.
Único(s) sin valor: Real Madrid–Getafe (mejor EV +53.2%, Empate), Internazionale–Sassuolo (mejor EV +58.3%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
