# Revisión: Tabla de posiciones

- **HU-1** (ver tabla ordenada): cumplida. E2E: `test_hu1_el_script_muestra_la_tabla_de_posiciones` (test_e2e.py:18).
- **CA-1** (ganador primero, 3 pts): cumplido — `test_ca1_...` (test_liga.py:8), verificado a mano contra `partidos.csv`.
- **CA-2** (dos empates = 2 pts): cumplido — `test_ca2_...` (test_liga.py:14).
- **CA-3** (fecha 3 sin jugar no cuenta): cumplido — `test_ca3_...` (test_liga.py:20).
- **CA-4** (desempate DG y luego GF): cumplido — `test_ca4_...` (test_liga.py:26); los datos reales (camba-cua DG1/GF4 vs mandiyu DG1/GF2) sí fuerzan el desempate por GF, no es un test vacío.
- **T3** marcada antes del E2E: orden correcto — commit `f5719ca` (rojo+verde) y luego `06c2ff9` (E2E+cierre); T3 es solo-humana y no deja rastro de commit propio, pero la secuencia de tasks.md y commits es consistente.
- **tasks.md**: T1–T5 todas marcadas y coinciden con lo hecho (consulta SQL, función, tests, E2E, README, spec en "implementada").
- **Casos borde sin test**: triple empate exacto en Pts+DG+GF (orden indefinido) no está cubierto, aunque no es requerido explícitamente por la spec.
- **Código solo para pasar tests**: no detectado; `consulta_posiciones.sql` es genérica, no hardcodea nombres de equipos.
- **Fuera de alcance**: ninguno; cambios limitados a `liga.py`, `sql/consulta_posiciones.sql`, tests, README y specs del módulo `datos`.
