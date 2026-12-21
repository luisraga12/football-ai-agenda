# Tabla de momios y valor esperado — Semana 6 entre semana (Football AI Agenda)

**Partidos:** 2026-12-21 al 2026-12-24, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-21.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | Chelsea vs Aston Villa | 2.15 / 3.70 / 3.20 | -13.4% / -7.2% / +10.9% | 2.5 (1.57 / 2.40) | +10.4% / -28.6% | -0.5 (2.05 / 1.69) | -17.5% / +0.9% | 65.9% | Total 3.5 más | +85.4% | 🟢 Verde |
| 2026-12-21 | Athletic Club vs Real Betis | 1.91 / 3.80 / 3.80 | -10.2% / +5.3% / -4.1% | 2.5 (1.59 / 2.40) | -4.7% / -4.0% | -0.5 (1.83 / 1.87) | -13.7% / -1.0% | 57.3% | Córners más 9.5 | +17.0% | 🟡 Amarillo |
| 2026-12-21 | FC Famalicao vs FC Porto | 8.00 / 5.25 / 1.34 | +15.3% / +4.1% / -11.5% | 2.5 (1.65 / 2.15) | +5.4% / -22.7% | +1.5 (1.77 / 1.95) | -34.8% / +23.3% | 53.9% | Total 3.5 más | +64.1% | 🟡 Amarillo |
| 2026-12-21 | Rio Ave vs Benfica | 19.00 / 10.50 / 1.10 | +143.6% / +119.3% / -27.1% | 3.5 (1.65 / 2.15) | -53.6% / +54.4% | +2.5 (1.95 / 1.74) | -2.2% / -13.2% | 48.4% | DNB local | +175.5% | 🔴 Rojo |
| 2026-12-21 | Trabzonspor vs Kocaelispor | 1.62 / 4.00 / 5.25 | +4.5% / -1.5% / -41.9% | 2.5 (1.77 / 2.00) | -13.8% / +2.5% | -0.5 (1.57 / 2.25) | +1.0% / -19.7% | 48.5% | Total 1.5 menos | +49.0% | 🟡 Amarillo |
| 2026-12-22 | Braga vs Académico de Viseu | 1.42 / 4.70 / 7.00 | -1.0% / -1.8% / -35.3% | 2.5 (1.69 / 2.10) | -5.6% / -7.3% | -1.5 (2.15 / 1.62) | -14.4% / -2.2% | 51.8% | Córners más 9.5 | +44.7% | 🟡 Amarillo |
| 2026-12-22 | Sporting CP vs Estoril | 1.17 / 7.50 / 12.00 | -10.3% / +25.8% / -18.1% | 3.5 (1.87 / 1.83) | -28.3% / +13.0% | -2.5 (2.15 / 1.59) | -13.1% / -5.4% | 46.7% | Empate | +25.8% | 🔴 Rojo |
| 2026-12-23 | Olympiacos vs AEK Athens | 1.83 / 3.65 / 3.95 | -17.5% / +10.2% / -2.1% | 2.5 (1.83 / 1.83) | -10.6% / -6.1% | -0.5 (1.77 / 1.87) | -20.4% / +2.8% | 49.6% | Total 1.5 menos | +46.8% | 🟡 Amarillo |

**Resumen:** 1 verdes, 5 amarillos, 2 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Rio Ave–Benfica (mejor EV +175.5%, DNB local), Sporting CP–Estoril (mejor EV +25.8%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
