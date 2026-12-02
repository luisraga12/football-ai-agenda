# Tabla de momios y valor esperado — Semana 3 entre semana (Football AI Agenda)

**Partidos:** 2026-11-30 al 2026-12-03, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-02.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-3-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | Monterrey vs Guadalajara | 2.30 / 3.35 / 3.00 | -16.6% / +7.2% / -4.7% | 2.5 (1.91 / 1.80) | -11.7% / -3.3% | -0.5 (2.20 / 1.56) | -20.3% / -0.8% | 47.2% | Córners menos 10.5 | +27.2% | 🟡 Amarillo |
| 2026-12-02 | Toluca vs Cruz Azul | 2.10 / 3.80 / 3.10 | -25.1% / +3.4% / +15.2% | 2.5 (1.56 / 2.35) | -2.9% / -11.7% | -0.5 (2.05 / 1.69) | -26.9% / +8.7% | 59.6% | DNB visitante | +17.3% | 🟡 Amarillo |
| 2026-11-30 | Benfica vs FC Famalicao | 1.15 / 8.00 / 14.00 | -49.3% / +114.4% / +309.8% | 3.5 (2.00 / 1.77) | +38.4% / -45.5% | -2.5 (2.20 / 1.59) | -33.2% / +10.6% | 64.8% | Visita | +309.8% | 🔴 Rojo |
| 2026-11-30 | Casa Pia vs Braga | 7.00 / 4.30 / 1.48 | +187.8% / +29.7% / -57.6% | 2.5 (1.95 / 1.80) | +1.5% / -13.6% | +1.5 (1.51 / 2.40) | +7.8% / -31.1% | 52.5% | Local | +187.8% | 🟡 Amarillo |
| 2026-11-30 | Odense Boldklub vs FC Nordsjælland | 3.85 / 4.10 / 1.80 | +61.0% / +9.4% / -43.3% | 3.5 (2.35 / 1.54) | +71.7% / -58.5% | +0.5 (1.95 / 1.74) | +33.7% / -45.2% | 65.6% | Más 3.5 | +71.7% | 🟢 Verde |
| 2026-12-02 | Athletico-PR vs São Paulo | 1.50 / 4.10 / 6.50 | -48.4% / +12.2% / +148.7% | 2.5 (2.10 / 1.69) | +25.8% / -32.2% | -1.5 (2.45 / 1.49) | -32.5% / +7.8% | 56.9% | Visita | +148.7% | 🟡 Amarillo |
| 2026-12-02 | Bahia vs Atlético-MG | 1.80 / 4.00 / 3.85 | -13.0% / +28.7% / -24.9% | 3.5 (2.35 / 1.56) | -90.1% / +49.0% | -0.5 (1.74 / 1.95) | -15.9% / +0.9% | 40.5% | Menos 3.5 | +49.0% | 🟡 Amarillo |
| 2026-12-02 | Cruzeiro vs Internacional | 2.10 / 3.85 / 3.10 | +14.4% / -1.8% / -38.0% | 3.5 (2.20 / 1.62) | -12.0% / -2.5% | -0.5 (2.00 / 1.74) | +9.0% / -20.8% | 52.5% | Local | +14.4% | 🟡 Amarillo |
| 2026-12-02 | Flamengo vs Chapecoense | 1.07 / 13.00 / 21.00 | -40.6% / +220.5% / +317.7% | 4.5 (2.10 / 1.69) | -28.1% / +11.1% | -2.5 (1.62 / 2.15) | -36.8% / +31.4% | 55.7% | Visita | +317.7% | 🔴 Rojo |
| 2026-12-02 | Grêmio vs Mirassol | 1.83 / 3.70 / 4.20 | -30.9% / +20.0% / +25.6% | 2.5 (1.83 / 1.91) | -16.2% / +3.6% | -0.5 (1.77 / 1.95) | -33.3% / +21.7% | 47.0% | Córners menos 9.5 | +59.8% | 🟢 Verde |
| 2026-12-02 | Palmeiras vs Coritiba | 2.65 / 3.60 / 2.45 | +4.5% / +11.4% / -27.5% | 2.5 (1.65 / 2.15) | -18.7% / +8.7% | +0.5 (1.53 / 2.35) | +7.4% / -30.4% | 50.4% | DNB local | +20.4% | 🟡 Amarillo |
| 2026-12-02 | Red Bull Bragantino vs Fluminense | 1.59 / 4.30 / 5.25 | -46.0% / +46.4% / +67.6% | 2.5 (1.59 / 2.30) | -32.4% / +32.1% | -0.5 (1.54 / 2.30) | -47.6% / +51.7% | 43.1% | DNB visitante | +81.3% | 🟡 Amarillo |
| 2026-12-02 | Remo vs Corinthians | 4.50 / 3.55 / 1.80 | +26.9% / -22.9% / -9.9% | 2.5 (1.95 / 1.80) | +31.4% / -41.2% | +0.5 (1.95 / 1.74) | -2.5% / -12.8% | 49.6% | Más 2.5 | +31.4% | 🟡 Amarillo |
| 2026-12-02 | Santos vs Botafogo | 1.74 / 4.10 / 4.10 | -19.3% / +22.7% / -2.7% | 3.5 (2.25 / 1.61) | -63.7% / +34.7% | -0.5 (1.69 / 2.05) | -21.7% / +10.0% | 49.6% | Menos 3.5 | +34.7% | 🟡 Amarillo |
| 2026-12-02 | Vasco da Gama vs Vitória | 1.45 / 4.60 / 6.50 | -17.9% / +11.4% / +25.7% | 2.5 (1.59 / 2.25) | +1.3% / -18.5% | -1.5 (2.15 / 1.62) | +1.9% / -14.5% | 54.5% | Visita | +25.7% | 🔴 Rojo |
| 2026-12-01 | Atlético Bucaramanga vs Deportivo Cali | 2.20 / 3.10 / 3.10 | +13.3% / -17.2% / -32.5% | 2.5 (2.10 / 1.65) | +24.3% / -32.9% | -0.5 (2.15 / 1.59) | +10.8% / -23.0% | 54.7% | Más 2.5 | +24.3% | 🟡 Amarillo |
| 2026-12-01 | América de Cali vs Millonarios | 2.20 / 2.85 / 3.35 | -9.1% / -7.1% / -12.7% | 2.5 (2.25 / 1.57) | +1.7% / -13.9% | -0.5 (2.15 / 1.59) | -11.2% / -6.8% | 46.4% | Más 2.5 | +1.7% | 🟡 Amarillo |
| 2026-12-02 | Once Caldas vs Independiente Medellín | 2.05 / 3.15 / 3.60 | -36.1% / +0.1% / +33.3% | 2.5 (2.05 / 1.71) | -10.0% / -3.8% | -0.5 (2.00 / 1.71) | -37.7% / +18.0% | 42.3% | DNB visitante | +35.8% | 🟡 Amarillo |
| 2026-12-02 | Atlético Nacional vs Independiente Santa Fe | 1.49 / 4.10 / 5.75 | -51.0% / +11.3% / +129.4% | 2.5 (1.74 / 2.00) | +1.2% / -16.3% | -1.5 (2.35 / 1.51) | -37.1% / +10.8% | 54.5% | DNB visitante | +140.4% | 🟡 Amarillo |
| 2026-12-01 | Coventry City vs Ipswich Town | 2.35 / 3.50 / 3.00 | +10.8% / -2.7% / -24.8% | 2.5 (1.69 / 2.20) | +0.8% / -11.3% | -0.5 (2.25 / 1.59) | +6.1% / -16.1% | 57.5% | Local | +10.8% | 🟡 Amarillo |
| 2026-12-02 | Chelsea vs Crystal Palace | 1.62 / 4.30 / 5.00 | -19.9% / +18.1% / +16.4% | 3.5 (2.30 / 1.61) | -15.1% / +1.3% | -0.5 (1.56 / 2.25) | -23.4% / +14.1% | 55.6% | Córners menos 9.5 | +44.2% | 🟢 Verde |
| 2026-12-02 | Hull City vs Nottingham Forest | 4.00 / 3.50 / 1.95 | +101.6% / -4.2% / -56.6% | 2.5 (2.05 / 1.77) | +17.1% / -24.1% | +0.5 (1.83 / 1.87) | +42.6% / -58.4% | 53.6% | Local | +101.6% | 🟡 Amarillo |
| 2026-12-02 | Liverpool vs Sunderland | 1.30 / 5.75 / 10.00 | -29.4% / +60.2% / +79.4% | 2.5 (1.61 / 2.35) | -25.4% / +25.8% | -1.5 (1.80 / 1.91) | -27.1% / +13.6% | 39.4% | Visita | +79.4% | 🔴 Rojo |
| 2026-12-02 | Manchester City vs Leeds United | 1.67 / 4.10 / 4.90 | -46.8% / +20.8% / +89.3% | 2.5 (1.67 / 2.20) | -19.0% / +13.1% | -0.5 (1.61 / 2.20) | -48.8% / +49.8% | 46.4% | Visita | +89.3% | 🟡 Amarillo |
| 2026-12-02 | AFC Bournemouth vs Brighton & Hove Albion | 2.15 / 3.50 / 3.30 | +18.9% / -6.0% / -41.2% | 2.5 (1.74 / 2.10) | -16.6% / +9.3% | -0.5 (2.05 / 1.67) | +13.4% / -25.5% | 39.5% | Córners menos 9.5 | +22.6% | 🟡 Amarillo |
| 2026-12-02 | Aston Villa vs Everton | 1.95 / 3.70 / 3.80 | +2.4% / -2.2% / -19.7% | 2.5 (1.80 / 2.00) | +5.8% / -17.6% | -0.5 (1.87 / 1.83) | -2.0% / -12.8% | 53.6% | Córners menos 9.5 | +11.4% | 🟡 Amarillo |
| 2026-12-02 | Brentford vs Arsenal | 3.75 / 3.60 / 2.00 | +82.3% / +7.4% / -56.9% | 2.5 (1.80 / 2.00) | -13.4% / +3.8% | +0.5 (1.80 / 1.91) | +41.2% / -58.9% | 46.3% | DNB local | +85.4% | 🟢 Verde |
| 2026-12-02 | Newcastle United vs Manchester United | 2.40 / 3.75 / 2.75 | +43.5% / -15.3% / -51.5% | 3.5 (2.35 / 1.59) | +11.8% / -16.8% | -0.5 (2.25 / 1.57) | +34.5% / -36.8% | 45.5% | Local | +43.5% | 🟡 Amarillo |
| 2026-12-03 | Tottenham Hotspur vs Fulham | 1.77 / 3.80 / 4.60 | -8.6% / +15.2% / -17.0% | 2.5 (1.83 / 1.95) | -20.3% / +10.4% | -0.5 (1.69 / 2.05) | -12.7% / -0.9% | 38.6% | Córners menos 9.5 | +18.9% | 🟡 Amarillo |
| 2026-11-30 | Espanyol vs Getafe | 2.10 / 3.15 / 3.90 | -8.6% / +5.3% / -10.1% | 2.5 (2.35 / 1.59) | +1.4% / -9.7% | -0.5 (2.00 / 1.71) | -13.0% / -3.2% | 43.5% | Empate | +5.3% | 🟡 Amarillo |
| 2026-12-02 | Real Sociedad vs Real Madrid | 6.00 / 5.50 / 1.43 | +74.3% / +24.6% / -31.1% | 3.5 (1.74 / 2.10) | +24.5% / -40.2% | +1.5 (1.71 / 2.00) | -11.4% / -3.4% | 56.2% | Local | +74.3% | 🟡 Amarillo |
| 2026-12-02 | Barcelona vs Atlético Madrid | 1.40 / 5.50 / 6.50 | -47.4% / +47.4% / +131.8% | 3.5 (1.87 / 1.95) | +19.4% / -29.5% | -1.5 (1.91 / 1.80) | -42.7% / +26.0% | 63.4% | DNB visitante | +143.2% | 🟡 Amarillo |
| 2026-11-30 | Lecce vs Atalanta | 4.20 / 3.95 / 1.71 | +34.9% / -0.1% / -27.0% | 3.5 (2.10 / 1.71) | +26.6% / -31.9% | +0.5 (2.05 / 1.69) | +17.7% / -28.0% | 59.6% | Local | +34.9% | 🟡 Amarillo |
| 2026-11-30 | Cagliari vs AC Milan | 4.70 / 3.60 / 1.69 | +43.9% / -10.9% / -24.6% | 2.5 (1.80 / 1.95) | +14.1% / -28.5% | +0.5 (2.10 / 1.67) | +16.3% / -25.6% | 55.5% | Local | +43.9% | 🟡 Amarillo |
| 2026-12-02 | New England Revolution vs Philadelphia Union | 2.75 / 3.30 / 2.40 | +7.7% / +11.4% / -35.0% | 2.5 (1.74 / 2.05) | -24.2% / +15.8% | +0.5 (1.54 / 2.30) | +12.3% / -37.7% | 44.9% | DNB local | +18.7% | 🟡 Amarillo |
| 2026-12-02 | FC Dallas vs Portland Timbers (Final 0–0) | pendiente | — | — | — | — | — | 55.9% | — | — | 🏁 Terminado sin momio |
| 2026-12-02 | St. Louis CITY SC vs LAFC | 2.75 / 3.20 / 2.45 | +17.3% / -13.5% / -25.7% | 2.5 (1.83 / 1.95) | +22.5% / -35.2% | +0.5 (1.51 / 2.40) | +5.4% / -27.2% | 64.2% | Más 2.5 | +22.5% | 🟡 Amarillo |
| 2026-12-02 | San Jose Earthquakes vs Houston Dynamo FC | 2.00 / 3.35 / 3.55 | -4.7% / -8.2% / -11.3% | 2.5 (1.95 / 1.83) | +20.1% / -29.4% | -0.5 (1.95 / 1.74) | -7.0% / -8.8% | 58.8% | Más 2.5 | +20.1% | 🟡 Amarillo |
| 2026-11-30 | Goztepe vs Trabzonspor (Bet 365) | 11.00 / 4.00 / 1.36 | +283.4% / +27.3% / -54.5% | — | — | — | — | 46.5% | Local | +283.4% | 🔴 Rojo |
| 2026-11-30 | Besiktas vs Galatasaray | 2.05 / 3.75 / 3.35 | -23.2% / +5.3% / +15.4% | 2.5 (1.67 / 2.15) | -0.0% / -14.0% | -0.5 (2.00 / 1.74) | -25.1% / +8.9% | 58.3% | Visita | +15.4% | 🟡 Amarillo |

**Resumen:** 4 verdes, 30 amarillos, 5 rojos, 0 pendientes, 1 terminados sin momio.
Único(s) sin valor: Benfica–FC Famalicao (mejor EV +309.8%, Visita), Flamengo–Chapecoense (mejor EV +317.7%, Visita), Vasco da Gama–Vitória (mejor EV +25.7%, Visita), Liverpool–Sunderland (mejor EV +79.4%, Visita), Goztepe–Trabzonspor (mejor EV +283.4%, Local).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
