# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
Se quiere ver la tabla de posiciones del torneo a partir de los partidos jugados.

## Decisiones
Lo que salió del grill-me.

- Puntaje: victoria 3 puntos, empate 1 punto cada uno, derrota 0.
- Columnas: equipo, PJ, PG, PE, PP, GF, GC, DG, Pts.
- Desempate: puntos, luego diferencia de gol, luego goles a favor.
- Partidos sin jugar (goles `NULL`) no cuentan en ninguna columna.
- La consulta devuelve una lista de tuplas ordenada; `liga.py` las imprime una por línea.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | hincha | ver la tabla de posiciones ordenada | saber qué equipo va primero |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos jugados con un equipo ganador en todos | se arma la tabla | ese equipo queda primero con 3 puntos por victoria |
| CA-2 | HU-1 | un equipo con dos empates | se arma la tabla | suma 2 puntos (1 por cada empate) |
| CA-3 | HU-1 | partidos sin jugar en la fecha 3 (goles `NULL`) | se arma la tabla | ningún equipo cuenta esos partidos en PJ ni en goles |
| CA-4 | HU-1 | varios equipos empatados en puntos | se arma la tabla | se ordenan por diferencia de gol y después por goles a favor |

## Fuera de alcance
- Mostrar la tabla en una interfaz gráfica o API.
- Desempate por enfrentamiento directo o fair play.
