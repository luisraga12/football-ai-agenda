# Tabla de momios y valor esperado — Semana 5 entre semana (Football AI Agenda)

**Partidos:** 2026-12-14 al 2026-12-17, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-14.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-5-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | Hull City vs Tottenham Hotspur | 4.60 / 3.55 / 1.83 | +77.9% / +19.4% / -49.2% | 2.5 (2.00 / 1.80) | -12.5% / +1.2% | +0.5 (1.95 / 1.74) | +41.2% / -51.8% | 45.1% | Total 1.5 menos | +97.8% | 🟡 Amarillo |
| 2026-12-14 | Espanyol vs Celta Vigo | 2.85 / 3.15 / 2.65 | +32.6% / +8.7% / -49.7% | 2.5 (2.05 / 1.77) | -16.4% / +4.8% | +0.5 (1.50 / 2.40) | +21.5% / -54.5% | 38.8% | Total 1.5 menos | +145.1% | 🟢 Verde |
| 2026-12-14 | Kifisia vs OFI Crete | 2.00 / 3.40 / 3.75 | -26.0% / +6.4% / +18.9% | 2.5 (2.05 / 1.71) | -1.6% / -10.9% | -0.5 (1.95 / 1.77) | -27.8% / +11.5% | 48.8% | Visita | +18.9% | 🟡 Amarillo |
| 2026-12-14 | Atalanta vs Genoa | 1.83 / 3.70 / 3.85 | -2.5% / -7.0% / -16.6% | 2.5 (1.65 / 2.20) | +10.0% / -27.2% | -0.5 (1.77 / 1.91) | -5.9% / -10.6% | 61.1% | Más 2.5 | +10.0% | 🟡 Amarillo |
| 2026-12-14 | Juventus vs Monza | 1.38 / 4.60 / 7.00 | -19.5% / +6.8% / +28.2% | 2.5 (1.65 / 2.20) | +4.9% / -20.3% | -1.5 (2.10 / 1.65) | +5.5% / -18.1% | 51.1% | DNB visitante | +40.2% | 🔴 Rojo |
| 2026-12-14 | Benfica vs Braga | 1.38 / 5.00 / 7.50 | -31.6% / +43.8% / +61.7% | 3.5 (2.20 / 1.62) | -61.2% / +33.8% | -1.5 (2.00 / 1.74) | -25.4% / +9.2% | 48.4% | Total 1.5 menos | +94.3% | 🟡 Amarillo |
| 2026-12-14 | Gaziantep FK vs Besiktas | 5.50 / 4.60 / 1.51 | +53.3% / -1.7% / -23.2% | 3.5 (2.25 / 1.61) | +27.9% / -30.7% | +1.5 (1.56 / 2.30) | -23.4% / +16.8% | 41.7% | Local | +53.3% | 🟡 Amarillo |
| 2026-12-16 | Atlético Bucaramanga vs Independiente Santa Fe | 2.20 / 2.90 / 3.30 | +13.3% / -17.9% / -33.4% | 2.5 (2.00 / 1.69) | -0.3% / -15.2% | -0.5 (2.15 / 1.59) | +10.7% / -23.0% | 45.9% | Total 1.5 menos | +18.4% | 🟡 Amarillo |
| 2026-12-16 | Atromitos vs AEK Athens | 5.75 / 4.30 / 1.50 | +74.6% / +12.0% / -34.6% | 2.5 (1.74 / 1.95) | -2.5% / -14.2% | +0.5 (2.40 / 1.47) | +35.4% / -36.2% | 49.2% | Local | +74.6% | 🟡 Amarillo |

**Resumen:** 1 verdes, 7 amarillos, 1 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Juventus–Monza (mejor EV +40.2%, DNB visitante).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
