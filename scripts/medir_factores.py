"""Mide si el estilo de juego y las estadisticas (ultimos 5 partidos)
predicen el resultado 1X2. Tarea 2 (jefe, 1 dic 2026).

Para cada partido terminado se calcula la media de cada factor en los
ultimos 5 partidos PREVIOS de cada equipo (sin fuga: solo partidos
anteriores en orden cronologico) y se predice que gana el equipo con la
media mayor. Se compara contra el resultado real (1X2) y contra la
referencia "siempre gana el local". Nada se cablea sin peso medido.

Fuentes: data/*/estadisticas.json (match-detail ESPN) y
data/*/raw/momios.json (marcador final, estado_partido == "post").
"""
import collections
import glob
import json

FACTORES = ["posesion", "tiros", "tiros_a_puerta", "corners",
            "faltas", "tarjetas_amarillas", "tarjetas_rojas",
            "tarjetas_totales"]
ORDEN = {"semana-2-entresemana": 0, "semana-2": 1,
         "semana-3-entresemana": 2, "semana-3": 3}


def cargar():
    archivos = []
    for ruta in sorted(glob.glob("data/*/estadisticas.json")):
        sem = ruta.split("/")[1]
        d = json.load(open(ruta))
        archivos.append((d.get("fecha_calculo", ""), ORDEN.get(sem, 9), sem, d))
    archivos.sort(key=lambda t: (t[0], t[1]))
    res = {}
    for ruta in glob.glob("data/*/raw/momios.json"):
        sem = ruta.split("/")[1]
        m = {}
        for p in json.load(open(ruta))["partidos"]:
            marc = p.get("marcador") or {}
            if p.get("estado_partido") == "post" and isinstance(marc.get("local"), (int, float)):
                m[(p["home"], p["away"])] = (marc["local"], marc["visita"])
        res[sem] = m
    return archivos, res


def main():
    archivos, res = cargar()
    hist = collections.defaultdict(list)
    st = {f: {"n": 0, "ac": 0, "n_dec": 0, "ac_dec": 0, "emp": 0} for f in FACTORES}
    base = {"n": 0, "loc": 0, "emp": 0, "vis": 0}
    sin_res = 0
    for _, _, sem, d in archivos:
        for p in d["partidos"]:
            loc, vis = p["local"], p["visita"]
            r = res.get(sem, {}).get((loc, vis))
            if r is None:
                sin_res += 1
                continue
            gl, ga = r
            base["n"] += 1
            base["loc" if gl > ga else "emp" if gl == ga else "vis"] += 1
            est = {e["clave"]: (e["local"], e["visita"]) for e in p.get("estadisticas", [])}
            if "tarjetas_amarillas" in est and "tarjetas_rojas" in est:
                est["tarjetas_totales"] = (est["tarjetas_amarillas"][0] + est["tarjetas_rojas"][0],
                                           est["tarjetas_amarillas"][1] + est["tarjetas_rojas"][1])
            for f in FACTORES:
                if f not in est:
                    continue
                hl = [h[f] for h in hist[loc][-5:] if f in h]
                hv = [h[f] for h in hist[vis][-5:] if f in h]
                if not hl or not hv:
                    continue
                ml, mv = sum(hl) / len(hl), sum(hv) / len(hv)
                if ml == mv:
                    st[f]["emp"] += 1
                    continue
                pred_loc = ml > mv
                st[f]["n"] += 1
                ok = (pred_loc and gl > ga) or (not pred_loc and ga > gl)
                if ok:
                    st[f]["ac"] += 1
                if gl != ga:
                    st[f]["n_dec"] += 1
                    if ok:
                        st[f]["ac_dec"] += 1
            hist[loc].append({k: v[0] for k, v in est.items()})
            hist[vis].append({k: v[1] for k, v in est.items()})
    n = base["n"]
    nloc = base["loc"]
    nemp = base["emp"]
    nvis = base["vis"]
    print(f"Partidos con resultado: {n} (sin resultado en momios: {sin_res})")
    print(f"Base 1X2: local {nloc} ({100*nloc/n:.1f}%), empate {nemp} ({100*nemp/n:.1f}%), visita {nvis} ({100*nvis/n:.1f}%)")
    print(f"Referencia siempre local: {100*nloc/n:.1f}%")
    for f in FACTORES:
        s = st[f]
        nn = s["n"]
        ac = s["ac"]
        nd = s["n_dec"]
        ad = s["ac_dec"]
        em = s["emp"]
        acc = 100 * ac / nn if nn else 0
        accd = 100 * ad / nd if nd else 0
        print(f"{f}: n={nn} ac={ac} acc={acc:.1f}% | decisivos n={nd} ac={ad} acc={accd:.1f}% | empates_media={em}")


if __name__ == "__main__":
    main()
