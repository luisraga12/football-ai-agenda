# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-22.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.15 / 3.45 / 3.25 | -5.1% / +2.0% / -14.5% | 2.5 (1.87 / 1.91) | -1.4% / -9.7% | -0.5 (2.10 / 1.65) | -7.3% / -8.1% | 53.1% | Total 1.5 menos | +13.0% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.87 / 3.45 / 4.40 | -25.3% / +1.8% / +34.4% | 2.5 (2.10 / 1.71) | +15.0% / -22.4% | -0.5 (1.77 / 1.87) | -29.3% / +12.3% | 54.7% | Visita | +34.4% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 3.95 / 3.65 / 1.87 | -1.4% / +3.5% / -12.7% | 2.5 (1.77 / 2.00) | -18.4% / +7.8% | +0.5 (1.87 / 1.80) | -0.3% / -16.0% | 41.4% | Total 1.5 menos | +90.6% | 🟡 Amarillo |
| 2026-12-26 | Hull City vs Liverpool | 5.75 / 4.50 / 1.51 | +100.8% / +39.8% / -48.6% | 2.5 (1.57 / 2.35) | -21.8% / +18.1% | +1.5 (1.54 / 2.25) | +1.7% / -23.5% | 48.4% | Local | +100.8% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.50 / 4.20 / 1.69 | +9.9% / -2.8% / -11.4% | 2.5 (1.61 / 2.30) | -2.9% / -9.1% | +0.5 (2.10 / 1.62) | -0.1% / -14.8% | 48.8% | Local | +9.9% | 🔴 Rojo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.80 / 4.00 / 1.83 | +62.7% / +16.1% / -48.4% | 3.5 (2.25 / 1.61) | -40.1% / +17.9% | +0.5 (1.91 / 1.74) | +37.2% / -51.0% | 51.5% | Local | +62.7% | 🟡 Amarillo |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.20 / 3.55 / 3.10 | +3.8% / +10.7% / -32.9% | 2.5 (1.74 / 2.05) | -19.9% / +10.7% | -0.5 (2.05 / 1.65) | -3.3% / -13.1% | 46.4% | Total 1.5 menos | +94.8% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 4.70 / 4.30 / 1.62 | -8.7% / -4.7% / -5.1% | 3.5 (2.25 / 1.61) | +32.7% / -34.1% | +0.5 (2.20 / 1.57) | -8.5% / -8.2% | 57.0% | Más 3.5 | +32.7% | 🟡 Amarillo |
| 2026-12-27 | Crystal Palace vs Arsenal | 6.50 / 4.70 / 1.44 | +81.0% / +19.9% / -32.6% | 2.5 (1.57 / 2.35) | +6.8% / -24.7% | +1.5 (1.61 / 2.10) | -14.3% / -2.1% | 64.3% | Local | +81.0% | 🟡 Amarillo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.10 / 3.70 / 3.20 | -18.2% / -0.8% / +9.5% | 2.5 (1.67 / 2.15) | +2.3% / -17.0% | -0.5 (2.00 / 1.69) | -22.0% / +3.1% | 57.6% | Total 3.5 más | +20.0% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 2.00 / 3.30 / 3.60 | -36.8% / -0.3% / +37.5% | 2.5 (1.95 / 1.74) | +1.2% / -16.1% | -0.5 (1.91 / 1.74) | -39.7% / +19.0% | 52.3% | Visita | +37.5% | 🟡 Amarillo |

**Resumen:** 0 verdes, 10 amarillos, 1 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Ipswich Town–Brentford (mejor EV +9.9%, Local).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
