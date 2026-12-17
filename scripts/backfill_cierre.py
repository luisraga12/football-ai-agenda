"""Rescata el snapshot final de partidos terminados sin snapshots (M3).

Uso (una sola vez, a mano, desde la raiz del repo):
    python3 scripts/backfill_cierre.py [--desde 2026-11-30] [--dry-run]

Motivo (3 dic 2026): 28 de 37 partidos terminados de la semana 3 no
tienen NINGUN snapshot en data/live-log, porque el programador de
GitHub casi no disparo el workflow de vivo mientras jugaban (ver
M3/DIAGNOSTICO.md). La trayectoria minuto a minuto de esos partidos
esta perdida y NO se puede inventar. Pero el summary de ESPN de un
partido terminado SI trae el boxscore final (TDA, posesion, tiros,
corners — verificado 3 dic 2026 con Flamengo-Chapecoense y
Toluca-Cruz Azul), asi que se puede rescatar UN snapshot por partido
con las stats FINALES.

Lo que escribe: por cada partido de data/vivo.json con estado "post",
con evento_id y SIN snapshot de cierre ya registrado en
data/live-log, una linea en data/live-log/<fecha-partido>.jsonl con
cierre=true y backfill=true. Es un snapshot de PUNTO FINAL, no una
trayectoria: sirve para la calibracion (par final TDA -> goles) y
para contar cobertura, pero NUNCA como "ultimo snapshot en vivo"
(ver generar_resultados.patch en M3: _leer_log_vivo ignora los
cierres para la columna en vivo, porque una prediccion calculada en
el 90' con el marcador final ya conocido no es una prediccion).

Reglas:
  - Solo partidos terminados ("post") con evento_id. Nunca partidos
    en juego ni programados.
  - Nunca duplica: si ya hay un cierre para ese evento (del bucle en
    vivo o de un backfill anterior), se salta.
  - Nunca inventa: minuto y marcador se toman de vivo.json (el "90'+X'"
    que ESPN publico); las stats, del summary final de ESPN. Si el
    summary falla, el partido queda pendiente (se lista al final) y
    NO se escribe nada para el.
  - No toca vivo.json ni ningun otro archivo: solo anade lineas al
    log. El commit es manual, como cualquier cambio al repo.
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

# Modulo hermano (scripts/): se corre como `python3 scripts/*.py`.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generar_vivo import (  # noqa: E402
    _armar_snapshot,
    _claves_existentes,
    _clave_snapshot,
    _ya_hay_cierre,
    extraer_rojas_stats,
    summary,
)
from rutas_seguras import validar_rutas_args  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vivo", default="data/vivo.json")
    ap.add_argument("--live-log-dir", default="data/live-log")
    ap.add_argument("--desde", default=None,
                    help="solo partidos con fecha >= YYYY-MM-DD")
    ap.add_argument("--dry-run", action="store_true",
                    help="lista lo que haria sin escribir nada")
    args = ap.parse_args()
    validar_rutas_args(args)

    with open(args.vivo, encoding="utf-8") as f:
        vivo = json.load(f)
    semana = vivo.get("semana")
    partidos = vivo.get("partidos") or []
    # "cuando" del snapshot rescatado = cuando se rescata, no cuando se
    # jugo el partido (la fecha del partido va en fecha_partido).
    ahora_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Claves ya guardadas (hoy no importa aqui: se revisa por evento
    # con _ya_hay_cierre, que escanea todos los archivos del log).
    candidatos = []
    for p in partidos:
        if p.get("estado") != "post":
            continue
        if not p.get("evento_id"):
            continue
        if args.desde and (p.get("fecha") or "") < args.desde:
            continue
        # La fecha se usa como nombre de archivo del log: debe ser
        # YYYY-MM-DD, nada de rutas disfrazadas en vivo.json.
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}",
                            p.get("fecha") or ""):
            continue
        candidatos.append(p)
    print(f"{len(candidatos)} partidos terminados con evento_id "
          f"({args.desde or 'sin filtro de fecha'}).")

    hechos, saltados, fallidos = [], [], []
    for p in candidatos:
        evento = str(p["evento_id"])
        if _ya_hay_cierre(args.live_log_dir, evento):
            saltados.append(f"{p['home']} vs {p['away']} "
                            f"({p.get('fecha')}): ya tiene cierre")
            continue
        try:
            sumario = summary(p["liga"], evento)
        except Exception as e:  # noqa: BLE001 - se lista y se sigue
            fallidos.append(f"{p['home']} vs {p['away']} "
                            f"({p.get('fecha')}): summary: "
                            f"{type(e).__name__}: {e}")
            continue
        rojas, stats, cambios, _min = extraer_rojas_stats(
            sumario, p["home_id"], p["away_id"])
        ext = {
            "evento_id": evento, "fecha": p.get("fecha"),
            "home": p.get("home"), "away": p.get("away"),
            "minuto": p.get("minuto") or "90'",
            "marcador_local": p.get("marcador_local"),
            "marcador_visita": p.get("marcador_visita"),
            "rojas": rojas, "cambios": cambios,
        }
        snap = _armar_snapshot(
            ahora_iso, semana, p["liga"], ext,
            stats, "summary" if stats is not None else "ninguna",
            cierre=True, backfill=True)
        hechos.append((p.get("fecha"), snap))

    print(f"Rescatables: {len(hechos)} | ya con cierre: {len(saltados)} "
          f"| fallidos: {len(fallidos)}")
    for linea in fallidos:
        print(f"  FALLO: {linea}")
    if args.dry_run:
        for fecha, snap in hechos:
            print(f"  [dry-run] {fecha}: {snap['home']} vs "
                  f"{snap['away']} TDA {snap['tda']} -> "
                  f"data/live-log/{fecha}.jsonl")
        return 1 if fallidos else 0

    # Escritura: append-only por archivo de fecha-partido, con el
    # mismo anti-duplicado que el bucle en vivo (por si dos procesos
    # corren a la vez o se re-ejecuta el backfill).
    escritos = 0
    for fecha, snap in hechos:
        path = os.path.join(args.live_log_dir, f"{fecha}.jsonl")
        vistas = _claves_existentes(args.live_log_dir, [fecha])
        if _clave_snapshot(snap) in vistas:
            continue
        os.makedirs(args.live_log_dir, exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(snap, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())
        escritos += 1
    print(f"Escritos: {escritos} snapshots de cierre (backfill=true).")
    print("Recuerda: son puntos finales para calibrar, no trayectoria;")
    print("la columna en vivo de resultados.json los ignora (parche M3).")
    return 1 if fallidos else 0


if __name__ == "__main__":
    sys.exit(main())
