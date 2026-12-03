# Disparador externo (Muse) — Football AI Agenda

## El problema
El programador de GitHub (schedule) casi no dispara las corridas programadas: en la semana del 25 nov al 3 dic 2026, vivo (cada 5 min) disparó ~1.2% de sus huecos, mapas (cada 15 min) ~3% y Poisson (cada hora) ~19%. Los workflows estaban activos, con cron válidos y sin nada que los bloqueara; es GitHub el que salta los huecos cuando va cargado, y mientras más frecuente el horario, peor. El 3 dic las alineaciones no se actualizaron porque mapas/vivo no corrieron desde las 12:44 CST.

## La solución
Un disparador externo: un hook de Muse revisa cada 15 minutos si hace falta correr algo y le ordena a GitHub que corra el workflow (workflow_dispatch) con un token fino. Los workflows no cambian; solo cambia quién les da la orden.

## Cómo funciona
- Hook `agenda-external-trigger`, cada 15 minutos (900 s), habilitado.
- El detector solo usa datos públicos (`data/mapas.json` del repo) y despierta solo cuando se cumplen las tres: estamos en ventana de partido (lun-jue 17:00-23:55 UTC, vie-dom 12:00-23:55 UTC, noches 00:00-04:55 UTC), hay un partido que empieza en 2 h o menos o empezó hace 3 h o menos, y `mapas.json` tiene más de 15 minutos de viejo.
- Al despertar: dispara el workflow "Marcador en vivo (cache)" (`actualizar-vivo.yml`), que refresca marcador, alineaciones y estadísticas. Dispara Poisson (`actualizar-poisson.yml`) como máximo una vez por hora, solo entre las 06:00 y las 22:00 UTC.
- Silencioso: no avisa en cada corrida; solo se reporta si algo falla y la página se queda vieja.

## Credencial
- Token fino de GitHub "Muse disparador agenda" (luisraga12), solo para el repo luisraga12/football-ai-agenda, permiso Actions en lectura y escritura. Vence el 3 de diciembre de 2027. El valor vive solo en la caja segura de Muse (conector custom.github); nunca va en el repo, ni en el chat, ni en el buzón.
- Renovación: crear un PAT fino nuevo con el mismo nombre y alcance, y reconectarlo en Muse.
- Revocación: GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens → "Muse disparador agenda" → Delete. Al revocarlo, el disparador deja de funcionar y vuelven a mandar solo los horarios de GitHub.

## Respaldo
Los horarios (`schedule`) de los workflows de GitHub se quedan como están: si GitHub dispara uno por su cuenta, no pasa nada; el disparador externo es el que manda.

## Recrearlo
1. Crear el token fino como se describe arriba.
2. Guardarlo en Muse (conector custom.github).
3. Crear el hook con su detector (`~/hooks/scripts/agenda-external-trigger.sh`) y habilitarlo.
4. Probar: un dispatch manual de `actualizar-vivo.yml` y verificar que arranque la corrida y que `vivo.json`/`mapas.json` se refresquen.

## Historial
- 3 dic 2026: creado y probado (dispatch de vivo, corrida 47228889524, éxito; Tottenham–Fulham con alineación oficial). La tarea A1 del plan de terminación (medir el programador de GitHub) queda sin efecto.
