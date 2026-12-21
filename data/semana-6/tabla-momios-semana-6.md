# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-21.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.25 / 3.45 / 3.05 | -3.5% / +3.9% / -17.6% | 2.5 (1.87 / 1.91) | -4.8% / -6.3% | -0.5 (2.15 / 1.61) | -7.8% / -8.3% | 51.6% | Empate | +3.9% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.87 / 3.45 / 4.40 | -24.5% / +2.1% / +32.1% | 2.5 (2.10 / 1.71) | +14.3% / -21.9% | -0.5 (1.77 / 1.91) | -28.5% / +13.8% | 54.5% | Visita | +32.1% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 3.95 / 3.65 / 1.87 | -0.9% / +4.9% / -13.7% | 2.5 (1.77 / 2.00) | -19.2% / +8.7% | +0.5 (1.87 / 1.80) | +0.6% / -16.9% | 41.4% | Total 1.5 menos | +97.5% | 🟡 Amarillo |
| 2026-12-26 | Hull City vs Liverpool | 5.75 / 4.50 / 1.51 | +102.7% / +39.8% / -49.0% | 2.5 (1.57 / 2.35) | -21.9% / +18.2% | +1.5 (1.54 / 2.25) | +2.1% / -24.2% | 48.1% | Local | +102.7% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.30 / 4.20 / 1.71 | +5.6% / -1.6% / -10.9% | 2.5 (1.61 / 2.30) | -4.0% / -7.5% | +0.5 (2.05 / 1.65) | -1.6% / -14.5% | 48.9% | Local | +5.6% | 🔴 Rojo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.80 / 4.00 / 1.83 | +64.1% / +15.8% / -48.9% | 3.5 (2.25 / 1.61) | -40.6% / +18.2% | +0.5 (1.91 / 1.74) | +37.7% / -51.5% | 51.2% | Local | +64.1% | 🟡 Amarillo |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.20 / 3.55 / 3.15 | +4.5% / +10.6% / -32.7% | 2.5 (1.74 / 2.05) | -20.1% / +10.9% | -0.5 (2.05 / 1.65) | -2.6% / -13.6% | 46.2% | Total 1.5 menos | +94.1% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 4.50 / 4.30 / 1.67 | -10.7% / -4.2% / -3.5% | 3.5 (2.30 / 1.59) | +52.8% / -46.7% | +0.5 (2.15 / 1.59) | -9.4% / -8.1% | 59.7% | Más 3.5 | +52.8% | 🟢 Verde |
| 2026-12-27 | Crystal Palace vs Arsenal | 6.50 / 4.70 / 1.44 | +84.3% / +21.1% / -33.7% | 2.5 (1.57 / 2.35) | +6.3% / -24.0% | +1.5 (1.61 / 2.10) | -13.1% / -3.7% | 64.2% | Local | +84.3% | 🟡 Amarillo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.10 / 3.70 / 3.20 | -17.3% / -0.0% / +7.6% | 2.5 (1.69 / 2.15) | +2.9% / -16.0% | -0.5 (2.00 / 1.69) | -21.3% / +2.5% | 57.5% | Total 3.5 más | +18.1% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 2.00 / 3.30 / 3.60 | -33.6% / -2.4% / +34.0% | 2.5 (1.95 / 1.74) | +7.7% / -21.9% | -0.5 (1.91 / 1.74) | -36.6% / +16.3% | 55.0% | Visita | +34.0% | 🟡 Amarillo |

**Resumen:** 1 verdes, 9 amarillos, 1 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Ipswich Town–Brentford (mejor EV +5.6%, Local).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
