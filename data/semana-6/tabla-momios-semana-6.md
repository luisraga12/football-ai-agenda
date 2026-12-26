# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-26.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.05 / 3.55 / 3.60 | -9.5% / +5.0% / -5.3% | 2.5 (1.77 / 2.05) | -6.7% / -3.1% | -0.5 (2.00 / 1.71) | -11.7% / -4.2% | 53.1% | Total 1.5 menos | +20.2% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.95 / 3.40 / 4.20 | -22.0% / +0.3% / +28.3% | 2.5 (2.05 / 1.80) | +12.2% / -18.5% | -0.5 (1.83 / 1.83) | -26.8% / +10.1% | 54.7% | DNB visitante | +32.2% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 4.30 / 3.75 / 1.83 | +7.4% / +6.3% / -14.4% | 2.5 (1.80 / 2.00) | -17.0% / +7.8% | +0.5 (1.95 / 1.74) | +4.1% / -18.7% | 41.4% | Total 1.5 menos | +83.5% | 🟡 Amarillo |
| 2026-12-26 | Hull City vs Liverpool | 6.50 / 5.00 / 1.45 | +127.0% / +55.4% / -50.5% | 3.5 (2.00 / 1.80) | -69.3% / +52.4% | +1.5 (1.65 / 2.10) | +8.6% / -28.6% | 48.4% | Total 1.5 menos | +134.3% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.60 / 4.10 / 1.69 | +12.4% / -5.1% / -11.4% | 3.5 (2.40 / 1.59) | +1.8% / -8.6% | +0.5 (2.10 / 1.65) | -0.1% / -13.8% | 48.8% | Córners menos 9.5 | +27.6% | 🟡 Amarillo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.40 / 3.85 / 2.05 | +45.6% / +11.7% / -42.3% | 3.5 (2.35 / 1.59) | -37.5% / +16.6% | +0.5 (1.77 / 1.95) | +27.1% / -45.0% | 51.5% | DNB local | +57.0% | 🟢 Verde |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.25 / 3.50 / 3.20 | +6.2% / +9.1% / -30.8% | 2.5 (1.71 / 2.15) | -21.1% / +16.1% | -0.5 (2.15 / 1.62) | +1.4% / -14.2% | 46.4% | Total 1.5 menos | +112.8% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 4.70 / 4.30 / 1.65 | -8.7% / -4.7% / -3.9% | 2.5 (1.57 / 2.40) | +2.4% / -16.4% | +0.5 (2.20 / 1.61) | -8.5% / -6.2% | 57.0% | Total 3.5 más | +32.7% | 🟡 Amarillo |
| 2026-12-27 | Crystal Palace vs Arsenal | 7.50 / 5.00 / 1.40 | +108.9% / +27.6% / -34.7% | 2.5 (1.59 / 2.40) | +7.9% / -23.1% | +1.5 (1.69 / 2.05) | -9.8% / -4.4% | 64.3% | Local | +108.9% | 🟡 Amarillo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.05 / 3.75 / 3.40 | -20.1% / +0.6% / +16.3% | 2.5 (1.62 / 2.30) | -0.2% / -11.2% | -0.5 (1.95 / 1.74) | -23.9% / +6.2% | 57.6% | Córners menos 9.5 | +36.7% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 1.95 / 3.45 / 3.75 | -36.5% / +5.5% / +38.3% | 2.5 (1.95 / 1.74) | -0.2% / -14.9% | -0.5 (1.87 / 1.80) | -39.2% / +21.4% | 51.8% | Visita | +38.3% | 🟡 Amarillo |

**Resumen:** 1 verdes, 10 amarillos, 0 rojos, 0 pendientes, 0 terminados sin momio.

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
