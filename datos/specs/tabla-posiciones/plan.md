# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `liga.py` (más `sql/consulta_posiciones.sql`, que no es código Python sino la consulta en su archivo propio, como ya existe para `goles_por_fecha`).

## Enfoque
- Nueva consulta `sql/consulta_posiciones.sql`: arma por partido jugado una fila por equipo (local y visitante) con goles a favor/en contra, agrega por equipo (PJ, PG, PE, PP, GF, GC, DG, Pts) y ordena por Pts, DG, GF descendente.
- Nueva función `posiciones(base)` en `liga.py` que solo llama a `consultar(base, "consulta_posiciones")`, igual patrón que `goles_por_fecha`.
- Se extiende el bloque `if __name__ == "__main__":` para imprimir también la tabla de posiciones.

## Estándares que aplican
- `sql/consulta_<nombre>.sql`, máximo 15 líneas, columnas explícitas, `AS`, `NULL` tratado explícitamente (del estándar actualizado de `datos/`).
- Una función Python por consulta, que solo llama a `consultar`.
- Type hints y docstring de una línea en la función nueva.

## Riesgos y casos borde
- Un equipo puede jugar como local o visitante: la consulta tiene que unir ambos casos antes de agregar.
- Empates entre más de dos equipos en puntos y diferencia de gol (desempate por goles a favor).
