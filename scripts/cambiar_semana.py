#!/usr/bin/env python3
"""Cambia la semana de la agenda automáticamente (Football AI Agenda).

Orden de Luis, 29 nov 2026: la semana es COMPLETA (lunes a domingo) y el
cambio de semana debe detectarlo el sistema solo, sin que nadie toque
el config a mano.

Cómo funciona: se corre como primer paso de actualizar-poisson.yml,
antes de run_semana.py. Lee scripts/config/semana-actual.json y compara
hoy (America/Mexico_City) con su última fecha:
  - Si hoy sigue dentro de la semana del config, NO hace nada (exit 0).
  - Si hoy ya pasó la última fecha, genera la semana nueva:
      * semana-actual.json: semana N+1, nombre "Semana N+1",
        fechas = viernes, sábado y domingo de la semana en curso,
        cutoff = jueves 23:59:59Z (día antes del viernes),
        mismas ligas que el config viejo, partidos = [] (el paso 0,
        descubrir_partidos.py, los llena desde ESPN en la misma corrida).
      * semana-(N+1)-entresemana.json: semana "N+1-entresemana",
        nombre "Semana N+1 entre semana",
        fechas = lunes a jueves de la semana en curso,
        cutoff = domingo anterior 23:59:59Z (día antes del lunes),
        ligas = TODAS las del alcance (las del fin de semana mas
        Champions y Europa League), partidos = [].
    Entre semana juegan todas las ligas, no solo Champions/Europa/Liga
    MX: los lunes hay LaLiga, Serie A y Super Lig, y hay jornadas
    completas de Premier entre semana. Antes el config entre semana
    copiaba las ligas del viejo (9) y los partidos de lun-jue de las
    otras 8 ligas nunca entraban (30 nov 2026: faltaron 5 de ese dia
    y 16 de dic 1-3).
    El paso "Publicar cambios" del workflow commitea ambos configs
    (git add data/ scripts/config/), así que el cambio dura.

Reglas:
  - La semana es lunes a domingo. El split entre semana / fin de semana
    se conserva (entre semana = lun-jue, fin de semana = vie-dom),
    porque la página y los scripts leen los dos configs (mw + fs).
  - Nunca toca los datos de la semana vieja (data/semana-N/ queda
    como historial en git).
  - Si el config no trae un número de semana entero (p. ej. un config
    entre semana), falla fuerte (exit 1): este script solo rota el
    config principal.
  - Si la semana nueva no tiene partidos en ESPN, descubrir no agrega
    nada y la corrida falla en validación como fallaría con un config
    vacío a mano: falla ruidosa, no silenciosa.

Uso:
    python3 scripts/cambiar_semana.py [--config scripts/config/semana-actual.json]
                                       [--hoy YYYY-MM-DD]
    --hoy solo existe para probar (por defecto: hoy en America/Mexico_City).
"""

import argparse
import json
import os
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MX = ZoneInfo("America/Mexico_City")


def _fechas_semana(lunes):
    """7 fechas ISO (lun-dom) a partir del lunes dado."""
    return [(lunes + timedelta(days=i)).isoformat() for i in range(7)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config",
                    default="scripts/config/semana-actual.json",
                    help="config principal de la semana")
    ap.add_argument("--hoy", default=None,
                    help="fecha YYYY-MM-DD (por defecto: hoy en "
                         "America/Mexico_City; solo para probar)")
    args = ap.parse_args()

    ruta = os.path.join(ROOT, args.config)
    with open(ruta, encoding="utf-8") as f:
        cfg = json.load(f)

    semana = cfg.get("semana")
    if not isinstance(semana, int):
        print(f"ERROR: {args.config} trae semana={semana!r} (no es un "
              "entero): este script solo rota el config principal.")
        raise SystemExit(1)
    fechas = cfg.get("fechas") or []
    if not fechas:
        print(f"ERROR: {args.config} no trae fechas.")
        raise SystemExit(1)

    # Hoy en America/Mexico_City, no UTC: el runner corre en UTC y la
    # agenda es de Monterrey (CST, sin horario de verano).
    hoy = (date.fromisoformat(args.hoy) if args.hoy
           else datetime.now(MX).date())
    ultima = date.fromisoformat(fechas[-1])
    if hoy <= ultima:
        print(f"Sin cambio de semana: hoy {hoy} sigue dentro de la "
              f"semana {semana} (última fecha {ultima}).")
        return

    lunes = hoy - timedelta(days=hoy.weekday())
    dias = _fechas_semana(lunes)
    nueva = semana + 1
    jueves = lunes + timedelta(days=3)
    domingo_ant = lunes - timedelta(days=1)

    # --- config principal (fin de semana: vie-dom) ---
    nuevo_fs = {
        "cutoff": jueves.isoformat() + "T23:59:59Z",
        "fechas": dias[4:7],
        "ligas": cfg.get("ligas") or {},
        "nombre": f"Semana {nueva}",
        "partidos": [],
        "semana": nueva,
    }
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(nuevo_fs, f, indent=1, ensure_ascii=False)
        f.write("\n")

    # --- config entre semana (lun-jue) ---
    # Entre semana juegan TODAS las ligas del alcance: las ligas del
    # config entre semana son las del fin de semana (15 domesticas)
    # mas Champions y Europa League. Antes se copiaban las del config
    # entre semana viejo (9 ligas) y los partidos de lun-jue de las
    # otras 8 nunca entraban (30 nov 2026: faltaron 5 de ese dia y 16
    # de dic 1-3, incluidos Barcelona-Atletico y Real Sociedad-Madrid).
    # Por seguridad se mezclan tambien las del config viejo, por si
    # alguna vez hubo ahi una liga que no esta en el fin de semana.
    ruta_mw = os.path.join(ROOT, "scripts", "config",
                           f"semana-{nueva}-entresemana.json")
    ligas_mw = dict(cfg.get("ligas") or {})
    ligas_mw["uefa.champions"] = "Champions League"
    ligas_mw["uefa.europa"] = "Europa League"
    ruta_mw_vieja = os.path.join(ROOT, "scripts", "config",
                                 f"semana-{semana}-entresemana.json")
    if os.path.exists(ruta_mw_vieja):
        try:
            with open(ruta_mw_vieja, encoding="utf-8") as f:
                for k, v in (json.load(f).get("ligas") or {}).items():
                    ligas_mw.setdefault(k, v)
        except (ValueError, OSError):
            pass
    nuevo_mw = {
        "cutoff": domingo_ant.isoformat() + "T23:59:59Z",
        "fechas": dias[0:4],
        "ligas": ligas_mw,
        "nombre": f"Semana {nueva} entre semana",
        "partidos": [],
        "semana": f"{nueva}-entresemana",
    }
    with open(ruta_mw, "w", encoding="utf-8") as f:
        json.dump(nuevo_mw, f, indent=1, ensure_ascii=False)
        f.write("\n")

    print(f"CAMBIO DE SEMANA: {semana} -> {nueva} "
          f"(semana lun {dias[0]} a dom {dias[6]}).")
    print(f"  fin de semana: fechas {dias[4:7]}, cutoff {nuevo_fs['cutoff']}, "
          f"{len(nuevo_fs['ligas'])} ligas, partidos=[] "
          "(los llena descubrir_partidos.py).")
    print(f"  entre semana: fechas {dias[0:4]}, cutoff {nuevo_mw['cutoff']}, "
          f"ligas {sorted(ligas_mw)}, partidos=[].")


if __name__ == "__main__":
    main()
