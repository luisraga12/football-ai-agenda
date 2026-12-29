# Tabla de momios y valor esperado — Semana 7 entre semana (Football AI Agenda)

**Partidos:** 2026-12-28 al 2026-12-31, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-29.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | FC Porto vs C.D. Nacional | 1.11 / 10.00 / 19.00 | -17.2% / +88.3% / +27.2% | 3.5 (1.95 / 1.80) | -45.7% / +30.0% | -2.5 (1.95 / 1.77) | -41.2% / +23.6% | 53.6% | Empate | +88.3% | 🔴 Rojo |
| 2026-12-28 | Gil Vicente vs Arouca | 2.15 / 3.15 / 3.60 | -12.8% / +2.9% / -3.7% | 2.5 (2.05 / 1.71) | -7.1% / -6.3% | -0.5 (2.10 / 1.67) | -14.8% / -1.0% | 46.3% | Empate | +2.9% | 🟡 Amarillo |
| 2026-12-28 | Maritimo vs Braga | 5.25 / 3.90 / 1.65 | -24.7% / -14.3% / +4.8% | 2.5 (1.77 / 1.95) | +5.4% / -21.1% | +0.5 (2.20 / 1.59) | -20.1% / +1.1% | 54.8% | Más 2.5 | +5.4% | 🟡 Amarillo |
| 2026-12-29 | Everton vs Manchester City | 5.00 / 4.30 / 1.61 | +0.1% / -0.6% / -8.7% | 2.5 (1.59 / 2.40) | -1.9% / -8.2% | +0.5 (2.30 / 1.56) | -0.8% / -11.5% | 54.5% | Córners más 9.5 | +13.9% | 🟡 Amarillo |
| 2026-12-29 | Hull City vs Leeds United | 4.70 / 3.60 / 1.80 | +83.8% / +19.8% / -50.3% | 2.5 (2.05 / 1.77) | -8.6% / -1.9% | +0.5 (1.95 / 1.74) | +41.3% / -51.9% | 45.2% | DNB local | +86.2% | 🟡 Amarillo |
| 2026-12-29 | Tottenham Hotspur vs Brighton & Hove Albion | 3.20 / 3.45 / 2.25 | -3.4% / -4.0% / -5.5% | 2.5 (1.77 / 2.05) | -17.5% / +9.4% | +0.5 (1.65 / 2.10) | -4.5% / -11.8% | 39.1% | Total 1.5 menos | +87.0% | 🟡 Amarillo |
| 2026-12-29 | Benfica vs Sporting CP | 1.67 / 4.10 / 4.60 | -23.4% / +12.8% / +22.0% | 3.5 (2.35 / 1.57) | +16.0% / -20.5% | -0.5 (1.65 / 2.10) | -24.4% / +13.5% | 60.3% | DNB visitante | +33.2% | 🟡 Amarillo |
| 2026-12-29 | Casa Pia vs FC Famalicao | 2.85 / 3.20 / 2.55 | -10.4% / -4.4% / -1.4% | 2.5 (2.05 / 1.71) | +9.9% / -20.5% | +0.5 (1.50 / 2.40) | -8.0% / -7.2% | 53.8% | Córners menos 9.5 | +37.1% | 🟡 Amarillo |
| 2026-12-30 | Aston Villa vs Liverpool | 2.55 / 3.90 / 2.50 | +27.9% / +2.9% / -41.4% | 3.5 (2.10 / 1.71) | -25.7% / +10.8% | +0.5 (1.53 / 2.35) | +16.8% / -44.9% | 49.5% | Local | +27.9% | 🟡 Amarillo |
| 2026-12-30 | Coventry City vs Brentford | 4.10 / 4.10 / 1.77 | +12.3% / +14.0% / -20.7% | 2.5 (1.61 / 2.35) | -12.5% / +6.9% | +0.5 (2.00 / 1.71) | +10.4% / -23.2% | 52.4% | Córners menos 9.5 | +30.6% | 🟢 Verde |
| 2026-12-30 | Crystal Palace vs AFC Bournemouth | 3.45 / 3.80 / 2.00 | +82.6% / +2.4% / -59.8% | 2.5 (1.67 / 2.20) | -10.9% / +2.3% | +0.5 (1.77 / 1.95) | +41.3% / -60.7% | 47.8% | Local | +82.6% | 🟡 Amarillo |
| 2026-12-30 | Fulham vs Arsenal | 6.50 / 4.50 / 1.49 | +20.8% / -6.4% / -9.8% | 2.5 (1.77 / 2.05) | +11.5% / -24.2% | +1.5 (1.54 / 2.30) | -39.3% / +39.4% | 49.3% | AH visitante -1.5 | +39.8% | 🟢 Verde |
| 2026-12-30 | Ipswich Town vs Chelsea | 4.90 / 4.30 / 1.62 | -9.0% / -13.9% / -0.2% | 2.5 (1.65 / 2.25) | +0.9% / -13.0% | +0.5 (2.25 / 1.57) | -13.1% / -3.5% | 42.1% | Total 3.5 más | +10.7% | 🟡 Amarillo |
| 2026-12-30 | Manchester United vs Sunderland | 1.57 / 4.50 / 5.25 | -26.7% / +24.2% / +35.3% | 2.5 (1.67 / 2.20) | -0.6% / -11.1% | -0.5 (1.53 / 2.35) | -28.8% / +25.4% | 58.4% | Visita | +35.3% | 🟡 Amarillo |
| 2026-12-30 | Newcastle United vs Nottingham Forest | 2.10 / 3.60 / 3.45 | +8.2% / +1.2% / -29.8% | 2.5 (1.83 / 1.95) | -4.3% / -6.7% | -0.5 (2.00 / 1.71) | +3.1% / -16.9% | 50.0% | Total 1.5 menos | +22.1% | 🟡 Amarillo |
| 2026-12-30 | Estoril vs Alverca | 2.55 / 3.35 / 2.65 | -22.9% / -10.0% / +13.6% | 2.5 (1.80 / 1.91) | -0.6% / -14.5% | -0.5 (2.40 / 1.49) | -27.4% / +3.8% | 50.3% | Visita | +13.6% | 🟡 Amarillo |

**Resumen:** 2 verdes, 13 amarillos, 1 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: FC Porto–C.D. Nacional (mejor EV +88.3%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
