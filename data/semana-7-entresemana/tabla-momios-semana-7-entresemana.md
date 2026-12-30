# Tabla de momios y valor esperado — Semana 7 entre semana (Football AI Agenda)

**Partidos:** 2026-12-28 al 2026-12-31, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-30.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-7-entresemana.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | FC Porto vs C.D. Nacional | 1.11 / 10.00 / 19.00 | -17.2% / +88.3% / +27.2% | 3.5 (1.95 / 1.80) | -45.7% / +30.0% | -2.5 (1.95 / 1.77) | -41.2% / +23.6% | 53.6% | Empate | +88.3% | 🔴 Rojo |
| 2026-12-28 | Gil Vicente vs Arouca | 2.15 / 3.15 / 3.60 | -12.8% / +2.9% / -3.7% | 2.5 (2.05 / 1.71) | -7.1% / -6.3% | -0.5 (2.10 / 1.67) | -14.8% / -1.0% | 46.3% | Empate | +2.9% | 🟡 Amarillo |
| 2026-12-28 | Maritimo vs Braga | 5.25 / 3.90 / 1.65 | -24.7% / -14.3% / +4.8% | 2.5 (1.77 / 1.95) | +5.4% / -21.1% | +0.5 (2.20 / 1.59) | -20.1% / +1.1% | 54.8% | Más 2.5 | +5.4% | 🟡 Amarillo |
| 2026-12-29 | Everton vs Manchester City | 5.75 / 4.20 / 1.57 | +15.1% / -2.9% / -10.6% | 2.5 (1.59 / 2.35) | -1.9% / -10.1% | +1.5 (1.50 / 2.40) | -35.3% / +36.5% | 54.5% | Spread visitante -1.5 | +36.5% | 🟡 Amarillo |
| 2026-12-29 | Hull City vs Leeds United | 5.00 / 3.55 / 1.77 | +95.5% / +18.1% / -51.1% | 2.5 (1.95 / 1.83) | -13.0% / +1.6% | +0.5 (2.05 / 1.69) | +48.4% / -53.3% | 45.2% | Local | +95.5% | 🟡 Amarillo |
| 2026-12-29 | Tottenham Hotspur vs Brighton & Hove Albion | 3.35 / 3.45 / 2.15 | +1.2% / -4.0% / -9.7% | 2.5 (1.83 / 1.95) | -14.5% / +4.2% | +0.5 (1.67 / 2.05) | -3.3% / -13.9% | 39.1% | Menos 2.5 | +4.2% | 🟡 Amarillo |
| 2026-12-29 | Benfica vs Sporting CP | 1.62 / 4.10 / 5.00 | -25.3% / +12.8% / +32.6% | 3.5 (2.25 / 1.61) | +11.1% / -18.7% | -0.5 (1.59 / 2.20) | -27.0% / +18.9% | 60.3% | Visita | +32.6% | 🟡 Amarillo |
| 2026-12-29 | Casa Pia vs FC Famalicao | 3.00 / 3.15 / 2.45 | -5.6% / -5.9% / -5.2% | 2.5 (2.15 / 1.65) | +15.3% / -23.7% | +0.5 (1.54 / 2.30) | -5.5% / -11.0% | 53.8% | Más 2.5 | +15.3% | 🟡 Amarillo |
| 2026-12-30 | Aston Villa vs Liverpool | 2.50 / 3.85 / 2.55 | +25.4% / +1.6% / -40.2% | 3.5 (2.00 / 1.80) | -29.2% / +16.3% | -0.5 (2.35 / 1.53) | +17.9% / -23.9% | 49.5% | DNB local | +26.0% | 🟡 Amarillo |
| 2026-12-30 | Coventry City vs Brentford | 4.50 / 4.10 / 1.71 | +23.3% / +14.0% / -23.2% | 2.5 (1.61 / 2.30) | -12.5% / +4.7% | +0.5 (2.05 / 1.67) | +13.2% / -25.3% | 52.4% | Córners menos 9.5 | +28.1% | 🟡 Amarillo |
| 2026-12-30 | Crystal Palace vs AFC Bournemouth | 3.60 / 3.65 / 2.00 | +90.6% / -1.7% / -59.8% | 2.5 (1.80 / 2.00) | -3.7% / -7.0% | +0.5 (1.74 / 1.95) | +39.0% / -60.7% | 47.8% | Local | +90.6% | 🟡 Amarillo |
| 2026-12-30 | Fulham vs Arsenal | 6.50 / 4.20 / 1.53 | +20.8% / -12.6% / -7.5% | 2.5 (1.91 / 1.87) | +20.3% / -30.9% | +0.5 (2.45 / 1.48) | -3.5% / -10.5% | 49.3% | Total 3.5 más | +55.7% | 🟡 Amarillo |
| 2026-12-30 | Ipswich Town vs Chelsea | 5.00 / 3.95 / 1.69 | -7.1% / -20.9% / +3.7% | 2.5 (1.80 / 2.00) | +10.4% / -22.6% | +0.5 (2.15 / 1.62) | -17.0% / -0.2% | 42.1% | Total 3.5 más | +32.1% | 🟡 Amarillo |
| 2026-12-30 | Manchester United vs Sunderland | 1.56 / 4.40 / 5.75 | -27.5% / +21.4% / +48.2% | 2.5 (1.74 / 2.10) | +3.8% / -15.2% | -0.5 (1.50 / 2.40) | -30.1% / +28.1% | 58.4% | DNB visitante | +52.5% | 🟡 Amarillo |
| 2026-12-30 | Newcastle United vs Nottingham Forest | 2.00 / 3.60 / 3.75 | +3.1% / +1.2% / -23.7% | 2.5 (1.80 / 2.00) | -6.1% / -4.4% | -0.5 (1.91 / 1.77) | -1.6% / -14.2% | 50.0% | Total 1.5 menos | +24.2% | 🟡 Amarillo |
| 2026-12-30 | Estoril vs Alverca | 2.65 / 3.40 / 2.60 | -19.8% / -8.6% / +11.5% | 2.5 (1.83 / 1.91) | +1.2% / -14.5% | +0.5 (1.50 / 2.45) | -14.3% / +5.0% | 50.3% | AH visitante -0.5 | +15.0% | 🟡 Amarillo |

**Resumen:** 0 verdes, 15 amarillos, 1 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: FC Porto–C.D. Nacional (mejor EV +88.3%, Empate).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
