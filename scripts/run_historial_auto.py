#!/usr/bin/env python3
"""Rutina de los lunes: historial de la semana cerrada (A4).

Determina sola cual es la semana cerrada y corre
scripts/calcular_historial_auto.py para ella:

  - Lee scripts/config/semana-actual.json (semana N y sus fechas).
  - Si la ultima fecha de N ya paso (hoy es lunes y la semana termino
    el domingo), la cerrada es N — da igual si cambiar_semana.py ya
    roto el config o todavia no: si N ya termino, es N; si N sigue en
    curso, es N-1.
  - Exige que data/semana-{cerrada}/ev.json exista; si no, falla fuerte.

Se corre los lunes (workflow .github/workflows/actualizar-historial.yml,
lunes 13:00 UTC = 07:00 CST) o a mano. NO va en run_semana.py: el flujo
diario corre la semana en curso, con partidos sin jugar; el historial
solo tiene sentido sobre la semana cerrada y sus ev.json congelados.

Fuentes pre-partido (arqueologia git, salvo --sin-git): el flujo diario
REGENERA la tabla Poisson y el ev.json cada dia, y desde el sabado las
probabilidades ya incluyen los resultados del viernes en los ultimos 5
(semana 2: 9/38 favoritos cambiaron entre la tabla del 27 nov y el
congelado). Por eso, antes de calcular, este wrapper resuelve desde el
historial de git la ultima version de cada archivo ANTES del segundo
dia de la semana (regla verificada en la semana 2: da la tabla del 27
nov, identica en numeros a la del 26 nov) y la pasa como --tabla-pre /
--ev-pre. Necesita el historial completo en el checkout (el workflow
usa fetch-depth: 0). Si no hay git o no aparece ningun commit, avisa y
sigue con el congelado (el JSON lleva la advertencia de deriva).

Uso:
    python3 scripts/run_historial_auto.py
    python3 scripts/run_historial_auto.py --semana 2 --fecha 2026-11-30
    python3 scripts/run_historial_auto.py --sin-fetch --permitir-parcial
    python3 scripts/run_historial_auto.py --sin-git  # sin arqueología git
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
from rutas_seguras import comando_seguro, validar_rutas_args  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MX = ZoneInfo("America/Mexico_City")


def hoy_mexico():
    return datetime.now(MX).date()


def _git(args, cwd=ROOT):
    # Solo lectura: log/show. Nada de comandos que escriban o
    # ejecuten hooks, vengan de donde vengan los argumentos.
    if not args or args[0] not in ("log", "show"):
        raise ValueError(f"subcomando git no permitido: {args!r}")
    r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True,
                       text=True)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def resolver_pre_match(semana, dest_dir):
    """Ultima version pre-partido de tabla + ev.json por config.

    Por config (fin de semana y entre semana): primer dia de sus fechas;
    corte = ese dia + 1 (00:00 UTC, o sea, antes del segundo dia). Es una
    heuristica, no una garantia: una version escrita durante el primer
    dia podria llevar resultados tempranos de ese dia en los ultimos 5.
    En la semana 2 esta regla da la tabla del 27 nov 20:18 UTC, con los
    mismos numeros que la del 26 nov (el calculo manual), mientras que
    las versiones del 28 nov ya traen los numeros cambiados. La
    correccion de fondo (congelar las predicciones en el flujo diario)
    queda como pendiente para el jefe (ver README). Devuelve (tablas,
    evs): rutas en dest_dir."""
    os.makedirs(dest_dir, exist_ok=True)
    tablas, evs = [], []
    for suf in ("", "-entresemana"):
        cfg_path = os.path.join(ROOT, "scripts", "config",
                                f"semana-{semana}{suf}.json")
        try:
            cfg = json.load(open(cfg_path, encoding="utf-8"))
            fechas = sorted(cfg.get("fechas") or [])
            if not fechas:
                print(f"AVISO: {cfg_path} sin fechas; sin pre-partido "
                      f"para '{suf or 'fin de semana'}'.")
                continue
            primer = date.fromisoformat(fechas[0])
        except (OSError, ValueError) as e:
            print(f"AVISO: no se pudo leer {cfg_path} ({e}); sin "
                  f"pre-partido para '{suf or 'fin de semana'}'.")
            continue
        corte = (primer + timedelta(days=1)).isoformat() + "T00:00:00Z"
        for kind, rel in (
                ("tabla", f"data/semana-{semana}{suf}/"
                          f"tabla-poisson-semana-{semana}{suf}.md"),
                ("ev", f"data/semana-{semana}{suf}/ev.json")):
            try:
                sha = _git(["log", "-1", "--format=%H",
                            f"--before={corte}", "--", rel])
            except RuntimeError as e:
                print(f"AVISO: {e}; sin pre-partido para {rel}.")
                continue
            if not sha:
                print(f"AVISO: sin commit de {rel} antes de {corte}.")
                continue
            if not re.fullmatch(r"[0-9a-f]{40}", sha):
                print(f"AVISO: sha inesperado de git log: {sha!r}")
                continue
            try:
                contenido = _git(["show", f"{sha}:{rel}"])
            except RuntimeError as e:
                print(f"AVISO: {e}; sin pre-partido para {rel}.")
                continue
            nombre = (f"tabla-poisson-semana-{semana}{suf}.md"
                      if kind == "tabla"
                      else f"ev{suf or '-fs'}.json")
            ruta = os.path.join(dest_dir, nombre)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
            print(f"Pre-partido{suf or ' (fs)'}: {rel} @ {sha[:10]} "
                  f"(antes de {corte}) -> {ruta}.")
            (tablas if kind == "tabla" else evs).append(ruta)
    return tablas, evs


def semana_cerrada(hoy=None):
    """Numero de la semana cerrada segun scripts/config/semana-actual.json.

    N es la semana del config. Si su ultima fecha ya paso, la cerrada es
    N (la rotacion a N+1 puede no haber ocurrido todavia). Si N sigue en
    curso, la cerrada es N-1."""
    hoy = hoy or hoy_mexico()
    ruta = os.path.join(ROOT, "scripts", "config", "semana-actual.json")
    cfg = json.load(open(ruta, encoding="utf-8"))
    n = int(cfg["semana"])
    fechas = cfg.get("fechas") or []
    if fechas and max(fechas) < hoy.isoformat():
        return n, f"semana {n} termino el {max(fechas)} (hoy {hoy})"
    return n - 1, (f"semana {n} en curso ({min(fechas)}–{max(fechas)}); "
                   f"la cerrada es la {n - 1} (hoy {hoy})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semana", type=int, default=None,
                    help="forzar la semana cerrada (por defecto: autodetectar)")
    ap.add_argument("--fecha", default=None,
                    help="fecha de cálculo (por defecto hoy en México)")
    ap.add_argument("--sin-fetch", action="store_true",
                    help="no consultar ESPN en vivo")
    ap.add_argument("--sin-git", action="store_true",
                    help="no resolver fuentes pre-partido desde git")
    ap.add_argument("--tabla-pre", action="append", default=[],
                    help="tabla Poisson pre-partido (.md) — repetible")
    ap.add_argument("--ev-pre", action="append", default=[],
                    help="ev.json pre-partido — repetible")
    ap.add_argument("--permitir-parcial", action="store_true",
                    help="escribir aunque falten resultados finales")
    args = ap.parse_args()
    validar_rutas_args(args)

    hoy = hoy_mexico()
    if hoy.weekday() != 0 and args.semana is None and not args.fecha:
        print(f"AVISO: hoy es {hoy} ({hoy.strftime('%A')}), no lunes. "
              "La rutina es de los lunes; se sigue igualmente porque "
              "se pidio a mano (usa --semana para forzar una semana).")
    if args.semana is not None:
        cerrada = args.semana
        motivo = f"semana forzada con --semana {cerrada}"
    else:
        cerrada, motivo = semana_cerrada(hoy)
    print(f"Semana cerrada: {cerrada} ({motivo}).")

    ev = os.path.join(ROOT, "data", f"semana-{cerrada}", "ev.json")
    if not os.path.exists(ev):
        print(f"ERROR: falta {ev}. La semana cerrada no tiene ev.json "
              "congelado; no se puede calcular el historial.")
        return 1

    cmd = [sys.executable, "scripts/calcular_historial_auto.py",
           "--semana", str(cerrada)]
    if args.fecha:
        cmd += ["--fecha", args.fecha]
    if args.sin_fetch:
        cmd += ["--sin-fetch"]
    if args.permitir_parcial:
        cmd += ["--permitir-parcial"]
    tablas_pre = list(args.tabla_pre)
    evs_pre = list(args.ev_pre)
    tmpdir = None
    if not args.sin_git and not (tablas_pre and evs_pre):
        tmpdir = tempfile.mkdtemp(prefix="prematch-semana-")
        try:
            t, e = resolver_pre_match(cerrada, tmpdir)
        except Exception as exc:  # noqa: BLE001 — no bloquear el lunes
            print(f"AVISO: arqueología git falló ({exc}); se sigue con "
                  "el congelado.")
            t, e = [], []
        tablas_pre += t
        evs_pre += e
    for ruta in tablas_pre:
        cmd += ["--tabla-pre", ruta]
    for ruta in evs_pre:
        cmd += ["--ev-pre", ruta]
    r = subprocess.run(comando_seguro(cmd), cwd=ROOT)
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
