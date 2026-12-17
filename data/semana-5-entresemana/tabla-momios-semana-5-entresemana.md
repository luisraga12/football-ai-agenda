# Tabla de momios y valor esperado — Semana 5 entre semana (Football AI Agenda)

**Partidos:** 2026-12-14 al 2026-12-17, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-17.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | Hull City vs Tottenham Hotspur | 4.80 / 3.65 / 1.77 | +39.1% / +23.2% / -34.1% | 2.5 (2.00 / 1.80) | -12.5% / +1.2% | +0.5 (2.00 / 1.71) | +25.5% / -36.1% | 45.1% | Local | +39.1% | 🟡 Amarillo |
| 2026-12-14 | Espanyol vs Celta Vigo | 2.90 / 3.20 / 2.55 | +28.3% / +12.4% / -47.3% | 2.5 (2.05 / 1.77) | -16.4% / +4.8% | +0.5 (1.51 / 2.40) | +20.0% / -50.4% | 38.8% | AH local -1.5 | +60.7% | 🟡 Amarillo |
| 2026-12-14 | Kifisia vs OFI Crete | 1.95 / 3.35 / 3.95 | -40.4% / +4.6% / +51.1% | 2.5 (2.00 / 1.74) | -4.0% / -9.5% | -0.5 (1.91 / 1.80) | -41.8% / +25.1% | 48.8% | Visita | +51.1% | 🟡 Amarillo |
| 2026-12-14 | Atalanta vs Genoa | 1.74 / 3.75 / 4.20 | +9.4% / -15.7% / -38.4% | 2.5 (1.65 / 2.20) | +10.0% / -27.2% | -0.5 (1.71 / 2.00) | +7.8% / -25.7% | 61.1% | AH local -1.5 | +26.3% | 🟡 Amarillo |
| 2026-12-14 | Juventus vs Monza | 1.38 / 4.60 / 7.00 | +0.7% / -16.9% / -38.0% | 2.5 (1.65 / 2.20) | +4.9% / -20.3% | -1.5 (2.10 / 1.65) | +5.5% / -18.1% | 51.1% | Spread local -1.5 | +5.5% | 🟡 Amarillo |
| 2026-12-14 | Benfica vs Braga | 1.35 / 5.25 / 8.00 | -20.1% / +36.6% / +18.7% | 3.5 (2.25 / 1.61) | -60.3% / +32.3% | -1.5 (2.00 / 1.74) | -25.4% / +9.2% | 48.4% | Empate | +36.6% | 🟡 Amarillo |
| 2026-12-14 | Gaziantep FK vs Besiktas | 6.00 / 4.80 / 1.47 | -29.7% / -20.9% / +5.2% | 3.5 (2.25 / 1.61) | +27.9% / -30.7% | +1.5 (1.61 / 2.20) | -52.2% / +54.6% | 41.7% | AH visitante -1.5 | +58.6% | 🟢 Verde |
| 2026-12-16 | Atlético Bucaramanga vs Independiente Santa Fe | 2.20 / 3.30 / 3.10 | +9.1% / -5.1% / -32.9% | 2.5 (1.80 / 1.95) | -10.3% / -2.1% | -0.5 (2.15 / 1.62) | +6.6% / -18.1% | 45.9% | Local | +9.1% | 🟡 Amarillo |
| 2026-12-16 | Atromitos vs AEK Athens | 7.00 / 4.70 / 1.43 | +10.5% / +5.2% / -11.9% | 2.5 (1.65 / 2.15) | -7.8% / -5.5% | +1.5 (1.62 / 2.15) | -31.6% / +24.5% | 49.2% | AH visitante -1.5 | +27.1% | 🟡 Amarillo |

**Resumen:** 1 verdes, 8 amarillos, 0 rojos, 0 pendientes, 0 terminados sin momio.

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
