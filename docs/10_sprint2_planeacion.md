# 10. Planeación del Sprint 2 (11 – 23 nov 2026)
> Evidencia 2 · Ejercicio 2 · Temas 4, 7, 13 y 14
> SM facilita · PO presenta · desarrollador se compromete

## 10.1 Cierre del Sprint 1 en números

| Dato | Valor |
| :--- | :--- |
| Puntos comprometidos en el Sprint 1 | 21 |
| Puntos entregados (mi velocidad real) | 21 |

**Historias que no terminé y pasan al Sprint 2:**

| Historia | Puntos | Por qué no terminó |
| :--- | :---: | :--- |
| *Ninguna* | 0 | Todas las historias comprometidas en el Sprint 1 (`#1` a `#8`, 21 pts) se completaron y liberaron al 100 %. |

## 10.2 Carga máxima actualizada

- Las dos últimas velocidades de referencia de mi variante: `19` y `23` puntos.
- Mi velocidad real del Sprint 1: `21` puntos.
- **Operación:** `( 19 + 23 + 21 ) ÷ 3 = 21 ; 21 ÷ 2 = 10.5`
- **Carga máxima en la Evidencia 1:** `7 puntos` (regla de 1/3) · **Ahora:** `10.5 puntos` (usando la regla de velocidad promedio ÷ 2).
- **¿Qué cambia?** Al incorporar mi velocidad real del Sprint 1 (`21` puntos, igual al promedio histórico), se confirma la capacidad estable del equipo y se amplía el margen de tamaño máximo permitido por historia, aunque sigo manteniendo historias pequeñas (de 2 a 3 puntos) para conservar un flujo rápido en el tablero Kanban.

## 10.3 Objetivo y compromiso

**Objetivo del sprint:**
Adaptar el motor de tarifas al nuevo esquema nocturno solicitado por Rubén (`R1` actualizada), incorporar las reglas de límite de tiempo y capacidad (`R3`) junto con la robustez de validación (`RNF-02`), y liberar la versión 1.0 de Sala Común.

| Historia | Tipo (cambio, R3, RNF, pendiente del Sprint 1, otra) | Puntos | Horas de sus tareas |
| :--- | :--- | :---: | :---: |
| `#20` (`HU-16`: Tarifa nocturna $50 y hora más barata gratis) | Cambio | 3 | 6 h |
| `#9` (`HU-09`: Límite máximo 4 horas seguidas por persona/día) | R3 | 3 | 5 h |
| `#10` (`HU-10`: Validar cupo máximo de 6 personas por sala) | R3 | 2 | 4 h |
| `#18` (`RNF-02`: Robustez ante entradas inválidas en dominio) | RNF | 2 | 4 h |
| `#11` (`HU-11`: Listado diario de reservas y reembolsos) | Otra (Backlog) | 3 | 5 h |
| **Total** | — | **13** | **24 h** |

> Las tareas con sus horas van como lista dentro de cada issue: `- [ ] Pruebas de aceptación del cambio (3 h)`.

## 10.4 Capacidad (como la pestaña *Capacity* de TFS)

| Actividad | Horas por día | Días hábiles | Días libres | Capacidad (h) | Trabajo asignado (h) | ¿Verde o rojo? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Desarrollo | 2.0 | 9 | 1 | 16.0 | 14.0 | 🟢 Verde |
| Pruebas | 1.0 | 9 | 1 | 8.0 | 7.0 | 🟢 Verde |
| Documentación | 0.5 | 9 | 1 | 4.0 | 3.0 | 🟢 Verde |
| **Total** | **3.5** | **9** | **1** | **28.0** | **24.0** | **🟢 Verde** |

**Mis días libres y por qué:**
Tomé **1 día libre** (el viernes 20 de noviembre) dedicado a la entrega final y exámenes de otras materias de la universidad, dejando **8 días efectivos** de trabajo dentro de los 9 días hábiles del Sprint 2.

**Si quedó algo en rojo, qué negocié como PO:**
Ninguna actividad quedó en rojo (24.0 h asignadas frente a 28.0 h de capacidad disponible). Para mantener ese margen saludable y no saturar pruebas ni documentación, negocié como PO dejar fuera del Sprint 2 las historias `Could` (`HU-12`, `HU-13`) y las épicas (`EPICA-01`, `EPICA-02`).

## 10.5 La retrospectiva del Sprint 1, aplicada

| Acción de la retrospectiva del Sprint 1 | Qué hice en este sprint | Dónde se ve (enlace) |
| :--- | :--- | :--- |
| 1. Checklist previo de valores límite y entradas inválidas antes de codificar R3. | Documenté los valores límite exactos (8:00, 19:00, 20:00, 23:00, 4 horas y 6 personas) en los criterios de aceptación de `#20`, `#9` y `#10` y en los `.feature` antes de tocar `reglas.py`. | [features/tarifa_reserva.feature](../features/tarifa_reserva.feature) y [docs/09_cambio_del_cliente.md](09_cambio_del_cliente.md) |
| 2. Ejecutar `git pull --rebase` al abrir sesión y `pytest` antes de cada `git push`. | Sincronicé la rama `main` antes de copiar los archivos de Evidencia 2 y ejecuté `pytest` en cada ciclo ROJO/VERDE antes de subir commits. | [Historial de commits](https://github.com/RommRey/apartalo-sala-comun/commits/main) |

## 10.6 Pronóstico (Figura 7 del Tema 14)

Velocidad con la que pronostico: **13 puntos por sprint** (velocidad comprometida realista para el Sprint 2 con 1 desarrollador y 8 días efectivos).

* **Historias restantes en el Backlog después del Sprint 2:**
  * `#12` (`HU-12`: Validar vigencia de credencial) — `3 pts`
  * `#13` (`HU-13`: Recordatorio 2 h antes) — `3 pts`
  * `#15` (`HU-15`: Folio de resello semestral) — `2 pts`
  * `EPICA-01` (Puertas con QR, dividida en 3 historias de 5, 4 y 4 pts) — `13 pts`
  * `EPICA-02` (Chat interno, dividida en 3 historias de 5, 4 y 4 pts) — `13 pts`
  * **Total restante:** **34 puntos**.

| Sprint | Historias (en orden de prioridad) | Puntos |
| :--- | :--- | :---: |
| Sprint 3 | `#12` (3), `#13` (3), `#15` (2), `EPICA-01.1` Generar QR de reserva (5) | 13 |
| Sprint 4 | `EPICA-01.2` Validar QR en horario vigente (4), `EPICA-01.3` Bitácora de accesos QR (4), `EPICA-02.1` Sala de chat por reserva (5) | 13 |
| Sprint 5 | `EPICA-02.2` Notificaciones de mensajes nuevos (4), `EPICA-02.3` Moderación y cierre de chat al terminar reserva (4) | 8 |

**Sprints que faltan para vaciar el backlog:** **3 sprints adicionales** (Sprint 3, Sprint 4 y Sprint 5).
