# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-23.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.20 / 3.50 / 3.25 | -2.9% / +3.5% / -14.5% | 2.5 (1.87 / 1.91) | -1.4% / -9.7% | -0.5 (2.10 / 1.67) | -7.3% / -6.9% | 53.1% | Total 1.5 menos | +13.0% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.87 / 3.50 / 4.40 | -25.3% / +3.3% / +34.4% | 2.5 (2.15 / 1.71) | +17.7% / -22.4% | -0.5 (1.80 / 1.91) | -28.1% / +14.6% | 54.7% | Visita | +34.4% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 4.00 / 3.70 / 1.91 | -0.1% / +4.9% / -10.9% | 2.5 (1.80 / 2.00) | -17.0% / +7.8% | +0.5 (1.87 / 1.83) | -0.3% / -14.4% | 41.4% | Total 1.5 menos | +81.4% | 🟡 Amarillo |
| 2026-12-26 | Hull City vs Liverpool | 5.75 / 4.60 / 1.53 | +100.8% / +42.9% / -48.1% | 2.5 (1.59 / 2.40) | -21.0% / +20.6% | +1.5 (1.54 / 2.35) | +1.7% / -20.1% | 48.4% | Local | +100.8% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.60 / 4.20 / 1.69 | +12.4% / -2.8% / -11.4% | 2.5 (1.61 / 2.30) | -2.9% / -9.1% | +0.5 (2.15 / 1.62) | +2.3% / -14.8% | 48.8% | Córners menos 9.5 | +26.5% | 🟡 Amarillo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.85 / 4.10 / 1.83 | +64.9% / +19.0% / -48.4% | 3.5 (2.25 / 1.65) | -40.1% / +20.7% | +0.5 (1.91 / 1.80) | +37.2% / -49.3% | 51.5% | Local | +64.9% | 🟡 Amarillo |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.25 / 3.55 / 3.10 | +6.2% / +10.7% / -32.9% | 2.5 (1.74 / 2.10) | -19.9% / +13.4% | -0.5 (2.15 / 1.62) | +1.4% / -14.2% | 46.4% | Total 1.5 menos | +85.4% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 4.70 / 4.30 / 1.62 | -8.7% / -4.7% / -5.1% | 3.5 (2.25 / 1.61) | +32.7% / -34.1% | +0.5 (2.20 / 1.57) | -8.5% / -8.2% | 57.0% | Total 3.5 más | +34.1% | 🟡 Amarillo |
| 2026-12-27 | Crystal Palace vs Arsenal | 6.50 / 4.70 / 1.44 | +81.0% / +19.9% / -32.6% | 2.5 (1.57 / 2.35) | +6.8% / -24.7% | +1.5 (1.61 / 2.10) | -14.3% / -2.1% | 64.3% | Local | +81.0% | 🟡 Amarillo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.10 / 3.75 / 3.25 | -18.2% / +0.6% / +11.2% | 2.5 (1.65 / 2.20) | +1.0% / -15.0% | -0.5 (1.95 / 1.71) | -23.9% / +4.6% | 57.6% | Córners menos 9.5 | +33.0% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 2.00 / 3.35 / 3.60 | -34.9% / +2.5% / +32.8% | 2.5 (1.95 / 1.74) | -0.2% / -14.9% | -0.5 (1.91 / 1.74) | -37.9% / +17.4% | 51.8% | Visita | +32.8% | 🟡 Amarillo |

**Resumen:** 0 verdes, 11 amarillos, 0 rojos, 0 pendientes, 0 terminados sin momio.

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
