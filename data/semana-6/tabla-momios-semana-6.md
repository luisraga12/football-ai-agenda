# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-27.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.05 / 3.50 / 3.60 | -9.5% / +3.5% / -5.3% | 2.5 (1.77 / 2.05) | -6.7% / -3.1% | -0.5 (2.05 / 1.69) | -9.5% / -5.6% | 53.1% | Empate | +3.5% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.80 / 3.55 / 4.70 | -28.1% / +4.8% / +43.5% | 2.5 (2.05 / 1.77) | +12.2% / -19.9% | -0.5 (1.71 / 2.00) | -31.5% / +20.1% | 54.7% | Visita | +43.5% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 4.90 / 3.85 / 1.71 | +22.3% / +9.2% / -20.0% | 2.5 (1.71 / 2.10) | -20.9% / +13.2% | +0.5 (2.10 / 1.67) | +12.0% / -22.2% | 41.4% | Local | +22.3% | 🔴 Rojo |
| 2026-12-26 | Hull City vs Liverpool | 5.25 / 4.40 / 1.61 | +83.4% / +36.7% / -45.4% | 3.5 (2.30 / 1.62) | -64.7% / +37.6% | +0.5 (2.30 / 1.54) | +51.8% / -47.6% | 48.4% | Local | +83.4% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.60 / 4.20 / 1.69 | +12.4% / -2.8% / -11.4% | 3.5 (2.35 / 1.61) | -0.3% / -7.5% | +0.5 (2.15 / 1.62) | +2.3% / -14.8% | 48.8% | Local | +12.4% | 🔴 Rojo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.80 / 3.80 / 1.91 | +62.7% / +10.3% / -46.2% | 2.5 (1.57 / 2.40) | -13.8% / +8.4% | +0.5 (1.87 / 1.83) | +34.3% / -48.4% | 51.5% | Local | +62.7% | 🟡 Amarillo |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.20 / 3.50 / 3.25 | +3.8% / +9.1% / -29.7% | 2.5 (1.67 / 2.25) | -23.3% / +21.5% | -0.5 (2.10 / 1.67) | -0.9% / -12.0% | 46.4% | Menos 2.5 | +21.5% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 5.50 / 4.30 / 1.57 | +6.8% / -4.7% / -8.2% | 2.5 (1.65 / 2.25) | +7.2% / -21.6% | +0.5 (2.35 / 1.51) | -2.3% / -11.6% | 57.0% | Total 3.5 más | +38.6% | 🟡 Amarillo |
| 2026-12-27 | Crystal Palace vs Arsenal | 8.00 / 4.90 / 1.39 | +122.8% / +25.1% / -35.1% | 2.5 (1.61 / 2.35) | +9.1% / -24.7% | +1.5 (1.71 / 2.00) | -8.5% / -6.7% | 64.3% | DNB local | +127.8% | 🟡 Amarillo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.05 / 3.65 / 3.45 | -20.1% / -2.1% / +18.0% | 2.5 (1.65 / 2.25) | +1.0% / -13.1% | -0.5 (1.95 / 1.74) | -23.9% / +6.2% | 57.6% | Córners menos 9.5 | +36.2% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 2.00 / 3.30 / 3.90 | -34.9% / +0.9% / +43.8% | 2.5 (2.05 / 1.71) | +4.8% / -16.2% | -0.5 (1.91 / 1.80) | -37.9% / +21.4% | 51.8% | DNB visitante | +53.0% | 🟡 Amarillo |

**Resumen:** 0 verdes, 9 amarillos, 2 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Fulham–Brighton & Hove Albion (mejor EV +22.3%, Local), Ipswich Town–Brentford (mejor EV +12.4%, Local).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
