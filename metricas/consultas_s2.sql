-- Evidencia 2 · Ejercicio 6 · Sprint 1 contra Sprint 2.

-- a) Puntos comprometidos y entregados de cada sprint, en una sola consulta
SELECT
  'Sprint 1' AS sprint,
  SUM(puntos) AS comprometidos,
  SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) AS entregados
FROM tablero
WHERE sprint = 'Sprint 1'
UNION ALL
SELECT
  'Sprint 2' AS sprint,
  SUM(puntos) AS comprometidos,
  SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) AS entregados
FROM tablero_s2
WHERE sprint = 'Sprint 2';

-- b) Velocidad del periodo de cada sprint y del periodo completo (entregados ÷ comprometidos)
SELECT
  'Sprint 1' AS periodo,
  ROUND(1.0 * SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) / NULLIF(SUM(puntos), 0), 2) AS velocidad_periodo
FROM tablero
WHERE sprint = 'Sprint 1'
UNION ALL
SELECT
  'Sprint 2' AS periodo,
  ROUND(1.0 * SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) / NULLIF(SUM(puntos), 0), 2) AS velocidad_periodo
FROM tablero_s2
WHERE sprint = 'Sprint 2'
UNION ALL
SELECT
  'Periodo completo' AS periodo,
  ROUND(
    1.0 * (
      (SELECT SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) FROM tablero WHERE sprint = 'Sprint 1') +
      (SELECT SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) FROM tablero_s2 WHERE sprint = 'Sprint 2')
    ) / (
      (SELECT SUM(puntos) FROM tablero WHERE sprint = 'Sprint 1') +
      (SELECT SUM(puntos) FROM tablero_s2 WHERE sprint = 'Sprint 2')
    ),
    2
  ) AS velocidad_periodo;

-- c) Tiempo de ciclo promedio (días de inicio a terminado) de cada sprint
SELECT
  'Sprint 1' AS sprint,
  ROUND(AVG(julianday(terminado) - julianday(inicio)), 2) AS ciclo_promedio_dias
FROM tablero
WHERE sprint = 'Sprint 1' AND estado = 'Liberación' AND inicio IS NOT NULL AND terminado IS NOT NULL
UNION ALL
SELECT
  'Sprint 2' AS sprint,
  ROUND(AVG(julianday(terminado) - julianday(inicio)), 2) AS ciclo_promedio_dias
FROM tablero_s2
WHERE sprint = 'Sprint 2' AND estado = 'Liberación' AND inicio IS NOT NULL AND terminado IS NOT NULL;

-- d) Historias que pasaron del Sprint 1 al Sprint 2
SELECT t1.titulo, t1.estado AS estado_s1, t2.estado AS estado_s2
FROM tablero t1
JOIN tablero_s2 t2 ON t1.titulo = t2.titulo
WHERE t1.sprint = 'Sprint 1' AND t1.estado <> 'Liberación';

-- e) Puntos que quedan sin liberar en el backlog y sprints que faltan con tu velocidad del Sprint 2
SELECT
  COALESCE(SUM(puntos), 0) AS puntos_restantes,
  ROUND(
    1.0 * COALESCE(SUM(puntos), 0) /
    NULLIF((SELECT SUM(puntos) FROM tablero_s2 WHERE sprint = 'Sprint 2' AND estado = 'Liberación'), 0),
    2
  ) AS sprints_faltantes
FROM tablero_s2
WHERE estado <> 'Liberación' OR estado IS NULL;
