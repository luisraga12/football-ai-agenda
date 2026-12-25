# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-25.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.15 / 3.50 / 3.35 | -5.1% / +3.5% / -11.9% | 2.5 (1.83 / 2.00) | -3.4% / -5.4% | -0.5 (2.05 / 1.67) | -9.5% / -6.9% | 53.1% | Total 1.5 menos | +15.5% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.91 / 3.40 / 4.30 | -23.7% / +0.3% / +31.3% | 2.5 (2.15 / 1.71) | +17.7% / -22.4% | -0.5 (1.83 / 1.87) | -26.8% / +12.3% | 54.7% | DNB visitante | +33.9% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 4.20 / 3.75 / 1.87 | +4.9% / +6.3% / -12.7% | 2.5 (1.83 / 2.00) | -15.5% / +7.8% | +0.5 (1.91 / 1.77) | +1.8% / -17.4% | 41.4% | Total 1.5 menos | +88.5% | 🟡 Amarillo |
| 2026-12-26 | Hull City vs Liverpool | 6.00 / 4.80 / 1.48 | +109.6% / +49.2% / -49.8% | 3.5 (2.20 / 1.67) | -66.2% / +41.1% | +1.5 (1.61 / 2.20) | +6.0% / -25.2% | 48.4% | DNB local | +135.1% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.70 / 4.30 / 1.67 | +14.8% / -0.4% / -12.6% | 2.5 (1.59 / 2.35) | -4.0% / -7.1% | +0.5 (2.20 / 1.61) | +4.7% / -15.8% | 48.8% | Córners menos 9.5 | +28.3% | 🟡 Amarillo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.65 / 4.00 / 1.91 | +56.3% / +16.1% / -46.2% | 3.5 (2.30 / 1.61) | -38.8% / +17.9% | +0.5 (1.87 / 1.83) | +34.3% / -48.4% | 51.5% | DNB local | +70.1% | 🟢 Verde |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.25 / 3.55 / 3.10 | +6.2% / +10.7% / -32.9% | 2.5 (1.74 / 2.05) | -19.9% / +10.7% | -0.5 (2.15 / 1.65) | +1.4% / -13.1% | 46.4% | Total 1.5 menos | +106.8% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 4.70 / 4.30 / 1.65 | -8.7% / -4.7% / -3.9% | 3.5 (2.30 / 1.61) | +35.6% / -34.1% | +0.5 (2.20 / 1.59) | -8.5% / -7.2% | 57.0% | Total 3.5 más | +39.0% | 🟡 Amarillo |
| 2026-12-27 | Crystal Palace vs Arsenal | 7.00 / 4.90 / 1.42 | +95.0% / +25.1% / -33.9% | 2.5 (1.59 / 2.40) | +7.9% / -23.1% | +1.5 (1.69 / 2.05) | -9.8% / -4.4% | 64.3% | Local | +95.0% | 🟡 Amarillo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.05 / 3.75 / 3.40 | -20.1% / +0.6% / +16.3% | 2.5 (1.61 / 2.35) | -1.4% / -9.3% | -0.5 (1.95 / 1.74) | -23.9% / +6.2% | 57.6% | Córners menos 9.5 | +36.7% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 1.95 / 3.45 / 3.75 | -36.5% / +5.5% / +38.3% | 2.5 (1.95 / 1.74) | -0.2% / -14.9% | -0.5 (1.87 / 1.80) | -39.2% / +21.4% | 51.8% | Visita | +38.3% | 🟡 Amarillo |

**Resumen:** 1 verdes, 10 amarillos, 0 rojos, 0 pendientes, 0 terminados sin momio.

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
