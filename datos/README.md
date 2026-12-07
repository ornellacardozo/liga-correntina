# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Implementado: tabla de posiciones

`posiciones(base)` (en `liga.py`, consulta `sql/consulta_posiciones.sql`) devuelve la tabla
ordenada por puntos (3 victoria, 1 empate), y en caso de empate por diferencia de gol y después
goles a favor. Los partidos sin jugar (fecha 3) no cuentan. Ver spec en
`specs/tabla-posiciones/spec.md`.

Probar a mano: `python liga.py` (la tabla se imprime después de los goles por fecha).
