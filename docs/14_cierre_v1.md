# 14. Cierre de la versión 1.0
> Evidencia 2 · Ejercicio 6 · Temas 4 y 11

## Parte A — Métricas: Sprint 1 contra Sprint 2

Fecha de la segunda fotografía (`metricas/tablero_s2.tsv`): **23 de noviembre de 2026**

| Consulta | Resultado |
| :--- | :--- |
| a) Comprometidos y entregados de cada sprint | Sprint 1: **21 comprometidos / 21 entregados** · Sprint 2: **13 comprometidos / 13 entregados** |
| b) Velocidad del periodo de cada sprint y del periodo completo | Sprint 1: **1.00** · Sprint 2: **1.00** · Periodo completo: **1.00 (100 %)** |
| c) Tiempo de ciclo promedio de cada sprint | Sprint 1: **1.50 días** · Sprint 2: **2.20 días** |
| d) Historias que pasaron del Sprint 1 al Sprint 2 | **Ninguna (0 filas)** — todas las historias del Sprint 1 se liberaron a tiempo |
| e) Puntos que quedan y sprints que faltan | **36 puntos restantes** en backlog → **2.77 sprints (~3 sprints)** con velocidad de 13 pts/sprint |

**Interpretación:**
- **¿Mejoré del Sprint 1 al Sprint 2?** Sí en estabilidad de planificación y calidad técnica: mantuve el **100 % de cumplimiento** (velocidad del periodo = 1.00), absorbí un cambio mayor del cliente en R1 más dos reglas nuevas (R3 y RNF-02) respetando un día libre por exámenes, y aumenté la suite automatizada de 20 a **38 pruebas en verde**. El tiempo de ciclo promedio subió ligeramente (de 1.50 a 2.20 días) debido al día libre intermedio y a que las historias incluyeron análisis de impacto y pruebas de regresión.
- **¿El pronóstico del Ejercicio 2 se parece al de la consulta e)? ¿Por qué?** Sí, coinciden prácticamente en **3 sprints adicionales**: en el Ejercicio 2 pronosticamos 34 puntos restantes (3 sprints a razón de 13 pts/sprint), y en la consulta `e)` resultaron 36 puntos (2.77 → **3 sprints**) al incorporarse la nueva historia `HU-17` (2 pts) surgida en la revisión del Sprint 2.

## Parte B — Revisión del Sprint 2 · PO

| Historia | ¿Cumple sus criterios? | ¿Aceptada? | Evidencia |
| :--- | :---: | :---: | :--- |
| `#20` (`HU-16`: Tarifa nocturna $50 y hora más barata gratis) | Sí | ✅ Aceptada | `src/apartalo/reglas.py`, `features/tarifa_reserva.feature` y `pytest` (`38 passed`) |
| `#9` (`HU-09`: Límite máximo 4 horas/día por persona) | Sí | ✅ Aceptada | `reglas.validar_reserva_r3()`, `features/limite_r3.feature` y commits TDD |
| `#10` (`HU-10`: Cupo máximo 6 personas por sala) | Sí | ✅ Aceptada | `reglas.validar_reserva_r3()`, `test_reglas_r3.py` y prueba de aceptación |
| `#18` (`RNF-02`: Robustez ante entradas inválidas) | Sí | ✅ Aceptada | `tests/rnf/test_rnf_robustez.py` (`9 casos` lanzando `ValueError`) |
| `#11` (`HU-11`: Listado diario de reservas y reembolsos) | Sí | ✅ Aceptada | Consultas y métricas consolidadas en `metricas/consultas_s2.sql` |

**Reacción de mi cliente → historia nueva para el Sprint 3:** `#21` (`HU-17: Mostrar etiqueta visual de Tarifa Nocturna ($50/h) en la selección de horarios`) — Rubén celebró que la tarifa nocturna de $50 desde las 20:00 y la hora gratis sobre la más barata funcionaran sin errores y pidió resaltar visualmente los horarios nocturnos para atraer más estudiantes por la noche.

## Parte C — Retrospectiva del Sprint 2 · SM

- **¿Funcionaron las acciones del Sprint 1?** **Sí, totalmente.** Escribir el checklist de valores límite antes de codificar evitó errores de frontera en el cambio horario (19:00 vs. 20:00 y cierre a las 23:00), y sincronizar con `git pull --rebase` + `pytest` mantuvo limpia la integración en `main`.
- **¿Qué salió bien?**
  - La red de pruebas automatizadas detectó de inmediato el impacto del cambio de R1 en modo `ROJO` antes de modificar el código productivo.
  - La planeación de capacidad por actividad (24 h asignadas frente a 28 h disponibles) permitió tomar 1 día libre sin comprometer la entrega.
- **¿Qué hay que mejorar?**
  - Verificar cuidadosamente las sustituciones masivas de texto en archivos de prueba (`sed`) para no alterar números similares.
  - Automatizar la generación de gráficas de burndown directamente desde el repositorio.
- **Acciones para un Sprint 3:**
  1. Ejecutar `pytest` inmediatamente después de cualquier edición masiva en archivos `.feature` o `.py` antes de preparar el commit.
  2. Mantener un margen mínimo de 10–15 % de capacidad libre en cada sprint para absorber cambios de última hora del cliente sin estrés.

## Parte D — La versión 1.0 · desarrollador

- `CHANGELOG.md` actualizado
- Tag: [`v1.0`](https://github.com/RommRey/apartalo-sala-comun/releases/tag/v1.0)
