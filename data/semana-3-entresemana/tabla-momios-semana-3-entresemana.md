# Tabla de momios y valor esperado — Semana 3 entre semana (Football AI Agenda)

**Partidos:** 2026-11-30 al 2026-12-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-11-30.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-3-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | Monterrey vs Guadalajara | 2.40 / 3.20 / 3.00 | -13.0% / +2.4% / -4.7% | 2.5 (1.91 / 1.80) | -11.7% / -3.3% | -0.5 (2.25 / 1.54) | -18.5% / -1.8% | 47.2% | Empate | +2.4% | 🟡 Amarillo |
| 2026-12-02 | Toluca vs Cruz Azul | 2.00 / 3.70 / 3.30 | -28.7% / +0.7% / +22.6% | 3.5 (2.30 / 1.56) | +12.6% / -20.6% | -0.5 (1.91 / 1.74) | -32.0% / +12.0% | 59.6% | Visita | +22.6% | 🟡 Amarillo |
| 2026-11-30 | Benfica vs FC Famalicao | 1.15 / 8.00 / 14.00 | -49.3% / +114.4% / +309.8% | 3.5 (2.00 / 1.77) | +38.4% / -45.5% | -2.5 (2.20 / 1.59) | -33.2% / +10.6% | 64.8% | Visita | +309.8% | 🔴 Rojo |
| 2026-11-30 | Casa Pia vs Braga | 7.00 / 4.30 / 1.48 | +187.8% / +29.7% / -57.6% | 2.5 (1.95 / 1.80) | +1.5% / -13.6% | +1.5 (1.51 / 2.40) | +7.8% / -31.1% | 52.5% | Local | +187.8% | 🟡 Amarillo |
| 2026-11-30 | Odense Boldklub vs FC Nordsjælland | 3.85 / 4.10 / 1.80 | +61.0% / +9.4% / -43.3% | 3.5 (2.35 / 1.54) | +71.7% / -58.5% | +0.5 (1.95 / 1.74) | +33.7% / -45.2% | 65.6% | Más 3.5 | +71.7% | 🟢 Verde |
| 2026-12-02 | Athletico-PR vs São Paulo | 1.53 / 4.10 / 5.75 | -47.5% / +12.2% / +120.0% | 2.5 (1.80 / 1.91) | +7.8% / -23.4% | -0.5 (1.49 / 2.40) | -48.8% / +57.5% | 56.9% | Visita | +120.0% | 🟡 Amarillo |
| 2026-12-02 | Bahia vs Atlético-MG | 1.95 / 3.65 / 3.50 | -5.7% / +17.4% / -31.7% | 2.5 (1.65 / 2.10) | -29.6% / +20.1% | -0.5 (1.87 / 1.77) | -9.7% / -8.6% | 40.5% | Menos 2.5 | +20.1% | 🟡 Amarillo |
| 2026-12-02 | Cruzeiro vs Internacional | 2.45 / 3.60 / 2.60 | +33.5% / -8.2% / -48.0% | 2.5 (1.59 / 2.20) | -5.2% / -11.3% | -0.5 (2.25 / 1.54) | +22.6% / -29.9% | 52.5% | Local | +33.5% | 🟡 Amarillo |
| 2026-12-02 | Flamengo vs Chapecoense | 1.07 / 12.00 / 19.00 | -40.6% / +195.9% / +277.9% | 4.5 (2.15 / 1.62) | -26.4% / +6.9% | -2.5 (1.65 / 2.05) | -36.0% / +25.3% | 55.7% | Visita | +277.9% | 🔴 Rojo |
| 2026-12-02 | Grêmio vs Mirassol | 1.77 / 3.75 / 4.10 | -33.3% / +21.6% / +22.6% | 2.5 (1.77 / 1.95) | -19.1% / +6.0% | -0.5 (1.71 / 1.95) | -35.4% / +21.7% | 47.0% | Visita | +22.6% | 🟡 Amarillo |
| 2026-12-02 | Palmeiras vs Coritiba | 2.40 / 3.60 / 2.65 | -5.3% / +11.4% / -21.5% | 2.5 (1.61 / 2.15) | -20.6% / +8.7% | -0.5 (2.30 / 1.53) | -9.3% / -7.6% | 50.4% | Empate | +11.4% | 🟡 Amarillo |
| 2026-12-02 | Red Bull Bragantino vs Fluminense | 1.83 / 3.70 / 3.90 | -37.6% / +26.0% / +24.5% | 2.5 (1.71 / 2.00) | -27.0% / +14.8% | -0.5 (1.77 / 1.87) | -39.8% / +23.3% | 43.1% | Empate | +26.0% | 🟡 Amarillo |
| 2026-12-02 | Remo vs Corinthians | 4.90 / 3.90 / 1.65 | +38.2% / -15.3% / -17.6% | 2.5 (1.87 / 1.83) | +25.9% / -40.1% | +0.5 (2.15 / 1.59) | +7.3% / -20.5% | 49.6% | Local | +38.2% | 🟡 Amarillo |
| 2026-12-02 | Santos vs Botafogo | 1.80 / 3.95 / 3.95 | -16.5% / +18.2% / -6.3% | 3.5 (2.25 / 1.57) | -63.7% / +31.8% | -0.5 (1.71 / 1.95) | -20.5% / +4.7% | 49.6% | Menos 3.5 | +31.8% | 🟡 Amarillo |
| 2026-12-02 | Vasco da Gama vs Vitória | 1.44 / 4.60 / 6.50 | -18.5% / +11.4% / +25.7% | 2.5 (1.65 / 2.15) | +5.0% / -22.2% | -1.5 (2.15 / 1.59) | +1.9% / -16.4% | 54.5% | Visita | +25.7% | 🔴 Rojo |
| 2026-12-01 | Atlético Bucaramanga vs Deportivo Cali | 2.20 / 3.10 / 3.10 | +13.3% / -17.2% / -32.5% | 2.5 (2.10 / 1.65) | +24.3% / -32.9% | -0.5 (2.15 / 1.59) | +10.8% / -23.0% | 54.7% | Más 2.5 | +24.3% | 🟡 Amarillo |
| 2026-12-01 | América de Cali vs Millonarios | 2.25 / 2.80 / 3.35 | -7.0% / -8.7% / -12.7% | 2.5 (2.25 / 1.57) | +1.7% / -13.9% | -0.5 (2.20 / 1.56) | -9.1% / -8.7% | 46.4% | Más 2.5 | +1.7% | 🟡 Amarillo |
| 2026-12-02 | Once Caldas vs Independiente Medellín | 2.00 / 3.15 / 3.55 | -37.7% / +0.1% / +31.5% | 2.5 (2.00 / 1.69) | -12.2% / -5.2% | -0.5 (1.95 / 1.71) | -39.1% / +18.0% | 42.3% | Visita | +31.5% | 🟡 Amarillo |
| 2026-12-02 | Atlético Nacional vs Independiente Santa Fe | 1.51 / 3.90 / 5.50 | -50.1% / +5.9% / +119.4% | 2.5 (1.71 / 1.95) | -0.3% / -18.3% | -0.5 (1.50 / 2.35) | -50.6% / +57.6% | 54.5% | Visita | +119.4% | 🟡 Amarillo |
| 2026-12-01 | Coventry City vs Ipswich Town | 2.40 / 3.50 / 2.95 | +13.2% / -2.7% / -26.1% | 2.5 (1.69 / 2.15) | +0.8% / -13.3% | -0.5 (2.25 / 1.57) | +6.1% / -17.0% | 57.5% | Local | +13.2% | 🟡 Amarillo |
| 2026-12-02 | Chelsea vs Crystal Palace | 1.59 / 4.50 / 5.25 | -21.7% / +23.6% / +22.2% | 3.5 (2.25 / 1.62) | -16.9% / +2.5% | -0.5 (1.54 / 2.30) | -24.1% / +16.7% | 55.6% | Empate | +23.6% | 🟡 Amarillo |
| 2026-12-02 | Hull City vs Nottingham Forest | 3.95 / 3.60 / 1.95 | +99.1% / -1.5% / -56.6% | 2.5 (1.91 / 1.87) | +9.0% / -19.8% | +0.5 (1.83 / 1.87) | +42.6% / -58.4% | 53.6% | Local | +99.1% | 🟡 Amarillo |
| 2026-12-02 | Liverpool vs Sunderland | 1.31 / 5.75 / 9.00 | -28.9% / +60.2% / +61.5% | 3.5 (2.40 / 1.57) | -77.4% / +42.3% | -1.5 (1.80 / 1.87) | -27.1% / +11.3% | 39.4% | Visita | +61.5% | 🔴 Rojo |
| 2026-12-02 | Manchester City vs Leeds United | 1.65 / 4.30 / 4.90 | -47.5% / +26.7% / +89.3% | 2.5 (1.59 / 2.35) | -22.9% / +20.8% | -0.5 (1.59 / 2.20) | -49.3% / +49.8% | 46.4% | Visita | +89.3% | 🟡 Amarillo |
| 2026-12-02 | AFC Bournemouth vs Brighton & Hove Albion | 2.25 / 3.55 / 3.15 | +24.5% / -4.6% / -43.9% | 2.5 (1.69 / 2.15) | -19.0% / +11.9% | -0.5 (2.10 / 1.65) | +16.2% / -26.5% | 39.5% | Local | +24.5% | 🟡 Amarillo |
| 2026-12-02 | Aston Villa vs Everton | 1.95 / 3.70 / 3.70 | +2.4% / -2.2% / -21.8% | 2.5 (1.71 / 2.15) | +0.8% / -11.4% | -0.5 (1.87 / 1.83) | -2.0% / -12.8% | 53.6% | Local | +2.4% | 🟡 Amarillo |
| 2026-12-02 | Brentford vs Arsenal | 3.80 / 3.75 / 1.95 | +84.7% / +11.9% / -57.9% | 2.5 (1.77 / 2.05) | -14.9% / +6.4% | +0.5 (1.83 / 1.87) | +43.8% / -59.7% | 46.3% | Local | +84.7% | 🟡 Amarillo |
| 2026-12-02 | Newcastle United vs Manchester United | 2.30 / 3.85 / 2.85 | +37.5% / -13.1% / -49.7% | 3.5 (2.20 / 1.69) | +4.7% / -11.4% | -0.5 (2.20 / 1.61) | +31.5% / -35.4% | 45.5% | Local | +37.5% | 🟡 Amarillo |
| 2026-12-03 | Tottenham Hotspur vs Fulham | 1.71 / 3.90 / 4.60 | -11.5% / +18.2% / -17.0% | 2.5 (1.74 / 2.05) | -24.3% / +15.9% | -0.5 (1.65 / 2.10) | -15.0% / +1.6% | 38.6% | Empate | +18.2% | 🟡 Amarillo |
| 2026-11-30 | Espanyol vs Getafe | 2.10 / 3.15 / 3.90 | -8.6% / +5.3% / -10.1% | 2.5 (2.35 / 1.59) | +1.4% / -9.7% | -0.5 (2.00 / 1.71) | -13.0% / -3.2% | 43.5% | Empate | +5.3% | 🟡 Amarillo |
| 2026-12-02 | Real Sociedad vs Real Madrid | 5.75 / 5.00 / 1.48 | +67.0% / +13.3% / -28.7% | 3.5 (1.80 / 2.00) | +28.7% / -43.0% | +1.5 (1.67 / 2.10) | -13.8% / +1.4% | 56.2% | Local | +67.0% | 🟡 Amarillo |
| 2026-12-02 | Barcelona vs Atlético Madrid | 1.39 / 5.75 / 6.50 | -47.7% / +54.1% / +131.8% | 3.5 (1.71 / 2.10) | +9.5% / -24.2% | -1.5 (1.91 / 1.80) | -42.7% / +26.0% | 63.4% | Visita | +131.8% | 🟡 Amarillo |
| 2026-11-30 | Lecce vs Atalanta | 4.20 / 3.95 / 1.71 | +34.9% / -0.1% / -27.0% | 3.5 (2.10 / 1.71) | +26.6% / -31.9% | +0.5 (2.05 / 1.69) | +17.7% / -28.0% | 59.6% | Local | +34.9% | 🟡 Amarillo |
| 2026-11-30 | Cagliari vs AC Milan | 4.70 / 3.60 / 1.69 | +43.9% / -10.9% / -24.6% | 2.5 (1.80 / 1.95) | +14.1% / -28.5% | +0.5 (2.10 / 1.67) | +16.3% / -25.6% | 55.5% | Local | +43.9% | 🟡 Amarillo |
| 2026-12-02 | New England Revolution vs Philadelphia Union | 2.80 / 3.45 / 2.30 | +9.6% / +16.5% / -37.7% | 2.5 (1.62 / 2.30) | -29.3% / +29.9% | +0.5 (1.56 / 2.30) | +13.4% / -37.7% | 44.9% | Menos 2.5 | +29.9% | 🟡 Amarillo |
| 2026-12-02 | FC Dallas vs Portland Timbers | pendiente | — | — | — | — | — | 55.9% | — | — | ⏳ Pendiente |
| 2026-12-02 | St. Louis CITY SC vs LAFC | 2.50 / 3.45 / 2.55 | +6.6% / -6.8% / -22.6% | 2.5 (1.61 / 2.30) | +7.3% / -23.7% | +0.5 (1.49 / 2.45) | +3.6% / -25.7% | 64.2% | Más 2.5 | +7.3% | 🟡 Amarillo |
| 2026-12-02 | San Jose Earthquakes vs Houston Dynamo FC | 2.05 / 3.50 / 3.25 | -2.4% / -4.1% / -18.8% | 2.5 (1.71 / 2.10) | +5.5% / -19.2% | -0.5 (2.00 / 1.71) | -4.7% / -10.2% | 58.8% | Más 2.5 | +5.5% | 🟡 Amarillo |
| 2026-11-30 | Goztepe vs Trabzonspor (Bet 365) | 11.00 / 4.00 / 1.36 | +283.4% / +27.3% / -54.5% | — | — | — | — | 46.5% | Local | +283.4% | 🔴 Rojo |
| 2026-11-30 | Besiktas vs Galatasaray | 2.05 / 3.75 / 3.35 | -23.2% / +5.3% / +15.4% | 2.5 (1.67 / 2.15) | -0.0% / -14.0% | -0.5 (2.00 / 1.74) | -25.1% / +8.9% | 58.3% | Visita | +15.4% | 🟡 Amarillo |

**Resumen:** 1 verdes, 33 amarillos, 5 rojos, 1 pendientes, 0 terminados sin momio.
Único(s) sin valor: Benfica–FC Famalicao (mejor EV +309.8%, Visita), Flamengo–Chapecoense (mejor EV +277.9%, Visita), Vasco da Gama–Vitória (mejor EV +25.7%, Visita), Liverpool–Sunderland (mejor EV +61.5%, Visita), Goztepe–Trabzonspor (mejor EV +283.4%, Local).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
