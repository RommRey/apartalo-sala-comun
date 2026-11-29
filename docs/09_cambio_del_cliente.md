# 9. El cliente cambió de opinión
> Evidencia 2 · Ejercicio 1 · Temas 5, 6 y 7 · PO

**El aviso de mi cliente (cópialo tal cual):**
> Rubén: *"En la noche las salas están vacías. Bájale el precio a esas horas."* — Las horas que empiezan a las 20:00 o después cuestan $50 (las demás, $70). Las salas abren de 8:00 a 23:00. Si se reservan 4 horas o más, la hora gratis es la más barata. El descuento de estudiante se aplica al final, igual que antes.

**Regla que cambia:** R1 (Total de la reserva)

## 9.1 La historia del cambio

- Issue nuevo: #20 (`HU-16: Aplicar tarifa nocturna de $50 MXN desde las 20:00 y hora gratis sobre la más barata`)
- Historia original: #2 (`HU-02`), #3 (`HU-03`) y #4 (`HU-04`)

## 9.2 Análisis de impacto

| Elemento (historia, `.feature`, prueba, función, documento) | ¿Cambia, se queda igual o hay que revisarlo? | Por qué |
| :--- | :--- | :--- |
| Historias `HU-02`, `HU-03`, `HU-04` (`#2`, `#3`, `#4`) | Se quedan igual | No se borran; quedan como registro histórico del alcance inicial del Sprint 1. |
| Historias `HU-05`, `HU-06`, `HU-07` (R2 cancelación) | Se quedan igual | El reembolso depende porcentualmente del monto pagado, no de la tarifa por hora. |
| Archivo `features/tarifa_reserva.feature` | **Cambia** | Se agrega la columna `hora_inicio` y los casos límite del horario (8:00–23:00) y tarifa nocturna (20:00). |
| Archivo `features/cancelacion.feature` | Se queda igual | Las ventanas de anticipación (6 h y 1 h) no cambiaron. |
| Pruebas `tests/unitarias/test_reglas_r1.py` y `test_aceptacion_escenarios.py` | **Cambia** | Deben actualizarse para enviar `hora_inicio` y validar tarifas nocturnas y fuera de horario. |
| Pruebas `tests/unitarias/test_reglas_r2.py` | Se queda igual | La lógica de R2 permanece intacta. |
| Función `calcular_total_reserva()` en `src/apartalo/reglas.py` | **Cambia** | Debe aceptar `hora_inicio`, validar rango 8:00–23:00, cobrar $50 desde las 20:00 y descontar la hora más barata en 4+ horas. |
| Función `calcular_reembolso()` en `src/apartalo/reglas.py` | Se queda igual | Mantiene su firma y comportamiento. |
| Documentos `docs/02_backlog.md` y `docs/04_refinamiento.md` | Se quedan igual | Documentan el Sprint 1; la evolución se registra en `docs/09_cambio_del_cliente.md`. |

## 9.3 Refinamiento

- **Prioridad (MoSCoW):** Must
- **Puntos:** 3
- **¿Cabe en mi carga máxima actualizada?** Sí (3 puntos <= 10.5 puntos de carga máxima; ver `10_sprint2_planeacion.md`).
- **Si la dividí:** No hizo falta dividirla porque cabe cómodamente en el sprint.

## 9.4 Escenarios actualizados

Archivo modificado: `features/tarifa_reserva.feature`

Valores límite nuevos que agregué:
- `hora_inicio = 8` (apertura exacta a las 8:00 a $70.00).
- `hora_inicio = 19` (última hora diurna a $70.00 antes del cambio nocturno).
- `hora_inicio = 20` (inicio exacto de tarifa nocturna a $50.00).
- `hora_inicio = 18` con `4` horas (cierre a las 22:00 dentro del límite de 23:00, mezclando horas de $70 y $50 para comprobar que la hora gratis se descuenta sobre la más barata de $50).
- `hora_inicio = 19` con `4` horas (cierre exacto a las 23:00 con descuento estudiantil aplicado al final).

## 9.5 Tabla FIT: antes y después

> Llena la última columna con tu **predicción** antes de tocar el código. En el Ejercicio 3 agrega la columna "Resultado real".

| `hora_inicio` | `horas` (y estudiante) | Esperado antes del aviso ($) | Esperado ahora ($) | ¿Mi código actual pasaría? (predicción) | Resultado real |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `8` | `1` (no) | `70.00` | `70.00` | ✅ | *(Pendiente Ej. 3)* |
| `19` | `1` (no) | `70.00` | `70.00` | ✅ | *(Pendiente Ej. 3)* |
| `20` | `1` (no) | `70.00` | `50.00` | ❌ | *(Pendiente Ej. 3)* |
| `20` | `3` (no) | `210.00` | `150.00` | ❌ | *(Pendiente Ej. 3)* |
| `18` | `4` (no) | `210.00` | `1102.00` | ❌ | *(Pendiente Ej. 3)* |
| `18` | `4` (si) | `126.00` | `114.00` | ❌ | *(Pendiente Ej. 3)* |
| `19` | `4` (si) | `126.00` | `102.00` | ❌ | *(Pendiente Ej. 3)* |

## 9.6 Reflexión: ¿por qué en cascada sería caro?
En cascada, los requisitos y reglas tarifarias se firman y congelan al inicio del proyecto; modificar el esquema de precios por horario a mitad de camino obligaría a reabrir la fase de análisis, rehacer diseños aprobados y retrabajar código sin red de pruebas automatizadas, disparando costos y retrasos. En cambio, en ágil aplicamos el valor **"Respuesta ante el cambio sobre seguir un plan"**: incorporamos el ajuste como una historia priorizada (`#20`) en el Sprint 2 y validamos el cambio con `pytest` sin romper lo ya entregado.
