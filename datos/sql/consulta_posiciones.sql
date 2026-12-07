SELECT equipo, COUNT(*) AS pj,
       SUM(CASE WHEN gf > gc THEN 1 ELSE 0 END) AS pg,
       SUM(CASE WHEN gf = gc THEN 1 ELSE 0 END) AS pe,
       SUM(CASE WHEN gf < gc THEN 1 ELSE 0 END) AS pp,
       SUM(gf) AS goles_favor, SUM(gc) AS goles_contra,
       SUM(gf - gc) AS dg,
       SUM(CASE WHEN gf > gc THEN 3 WHEN gf = gc THEN 1 ELSE 0 END) AS pts
FROM (
    SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc FROM partidos WHERE goles_local IS NOT NULL
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc FROM partidos WHERE goles_local IS NOT NULL
) AS resultados
GROUP BY equipo
ORDER BY pts DESC, dg DESC, goles_favor DESC;
