# Tabla de momios y valor esperado — Semana 6 entre semana (Football AI Agenda)

**Partidos:** 2026-12-21 al 2026-12-24, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-21.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | Chelsea vs Aston Villa | 2.05 / 3.75 / 3.40 | -17.5% / -6.0% / +17.9% | 3.5 (2.35 / 1.61) | +93.0% / -71.3% | -0.5 (1.95 / 1.74) | -21.4% / +4.0% | 65.9% | Más 3.5 | +93.0% | 🟢 Verde |
| 2026-12-21 | Athletic Club vs Real Betis | 1.91 / 3.85 / 3.70 | -10.2% / +6.7% / -6.6% | 3.5 (2.40 / 1.57) | -1.7% / -7.2% | -0.5 (1.83 / 1.87) | -13.7% / -1.0% | 57.3% | Córners más 9.5 | +20.1% | 🟡 Amarillo |
| 2026-12-21 | FC Famalicao vs FC Porto | 8.50 / 5.00 / 1.34 | +22.5% / -0.9% / -11.5% | 2.5 (1.74 / 2.00) | +11.5% / -28.1% | +1.5 (1.74 / 2.00) | -35.8% / +26.3% | 53.9% | Total 3.5 más | +64.1% | 🟡 Amarillo |
| 2026-12-21 | Rio Ave vs Benfica | 20.00 / 11.00 / 1.09 | +156.4% / +129.8% / -27.7% | 3.5 (1.61 / 2.25) | -54.7% / +61.6% | +2.5 (2.05 / 1.67) | +2.7% / -16.9% | 48.4% | DNB local | +175.5% | 🔴 Rojo |
| 2026-12-21 | Trabzonspor vs Kocaelispor | 1.57 / 4.20 / 5.50 | +1.0% / +3.5% / -39.2% | 2.5 (1.74 / 2.00) | -15.2% / +2.5% | -0.5 (1.53 / 2.35) | -1.9% / -16.1% | 48.5% | Total 1.5 menos | +66.1% | 🟡 Amarillo |
| 2026-12-22 | Braga vs Académico de Viseu | 1.41 / 4.60 / 7.00 | -1.6% / -3.9% / -35.3% | 2.5 (1.69 / 2.05) | -5.6% / -9.5% | -1.5 (2.10 / 1.61) | -16.4% / -3.3% | 51.8% | Córners más 9.5 | +48.7% | 🟡 Amarillo |
| 2026-12-22 | Sporting CP vs Estoril | 1.18 / 7.50 / 11.00 | -9.7% / +25.8% / -25.0% | 3.5 (1.87 / 1.83) | -28.3% / +13.0% | -2.5 (2.25 / 1.56) | -9.1% / -7.3% | 46.7% | Empate | +25.8% | 🔴 Rojo |
| 2026-12-23 | Olympiacos vs AEK Athens | 1.91 / 3.55 / 3.75 | -14.1% / +7.2% / -7.0% | 2.5 (1.83 / 1.83) | -10.6% / -6.1% | -0.5 (1.80 / 1.83) | -19.0% / +0.8% | 49.6% | Total 1.5 menos | +46.8% | 🟡 Amarillo |

**Resumen:** 1 verdes, 5 amarillos, 2 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Rio Ave–Benfica (mejor EV +175.5%, DNB local), Sporting CP–Estoril (mejor EV +25.8%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
