#!/usr/bin/env python3
"""Cambia la semana de la agenda automáticamente (Football AI Agenda).

Reemplaza scripts/cambiar_semana.py (versión del 29 nov 2026, que
generaba los configs VACÍOS y dejaba que descubrir_partidos.py los
llenara en la misma corrida). Esta versión descubre los partidos
ella misma y escribe los 3 configs COMPLETOS, así la semana nueva
existe entera aunque la corrida de Poisson falle después.

Hallazgo (jefe, 7 dic 2026): la versión anterior NUNCA se ejecutó.
Existe en el repo pero ningún workflow la llama (ni
actualizar-poisson.yml ni run_semana.py la invocan), por eso el 7 dic
2026 la página siguió en Semana 3: no había config de Semana 4.
Este archivo se corre desde el workflow nuevo
.github/workflows/cambiar-semana.yml (lunes ~06:00 CST) y, como red
de seguridad, también como primer paso de actualizar-poisson.yml
(ver README.md).

Cómo funciona: lee scripts/config/semana-actual.json y compara hoy
(America/Mexico_City) con su última fecha:
  - Si hoy sigue dentro de la semana del config, NO hace nada (exit 0).
  - Si hoy ya pasó la última fecha, genera la semana nueva (N+1):
      * semana-(N+1).json: semana N+1, nombre "Semana N+1",
        fechas = viernes, sábado y domingo de la semana en curso,
        cutoff = jueves 23:59:59Z (día antes del viernes),
        ligas = las del config viejo (las 15 domésticas),
        partidos = descubiertos en ESPN para esas fechas.
      * semana-(N+1)-entresemana.json: semana "N+1-entresemana",
        nombre "Semana N+1 entre semana",
        fechas = lunes a jueves de la semana en curso,
        cutoff = domingo anterior 23:59:59Z (día antes del lunes),
        ligas = TODAS las del alcance (17, incluidas Champions y
        Europa League), partidos = descubiertos en ESPN.
      * semana-actual.json: copia byte a byte del config de fin de
        semana nuevo (convención del repo: semana-actual.json SIEMPRE
        es el config del fin de semana vigente).
    Entre semana juegan todas las ligas, no solo Champions/Europa/
    Liga MX: los lunes hay LaLiga, Serie A y Super Lig, y hay
    jornadas completas de Premier entre semana.

Descubrimiento (igual que descubrir_partidos.py):
  - ESPN keyless (site.api.espn.com), un query por liga y fecha.
  - La fecha del partido es el kickoff UTC convertido a CST (UTC-6).
  - Solo partidos que faltan por jugarse (estado 'pre'); los ya
    terminados ('post') NO se agregan.
  - Nunca se inventa un partido: si ESPN no tiene partidos para una
    fecha o liga, esa fecha/liga simplemente no aporta partidos.
  - Sin duplicados (clave home_id|away_id|fecha).

Idempotencia: si la semana nueva ya existe y su contenido es igual
al que se generaría, no se reescribe nada. Si hoy sigue dentro de
la semana vigente, no se hace nada. Correr el script dos veces el
mismo lunes es seguro.

Reglas:
  - La semana es lunes a domingo. El split entre semana / fin de
    semana se conserva (entre semana = lun-jue, fin de semana =
    vie-dom), porque la página y los scripts leen los dos configs.
  - Nunca toca los datos de la semana vieja (data/semana-N/ queda
    como historial en git).
  - Si el config no trae un número de semana entero (p. ej. un config
    entre semana), falla fuerte (exit 1): este script solo rota el
    config principal.
  - Si la semana nueva no tiene NINGÚN partido en ESPN, se escriben
    los configs vacíos igual (honesto: no hay partidos) y la corrida
    de Poisson fallará en validación de forma ruidosa, no silenciosa.
    La página seguirá mostrando la semana vieja hasta que haya datos.

Uso:
    python3 scripts/cambiar_semana.py [--config scripts/config/semana-actual.json]
                                       [--hoy YYYY-MM-DD]
                                       [--out-dir scripts/config]
    --hoy solo existe para probar (por defecto: hoy en
    America/Mexico_City). --out-dir redirige los 3 archivos
    (para probar en seco sin tocar scripts/config/).
"""

import argparse
import json
import os
import sys
import time
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

# Modulo hermano (scripts/): los scripts siempre se corren como
# `python3 scripts/*.py` desde la raiz del repo, asi que resuelve.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from http_resiliente import descargar_json
from rutas_seguras import validar_rutas_args  # noqa: E402

MX = ZoneInfo("America/Mexico_City")
CST = MX  # alias: la agenda es de Monterrey (CST, sin horario de verano)
BASE = "https://site.api.espn.com/apis/site/v2/sports/soccer"

# Ligas del alcance de la agenda (orden del jefe, 22 nov 2026;
# mismo ALCANCE que descubrir_partidos.py).
ALCANCE = {
    'mex.1': 'Liga MX',
    'eng.1': 'Premier League',
    'esp.1': 'LaLiga',
    'ger.1': 'Bundesliga',
    'ita.1': 'Serie A',
    'uefa.champions': 'Champions League',
    'uefa.europa': 'Europa League',
    'usa.1': 'MLS',
    'tur.1': 'Turkish Super Lig',
    'ned.1': 'Eredivisie',
    'fra.1': 'Ligue 1',
    'por.1': 'Portuguese Primeira Liga',
    'den.1': 'Danish Superliga',
    'gre.1': 'Greek Super League',
    'arg.1': 'Argentine Liga Profesional de Fútbol',
    'bra.1': 'Brazilian Serie A',
    'col.1': 'Colombian Primera A',
}


def _fechas_semana(lunes):
    """7 fechas ISO (lun-dom) a partir del lunes dado."""
    return [(lunes + timedelta(days=i)).isoformat() for i in range(7)]


def descubrir(fechas, ligas):
    """Partidos de ESPN para las fechas y ligas dadas.

    Devuelve una lista de dicts con home/home_id/away/away_id/fecha/
    liga, ordenada por (fecha, liga, home). Solo partidos 'pre'
    (no terminados). Nunca inventa nada: si ESPN no trae un partido,
    no aparece.
    """
    vistos = {}
    for lg in ligas:
        for d in fechas:
            dstr = d.replace('-', '')
            try:
                data = descargar_json(
                    f"{BASE}/{lg}/scoreboard?dates={dstr}")
            except Exception as ex:
                print(f"  !! no se pudo {lg} {dstr}: {ex}")
                continue
            for e in data.get('events', []):
                comp = e['competitions'][0]
                home = next(c for c in comp['competitors']
                            if c['homeAway'] == 'home')
                away = next(c for c in comp['competitors']
                            if c['homeAway'] == 'away')
                dt = datetime.fromisoformat(
                    e['date'].replace('Z', '+00:00')).astimezone(CST)
                estado = e.get('status', {}).get('type', {}).get('state')
                if estado == 'post':
                    continue
                fecha_cst = dt.strftime('%Y-%m-%d')
                if fecha_cst not in fechas:
                    continue
                key = (str(home['team']['id']),
                       str(away['team']['id']), fecha_cst)
                vistos[key] = {
                    'home': home['team']['displayName'],
                    'home_id': home['team']['id'],
                    'away': away['team']['displayName'],
                    'away_id': away['team']['id'],
                    'fecha': fecha_cst,
                    'liga': lg}
            time.sleep(0.2)
    return sorted(vistos.values(),
                    key=lambda v: (v['fecha'], v['liga'], v['home']))


def _escribir_si_cambio(ruta, contenido):
    """Escribe el JSON solo si es distinto al que ya existe.

    Devuelve True si escribió (o el archivo no existía), False si el
    contenido ya era igual y no se tocó nada.
    """
    nuevo = json.dumps(contenido, indent=1, ensure_ascii=False) + "\n"
    if os.path.exists(ruta):
        with open(ruta, encoding="utf-8") as f:
            if f.read() == nuevo:
                return False
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(nuevo)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config",
                    default="scripts/config/semana-actual.json",
                    help="config principal de la semana")
    ap.add_argument("--hoy", default=None,
                    help="fecha YYYY-MM-DD (por defecto: hoy en "
                         "America/Mexico_City; solo para probar)")
    ap.add_argument("--out-dir", default=None,
                    help="carpeta de salida (por defecto: la del "
                         "config; para probar en seco)")
    args = ap.parse_args()
    validar_rutas_args(args)

    ruta = args.config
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
    fechas_mw = dias[0:4]   # lun-jue
    fechas_fs = dias[4:7]   # vie-dom

    out_dir = args.out_dir or os.path.dirname(os.path.abspath(ruta))
    os.makedirs(out_dir, exist_ok=True)

    # --- descubrir partidos de la semana nueva (las 7 fechas) ---
    print(f"CAMBIO DE SEMANA: {semana} -> {nueva} "
          f"(semana lun {dias[0]} a dom {dias[6]}). Descubriendo en ESPN...")
    partidos = descubrir(dias, list(ALCANCE))
    mw = [p for p in partidos if p['fecha'] in fechas_mw]
    fs = [p for p in partidos if p['fecha'] in fechas_fs]
    print(f"  ESPN: {len(partidos)} partidos en la semana "
          f"({len(mw)} entre semana, {len(fs)} fin de semana).")
    ligas_sin = sorted(set(ALCANCE) - {p['liga'] for p in partidos})
    if ligas_sin:
        print(f"  Ligas sin partidos esta semana: {', '.join(ligas_sin)} "
              "(verificado en ESPN, no inventado).")
    if not partidos:
        print("  AVISO: ESPN no trae NINGÚN partido para esta semana; "
              "los configs se escriben vacíos y la corrida de Poisson "
              "fallará en validación de forma ruidosa.")

    # --- config principal (fin de semana: vie-dom) ---
    # Ligas del fin de semana: las del config viejo (las 15
    # domésticas; Champions y Europa no juegan fin de semana).
    nuevo_fs = {
        "cutoff": jueves.isoformat() + "T23:59:59Z",
        "fechas": fechas_fs,
        "ligas": cfg.get("ligas") or {},
        "nombre": f"Semana {nueva}",
        "partidos": fs,
        "semana": nueva,
    }

    # --- config entre semana (lun-jue): TODAS las ligas del alcance ---
    nuevo_mw = {
        "cutoff": domingo_ant.isoformat() + "T23:59:59Z",
        "fechas": fechas_mw,
        "ligas": dict(ALCANCE),
        "nombre": f"Semana {nueva} entre semana",
        "partidos": mw,
        "semana": f"{nueva}-entresemana",
    }

    # --- escribir (solo si cambió) ---
    ruta_fs = os.path.join(out_dir, f"semana-{nueva}.json")
    ruta_mw = os.path.join(out_dir, f"semana-{nueva}-entresemana.json")
    ruta_actual = os.path.join(out_dir, "semana-actual.json")
    cambios = []
    if _escribir_si_cambio(ruta_fs, nuevo_fs):
        cambios.append(f"semana-{nueva}.json ({len(fs)} partidos)")
    if _escribir_si_cambio(ruta_mw, nuevo_mw):
        cambios.append(f"semana-{nueva}-entresemana.json ({len(mw)} partidos)")
    # semana-actual.json SIEMPRE es copia del fin de semana nuevo.
    if _escribir_si_cambio(ruta_actual, nuevo_fs):
        cambios.append("semana-actual.json")
    if cambios:
        print("Escrito: " + "; ".join(cambios))
    else:
        print("Sin cambios: la semana nueva ya existía con el mismo "
              "contenido; no se reescribió nada.")


if __name__ == "__main__":
    main()
