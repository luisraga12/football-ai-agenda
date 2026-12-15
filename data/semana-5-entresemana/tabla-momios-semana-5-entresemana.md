# Tabla de momios y valor esperado — Semana 5 entre semana (Football AI Agenda)

**Partidos:** 2026-12-14 al 2026-12-17, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-15.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | Hull City vs Tottenham Hotspur | 4.80 / 3.65 / 1.77 | +85.7% / +22.7% / -51.0% | 2.5 (2.00 / 1.80) | -12.5% / +1.2% | +0.5 (2.00 / 1.71) | +44.6% / -52.5% | 45.1% | Local | +85.7% | 🟡 Amarillo |
| 2026-12-14 | Espanyol vs Celta Vigo | 2.90 / 3.20 / 2.55 | +34.9% / +10.4% / -51.6% | 2.5 (2.05 / 1.77) | -16.4% / +4.8% | +0.5 (1.51 / 2.40) | +22.6% / -54.5% | 38.8% | AH local -1.5 | +60.7% | 🟡 Amarillo |
| 2026-12-14 | Kifisia vs OFI Crete | 1.95 / 3.35 / 3.95 | -27.8% / +4.9% / +25.3% | 2.5 (2.00 / 1.74) | -4.0% / -9.5% | -0.5 (1.91 / 1.80) | -29.4% / +13.4% | 48.8% | Visita | +25.3% | 🟡 Amarillo |
| 2026-12-14 | Atalanta vs Genoa | 1.74 / 3.75 / 4.20 | -7.4% / -5.7% / -9.0% | 2.5 (1.65 / 2.20) | +10.0% / -27.2% | -0.5 (1.71 / 2.00) | -8.8% / -6.4% | 61.1% | AH local -1.5 | +26.3% | 🟡 Amarillo |
| 2026-12-14 | Juventus vs Monza | 1.38 / 4.60 / 7.00 | -19.5% / +6.8% / +28.2% | 2.5 (1.65 / 2.20) | +4.9% / -20.3% | -1.5 (2.10 / 1.65) | +5.5% / -18.1% | 51.1% | Visita | +28.2% | 🔴 Rojo |
| 2026-12-14 | Benfica vs Braga | 1.35 / 5.25 / 8.00 | -32.9% / +51.0% / +72.5% | 3.5 (2.25 / 1.61) | -60.3% / +32.3% | -1.5 (2.00 / 1.74) | -25.4% / +9.2% | 48.4% | Visita | +72.5% | 🔴 Rojo |
| 2026-12-14 | Gaziantep FK vs Besiktas | 6.00 / 4.80 / 1.47 | +67.2% / +2.6% / -25.6% | 3.5 (2.25 / 1.61) | +27.9% / -30.7% | +1.5 (1.61 / 2.20) | -20.9% / +11.7% | 41.7% | Local | +67.2% | 🟡 Amarillo |
| 2026-12-16 | Atlético Bucaramanga vs Independiente Santa Fe | 2.10 / 2.95 / 3.50 | +8.1% / -16.5% / -29.3% | 2.5 (2.00 / 1.69) | -0.3% / -15.2% | -0.5 (2.05 / 1.65) | +5.6% / -20.2% | 45.9% | Total 1.5 menos | +18.6% | 🟡 Amarillo |
| 2026-12-16 | Atromitos vs AEK Athens | 6.00 / 4.40 / 1.47 | +82.2% / +14.6% / -36.2% | 2.5 (1.65 / 2.10) | -7.8% / -7.7% | +1.5 (1.53 / 2.25) | -13.9% / -1.9% | 49.2% | Local | +82.2% | 🟡 Amarillo |

**Resumen:** 0 verdes, 7 amarillos, 2 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Juventus–Monza (mejor EV +28.2%, Visita), Benfica–Braga (mejor EV +72.5%, Visita).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
