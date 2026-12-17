#!/usr/bin/env python3
"""Bootstrap del ev.json de entre semana (Football AI Agenda).

Callejon sin salida que desbloquea (8 dic 2026, Semana 4):
actualizar-poisson.yml corre primero el pipeline de fin de semana
(run_semana.py con semana-actual.json) y despues el de entre semana
(run_semana.py con semana-N-entresemana.json). Pero el paso 10 del
primer pipeline, generar_mapas.py, mezcla LOS DOS configs
(cargar_configs) y exige `time` para cada partido del detalle; el
`time` sale de la `hora` del ev.json de cada semana. En la primera
corrida de una semana nueva el ev.json de entre semana NO existe
todavia (lo crea el segundo pipeline, que aun no corrio), asi que
generar_mapas.py falla con "VALIDACION FALLIDA: 42 sin time", el
pipeline de fin de semana muere en su paso 10, el de entre semana
nunca corre y el ev.json de entre semana nunca se crea ni se
commitea. Cada corrida siguiente arranca de un checkout limpio sin
ev.json y falla igual. Intercambiar el orden no lo arregla: el
generar_mapas de entre semana tambien mezcla los dos configs y
fallaria con los partidos de fin de semana.

Este script rompe el ciclo: antes del pipeline de fin de semana,
genera el ev.json de entre semana corriendo los pasos 0-5 del
pipeline (descubrir, recolectar_datos, calcular_poisson,
generar_tabla, recolectar_momios, calcular_ev) con el config de
entre semana. Esos pasos son justo los que generar_mapas.py
necesita de la semana de entre semana: ev.json (hora), raw/
verified_events.json (espn_event_id), raw/teams_last5.json
(ultimos 5) y raw/schedule_*.json (competicion). Los pasos 6-13
(movimientos, tendencias, XI probable, estadisticas, mapas,
Fuerza, resultados, parlay) NO se corren aqui: los hace el
pipeline de entre semana cuando corre despues, en la misma
corrida del workflow.

Condicional e idempotente:
  - Si no existe el config de entre semana (semana sin partidos
    entre semana), no hace nada (exit 0).
  - Si el ev.json de entre semana YA existe (checkout ya lo trae
    porque una corrida anterior lo creo y lo commiteo), no hace
    nada: cero trabajo extra y cero llamadas a ESPN en las
    corridas normales del resto de la semana.
  - Si el config de entre semana existe pero queda con 0 partidos
    despues del descubrimiento, tampoco hace nada (no hay nada que
    calcular; generar_mapas no exige time de cero partidos).
  - Si el ev.json no existe, corre los 6 pasos. Si alguno falla,
    el script muere ahi con el codigo de ese paso (fallo duro):
    seguir no serviria de nada, porque generar_mapas.py fallaria
    despues con el mismo bloqueo y un mensaje mas confuso; la
    siguiente corrida programada (cada hora) reintenta sola.

El nombre del config de entre semana se deriva de
scripts/config/semana-actual.json (campo "semana": N ->
scripts/config/semana-N-entresemana.json, salida
data/semana-N-entresemana); nunca se hardcodea el numero de
semana. Si semana-actual.json ya es un config de entre semana
("N-entresemana"), ese mismo es el config a bootstrapear.

Uso (desde la raiz del repo, como paso de actualizar-poisson.yml,
despues de "Cambiar semana si toca" y antes del pipeline de fin
de semana):
    python3 scripts/bootstrap_entresemana.py
"""

import argparse
import json
import os
import subprocess
import sys
import time
from rutas_seguras import comando_seguro, semana_valida, validar_rutas_args  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Pasos 0-5 del pipeline (run_semana.py), en orden, con la misma
# linea de comandos que usa el orquestador.
PASOS = [
    ("descubrir", "scripts/descubrir_partidos.py"),
    ("recolectar_datos", "scripts/recolectar_datos.py"),
    ("calcular_poisson", "scripts/calcular_poisson.py"),
    ("generar_tabla", "scripts/generar_tabla.py"),
    ("recolectar_momios", "scripts/recolectar_momios.py"),
    ("calcular_ev", "scripts/calcular_ev.py"),
]


def run(cmd):
    """Corre un paso del pipeline; si falla, muere con su codigo."""
    inicio = time.time()
    print(f"$ {' '.join(cmd)}", flush=True)
    r = subprocess.run(comando_seguro(cmd), cwd=ROOT)
    dur = time.time() - inicio
    if r.returncode != 0:
        print(f"ERROR: bootstrap_entresemana: el paso {' '.join(cmd)} "
              f"fallo con codigo {r.returncode} ({dur:.1f}s). "
              "El pipeline de fin de semana fallaria despues en "
              "generar_mapas por falta de ev.json de entre semana; "
              "se aborta aqui para que el error sea este y no ese.",
              flush=True)
        sys.exit(r.returncode)
    print(f"(paso ok en {dur:.1f}s)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="scripts/config/semana-actual.json",
                    help="config vigente (por defecto semana-actual.json); "
                         "de el se deriva el config de entre semana")
    args = ap.parse_args()
    validar_rutas_args(args)

    ruta_actual = os.path.join(ROOT, args.config)
    with open(ruta_actual, encoding="utf-8") as f:
        actual = json.load(f)
    semana = semana_valida(actual.get("semana"))
    base = os.path.dirname(args.config)

    if semana.endswith("-entresemana"):
        cfg_entresemana = args.config
        numero = semana.split("-")[0]
    else:
        numero = semana
        cfg_entresemana = os.path.join(
            base, f"semana-{numero}-entresemana.json")
    outdir = f"data/semana-{numero}-entresemana"
    ev_path = os.path.join(ROOT, outdir, "ev.json")

    # Guarda 1: sin config de entre semana no hay nada que hacer.
    if not os.path.isfile(os.path.join(ROOT, cfg_entresemana)):
        print(f"Bootstrap entresemana: {cfg_entresemana} no existe "
              "(semana sin partidos entre semana); no se hace nada.")
        return 0
    # Guarda 2: ev.json ya existe -> corrida normal, cero trabajo.
    if os.path.isfile(ev_path):
        print(f"Bootstrap entresemana: {ev_path} ya existe; no se "
              "hace nada (cero llamadas a ESPN).")
        return 0

    print(f"Bootstrap entresemana: {ev_path} no existe; se generan "
          f"los pasos 0-5 para {cfg_entresemana} "
          f"(semana {numero}-entresemana).", flush=True)
    inicio_total = time.time()
    for i, (nombre, script) in enumerate(PASOS):
        # Guarda 3: despues del descubrimiento, si el config sigue
        # con 0 partidos no hay nada que calcular.
        if nombre == "recolectar_datos":
            with open(os.path.join(ROOT, cfg_entresemana),
                      encoding="utf-8") as f:
                n = len(json.load(f).get("partidos") or [])
            if n == 0:
                print("Bootstrap entresemana: el config de entre "
                      "semana quedo con 0 partidos tras el "
                      "descubrimiento; no hay nada que calcular.")
                return 0
        run([sys.executable, script, "--config", cfg_entresemana,
             "--out", outdir])
    dur_total = time.time() - inicio_total
    if not os.path.isfile(ev_path):
        print(f"ERROR: bootstrap_entresemana: los 6 pasos corrieron "
              f"pero {ev_path} no existe.", flush=True)
        return 1
    n_partidos = len(json.load(open(ev_path, encoding="utf-8"))
                     .get("partidos") or [])
    print(f"Bootstrap entresemana OK en {dur_total:.1f}s: {ev_path} "
          f"con {n_partidos} partidos. El pipeline de fin de semana "
          "ya puede llegar a generar_mapas sin bloquearse.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
