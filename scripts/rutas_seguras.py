"""Validación de rutas y comandos para los scripts del pipeline.

Motivo (SonarCloud, 17 dic 2026): 150 issues de path traversal
(S2083/S8707) y 8 de command argument injection (S8705/S6350).
Los scripts corren en GitHub Actions con rutas del propio repo y
config propia, sin usuario externo; aun así, toda ruta que viene de
CLI o de un archivo de config se valida aquí antes de abrirse:

  - La ruta se resuelve (sin symlinks ni "..") y debe quedar dentro
    de la raíz del repo o del directorio temporal del sistema
    (los flujos de historial usan /tmp legítimamente).
  - Cualquier otra ruta (/etc, home, otro repo) se rechaza con
    ValueError antes de tocar el disco.
  - Los comandos subprocess solo pueden ser el intérprete de Python
    actual ejecutando un script de scripts/ del repo, sin shell.
  - El número de semana del config debe ser un entero positivo:
    se usa para construir rutas data/semana-N.
"""

import os
import re
import sys
import tempfile

RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Atributos de argparse que son rutas de archivo/directorio en los
# scripts del pipeline. El resto de argumentos (fechas, flags,
# nombres de semana) no se toca aquí. Ojo: "hoy" no va en la
# lista porque en cambiar_semana.py es una fecha, no una ruta;
# en calcular_movimientos.py se valida aparte.
ARGUMENTOS_RUTA = (
    "ayer", "config", "css_out", "ev", "ev_pre", "fragment_out",
    "html", "live_log_dir", "log", "mapas", "movimientos",
    "out", "out_dir", "partido", "raw_dir", "root", "salida",
    "tabla", "tabla_pre", "teams_last5", "tendencias",
    "verificados", "vivo",
)

_PATRON_SEMANA = re.compile(r"^semana-(\d+)(-entresemana)?$")


def _dentro_de(ruta, base):
    return ruta == base or ruta.startswith(base + os.sep)


def ruta_segura(ruta):
    """Resuelve `ruta` y exige que quede en el repo o en /tmp.

    Devuelve la ruta absoluta resuelta como str. Lanza ValueError
    si la ruta escapa de las bases permitidas.
    """
    if ruta is None:
        return None
    resuelta = os.path.realpath(os.path.abspath(os.fspath(ruta)))
    bases = (os.path.realpath(RAIZ_REPO),
             os.path.realpath(tempfile.gettempdir()))
    if not any(_dentro_de(resuelta, base) for base in bases):
        raise ValueError(
            f"ruta fuera del repo y de /tmp, rechazada: {ruta!r}")
    return resuelta


def validar_rutas_args(args):
    """Valida in situ los argumentos CLI que son rutas.

    Cada atributo conocido presente en `args` se reemplaza por su
    ruta absoluta validada (str o lista de str). Los None se dejan.
    """
    for nombre in ARGUMENTOS_RUTA:
        valor = getattr(args, nombre, None)
        if valor is None:
            continue
        if isinstance(valor, (list, tuple)):
            setattr(args, nombre, [ruta_segura(v) for v in valor])
        else:
            setattr(args, nombre, ruta_segura(valor))
    return args


def semana_valida(valor):
    """Semana del config: entero positivo o 'N-entresemana'.

    Se usa para construir rutas data/semana-N; un valor como
    "../../etc" en el config no debe llegar a una ruta. Devuelve
    el valor normalizado como str ('5' o '5-entresemana'), que es
    como se interpola en las rutas.
    """
    if isinstance(valor, bool):
        raise ValueError(f"semana inválida en config: {valor!r}")
    texto = str(valor).strip()
    if not re.fullmatch(r"[1-9]\d*(-entresemana)?", texto):
        raise ValueError(f"semana inválida en config: {valor!r}")
    return texto


def nombre_semana_valido(nombre):
    """Nombre de carpeta de semana: 'semana-N' o 'semana-N-entresemana'."""
    if not isinstance(nombre, str) or not _PATRON_SEMANA.match(nombre):
        raise ValueError(f"nombre de semana inválido: {nombre!r}")
    return nombre


def comando_seguro(cmd):
    """Valida un comando subprocess del pipeline.

    Solo se permite: [python, scripts/<script>.py, args...] con el
    script dentro del repo. Sin shell (subprocess.run con lista).
    Devuelve el comando con la ruta del script ya validada.
    """
    if not cmd or len(cmd) < 2:
        raise ValueError(f"comando inválido: {cmd!r}")
    interprete = os.path.realpath(os.fspath(cmd[0]))
    if interprete != os.path.realpath(sys.executable):
        raise ValueError(f"intérprete no permitido: {cmd[0]!r}")
    script = ruta_segura(cmd[1])
    dir_scripts = os.path.join(os.path.realpath(RAIZ_REPO), "scripts")
    if not _dentro_de(script, dir_scripts) or not script.endswith(".py"):
        raise ValueError(f"script fuera de scripts/: {cmd[1]!r}")
    return [cmd[0], script] + [str(a) for a in cmd[2:]]
