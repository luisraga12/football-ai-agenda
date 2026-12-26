# Tabla de momios y valor esperado — Semana 6 (Football AI Agenda)

**Partidos:** 2026-12-25 al 2026-12-27, horas de Monterrey (CST). **Fuente de momios:** ESPN (API pública sin clave), DraftKings salvo que se indique otro proveedor. **Fecha de consulta:** 2026-12-26.

**Método:** EV = probabilidad Poisson (tabla-poisson-semana-6.md) × momio decimal − 1. Probabilidades calibradas (28 nov 2026): se encogen hacia las tasas base reales (α=0.35) antes de calcular el EV; la probabilidad cruda queda en prob_cruda de ev.json. Semáforo (base de Luis, regla v5): verde prob ≥ 60% y momio ≥ 2.0; amarillo EV ≥ 0 y prob ≥ 25% y momio < 8.0; rojo todo lo demás (EV < 0, prob < 25% o momio ≥ 8.0). La línea del total varía por partido (la publicada por DraftKings: 2.5, 3.5 o 4.5); el P(over) se calculó para esa línea desde los xG. BTTS: probabilidad Poisson completa (ambos anotan); el EV se calcula solo con momio BSD (llave 'bsd' en momios.json); sin esa llave no lleva EV porque ESPN/DraftKings no trae momio de BTTS en esta fuente.

| Fecha | Partido | 1X2 (decimal) | EV 1 / X / 2 | Total (línea) | EV Más / Menos | Spread (línea local) | EV Spread local / visitante | P(BTTS) | Mejor pick | EV | Semáforo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | Aston Villa vs Leeds United | 2.05 / 3.50 / 3.60 | -9.5% / +3.5% / -5.3% | 2.5 (1.77 / 2.05) | -6.7% / -3.1% | -0.5 (2.05 / 1.69) | -9.5% / -5.6% | 53.1% | Empate | +3.5% | 🟡 Amarillo |
| 2026-12-26 | Everton vs Sunderland | 1.80 / 3.55 / 4.70 | -28.1% / +4.8% / +43.5% | 2.5 (2.05 / 1.77) | +12.2% / -19.9% | -0.5 (1.71 / 2.00) | -31.5% / +20.1% | 54.7% | Visita | +43.5% | 🟡 Amarillo |
| 2026-12-26 | Fulham vs Brighton & Hove Albion | 4.90 / 3.85 / 1.71 | +22.3% / +9.2% / -20.0% | 2.5 (1.71 / 2.10) | -20.9% / +13.2% | +0.5 (2.10 / 1.67) | +12.0% / -22.2% | 41.4% | Local | +22.3% | 🔴 Rojo |
| 2026-12-26 | Hull City vs Liverpool | 5.25 / 4.40 / 1.61 | +83.4% / +36.7% / -45.4% | 3.5 (2.30 / 1.62) | -64.7% / +37.6% | +0.5 (2.30 / 1.54) | +51.8% / -47.6% | 48.4% | Total 1.5 menos | +103.1% | 🟡 Amarillo |
| 2026-12-26 | Ipswich Town vs Brentford | 4.60 / 4.20 / 1.69 | +12.4% / -2.8% / -11.4% | 3.5 (2.35 / 1.61) | -0.3% / -7.5% | +0.5 (2.15 / 1.62) | +2.3% / -14.8% | 48.8% | Local | +12.4% | 🔴 Rojo |
| 2026-12-26 | Newcastle United vs Manchester City | 3.70 / 3.85 / 1.95 | +58.4% / +11.7% / -45.0% | 3.5 (2.30 / 1.62) | -38.8% / +19.3% | +0.5 (1.83 / 1.87) | +31.7% / -47.4% | 51.5% | DNB local | +64.1% | 🟢 Verde |
| 2026-12-26 | Tottenham Hotspur vs AFC Bournemouth | 2.20 / 3.50 / 3.25 | +3.8% / +9.1% / -29.7% | 2.5 (1.67 / 2.25) | -23.3% / +21.5% | -0.5 (2.10 / 1.67) | -0.9% / -12.0% | 46.4% | Menos 2.5 | +21.5% | 🟡 Amarillo |
| 2026-12-27 | Coventry City vs Chelsea | 4.70 / 4.30 / 1.65 | -8.7% / -4.7% / -3.9% | 2.5 (1.57 / 2.40) | +2.4% / -16.4% | +0.5 (2.20 / 1.61) | -8.5% / -6.2% | 57.0% | Total 3.5 más | +29.7% | 🟡 Amarillo |
| 2026-12-27 | Crystal Palace vs Arsenal | 8.00 / 5.00 / 1.38 | +122.8% / +27.6% / -35.4% | 2.5 (1.59 / 2.40) | +7.9% / -23.1% | +1.5 (1.71 / 2.00) | -8.5% / -6.7% | 64.3% | Local | +122.8% | 🔴 Rojo |
| 2026-12-27 | Manchester United vs Nottingham Forest | 2.10 / 3.70 / 3.35 | -18.2% / -0.8% / +14.6% | 2.5 (1.62 / 2.30) | -0.2% / -11.2% | -0.5 (2.00 / 1.74) | -22.0% / +6.2% | 57.6% | Córners menos 9.5 | +36.7% | 🟡 Amarillo |
| 2026-12-27 | Santa Clara vs Estrela | 1.87 / 3.60 / 4.10 | -39.2% / +10.1% / +51.2% | 2.5 (2.00 / 1.77) | +2.2% / -13.5% | -0.5 (1.80 / 1.91) | -41.4% / +28.8% | 51.8% | Visita | +51.2% | 🟡 Amarillo |

**Resumen:** 1 verdes, 7 amarillos, 3 rojos, 0 pendientes, 0 terminados sin momio.
Único(s) sin valor: Fulham–Brighton & Hove Albion (mejor EV +22.3%, Local), Ipswich Town–Brentford (mejor EV +12.4%, Local), Crystal Palace–Arsenal (mejor EV +122.8%, Local).

**Advertencia:** el modelo Poisson usa solo los últimos partidos por equipo y puede exagerar rachas; los EV extremos reflejan desacuerdo fuerte entre el modelo y el mercado, no una certeza.
