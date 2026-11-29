# 12. El burndown y las herramientas
> Evidencia 2 · Ejercicio 4 · Temas 12, 13 y 14

## Parte A — El burndown del Sprint 2 · SM

Archivo: `burndown_sprint2.xlsx` (commits diarios: 5 commits registrados en el historial)

![Burndown del Sprint 2](img/burndown_sprint2.png)

- **Perfil de Layton al que se parece:** **On track / Smooth burn** (quemado constante cercano a la línea ideal con una breve meseta intermedia).
- **Justificación con días concretos:** Arrancamos con **24 horas** estimadas. Entre el **Día 1 (23 h)** y el **Día 6 (7 h)** el trabajo descendió de forma constante al completar el cambio de R1 (`#20`), las validaciones de R3 (`#9`, `#10`) y las pruebas de robustez (`#18`). En el **Día 7 (viernes 20 de noviembre)** se observa una meseta plana en **7 h** porque fue mi día libre planeado por exámenes universitarios, retomando el ritmo en el **Día 8 (2 h)** y cerrando en **0 h** el **Día 9 (lunes 23 de noviembre)**.
- **Decisión del PO sobre el alcance (si aplica):** No fue necesario recortar alcance durante el sprint porque el colchón de capacidad (28 h disponibles vs. 24 h asignadas) absorbió el día libre sin poner en riesgo la entrega.
- **Impedimento y qué hizo el SM:** En el Día 4 surgieron dudas sobre la combinación de horas diurnas ($70) y nocturnas ($50) dentro de un bloque de 4 horas con hora gratis; el SM facilitó una validación inmediata contra el aviso de Rubén, confirmando que la hora gratis se descuenta siempre sobre la de menor tarifa ($50).

## Parte B — Mi proyecto en otras herramientas

### Tabla de equivalencias

| Concepto | En mi GitHub Project | En TFS (Azure DevOps) | En HP Agile Manager |
| :--- | :--- | :--- | :--- |
| Product backlog | Vista de tabla `Backlog` con issues ordenados | `Product Backlog` (Work Items) | `Product Backlog` (Backlog Management) |
| Historia de usuario | Issue con plantilla `Historia de usuario` y etiqueta `historia` | `Product Backlog Item` (PBI) / `User Story` | `User Story` |
| Tarea | Lista de tareas con horas dentro del issue (`- [ ] ...`) | `Task` (hija de un PBI) | `Task` (desglose dentro de la historia) |
| Sprint / iteración | Campo personalizado de iteración `Sprint 1` / `Sprint 2` | `Iteration` (`Iteration Path`) | `Sprint` (dentro de un Release) |
| Release (versión) | `Tags` / `Releases` de GitHub (`v0.1`, `v1.0`) | `Release` / `Delivery Plan` | `Release` |
| Capacidad del equipo | No existe nativo (se llevó en tabla Markdown y Excel) | Pestaña `Capacity` por miembro y actividad | `Sprint Capacity` / `Team Capacity` |
| Tablero de tareas | Vista `Board` con columnas y límites WIP | `Taskboard` / `Kanban Board` | `Storyboard` (tablero ágil) |
| Burndown | No existe en plan gratuito (se llevó en `burndown_sprint2.xlsx`) | `Sprint Burndown Chart` automático | `Sprint Burndown` gráfico integrado |
| Velocidad esperada | Calculada manualmente en documentación (`10_sprint2_planeacion.md`) | `Velocity Chart` histórico | `Velocity` por sprint/release |
| Tablero de indicadores (*dashboard*) | `Insights` (básico) + script SQLite (`cargar_tablero.py`) | `Dashboards` configurables con widgets | `Dashboard` con widgets de métricas |

Lo que no existe en alguna herramienta y cómo lo resolví:
- En **GitHub Projects** (versión gratuita) no existen la pestaña nativa de **Capacidad por actividad** ni el **Burndown Chart** automático por horas de tareas; lo resolví llevando la tabla de capacidad en `docs/10_sprint2_planeacion.md`, el seguimiento diario en `burndown_sprint2.xlsx` y las métricas de velocidad/ciclo mediante exportación `.tsv` y consultas SQLite.

### Matriz de decisión para Apártalo

| Criterio | Peso | Excel | Jira Cloud | Azure DevOps Services | GitHub Projects |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Propósito (funciones de Scrum) | 25 | 2 | 5 | 5 | 4 |
| Políticas y seguridad | 20 | 2 | 5 | 5 | 4 |
| Equipos distribuidos | 15 | 2 | 5 | 5 | 5 |
| Costo y licencias | 20 | 4 | 3 | 3 | 5 |
| Soporte e integración | 10 | 1 | 4 | 4 | 5 |
| Curva de aprendizaje | 10 | 5 | 3 | 3 | 5 |
| **Puntaje ponderado** | **100** | **2.45** | **4.30** | **4.30** | **4.55** |

Operación de la opción ganadora (**GitHub Projects**):
$$\frac{(25 \times 4) + (20 \times 4) + (15 \times 5) + (20 \times 5) + (10 \times 5) + (10 \times 5)}{100} = \frac{100 + 80 + 75 + 100 + 50 + 50}{100} = \mathbf{4.55}$$

**Frase para el director:** Recomiendo adoptar **GitHub Projects** porque obtiene el mayor puntaje ponderado (**4.55**), se integra nativamente con el repositorio donde ya vive nuestro código sin costo de licencias para una startup y permite controlar permisos para proteger los datos de los pacientes del Consultorio Sonrisa.

**Riesgo:** Al carecer de reportes avanzados nativos de capacidad y burndown en su nivel gratuito, conforme Apártalo escale a múltiples equipos requerirá disciplina estricta con plantillas y métricas externas o migrar a Jira/Azure DevOps.
