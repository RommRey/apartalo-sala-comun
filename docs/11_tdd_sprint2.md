# 11. TDD del Sprint 2
> Evidencia 2 · Ejercicio 3 · Temas 8 y 9 · desarrollador

## 11.1 Una regresión de verdad

**Commit ROJO** (pruebas con la regla nueva): [0d6d70e](https://github.com/RommRey/apartalo-sala-comun/commit/0d6d70e69b4f7bbd34f2feb39c7dc85d0c98b51c)
**Commit VERDE** (código corregido): [6ecfbca](https://github.com/RommRey/apartalo-sala-comun/commit/6ecfbcaf25a32a108ae0426cd265351e562e920a)

Salida de pytest en ROJO:

```text
FAILED tests/aceptacion/test_aceptacion_escenarios.py::test_escenario_tarifa_reserva[20-1-no-50.0] - TypeError: calcular_total_reserva() got an unexpected keyword argument 'hora_inicio'
FAILED tests/aceptacion/test_aceptacion_escenarios.py::test_escenario_tarifa_reserva[20-3-no-150.0] - TypeError
FAILED tests/aceptacion/test_aceptacion_escenarios.py::test_escenario_tarifa_reserva[18-4-no-190.0] - TypeError
FAILED tests/aceptacion/test_aceptacion_escenarios.py::test_escenario_tarifa_reserva[18-4-si-114.0] - TypeError
FAILED tests/aceptacion/test_aceptacion_escenarios.py::test_escenario_tarifa_reserva[19-4-si-102.0] - TypeError
```

- **¿Cuántas pruebas fallaron y cuáles?** Fallaron todas las pruebas actualizadas de R1 (`test_reglas_r1.py` y los 7 casos parametrizados de `test_escenario_tarifa_reserva`), mientras que R2 y regresión siguieron en verde.
- **¿Acerté en mi predicción de la tabla FIT?** Sí: los casos nocturnos y mixtos (20:00, 18:00 y 19:00 por 4 h) fallaron con el código anterior.
- **¿El defecto estaba en la prueba o en el código?** Ninguno tenía un error accidental: el código estaba desactualizado frente al cambio aprobado por el cliente el 9 de noviembre.
- **¿Qué pasaría si "arreglara" la prueba sin hablar con el PO?** Alteraría unilateralmente las reglas de negocio, cobrando tarifas erróneas sin autorización del cliente.

## 11.2 R3 con TDD

Función: `reglas.validar_reserva_r3()`

| Ciclo | Commit ROJO | Commit VERDE | Commit REFACTOR (si hubo) |
| :---: | :--- | :--- | :--- |
| 1 | [b23b84f](https://github.com/RommRey/apartalo-sala-comun/commit/b23b84f27954d23d27b416abc10c0c46deff812b) | [bd3fb97](https://github.com/RommRey/apartalo-sala-comun/commit/bd3fb9774a255b665329ce9c72d1aabe7591045c) | — |
| 2 | [86bd5d6](https://github.com/RommRey/apartalo-sala-comun/commit/86bd5d621d5015260b85d65d3a3d31b08fca840d) | [e28e67b](https://github.com/RommRey/apartalo-sala-comun/commit/e28e67b9847aa5bf662c9fd38afb1f72349c4e7c) | — |

Decisiones de PO sobre dudas de R3:
- Como PO decidí que el límite de **4 horas por persona al día** es acumulativo en la misma fecha (`horas_previas_hoy + horas_solicitadas <= 4`) y que el cupo de **6 personas por sala** incluye al titular (`1 <= personas <= 6`).

## 11.3 R3 de escenario a prueba

- `.feature`: `features/limite_r3.feature`
- Prueba de aceptación: `tests/aceptacion/test_aceptacion_escenarios.py` (`test_escenario_limites_r3`)

## 11.4 Un requisito no funcional más

- **Restricción:** `#18` (`RNF-02`: Robustez ante entradas inválidas)
- **Por qué esta y no otra:** En el Sprint 1 quedó pospuesta; con los nuevos parámetros de horario (8:00–23:00), horas previas y personas es indispensable validar que el 100 % de entradas fuera de dominio lancen `ValueError`.
- **Prueba:** `tests/rnf/test_rnf_robustez.py`
- **Cómo quedó mi DoD:** Ahora exige cumplir `RNF-01` (desempeño < 1.0 s) y `RNF-02` (validación estricta de dominio con `ValueError`).

## 11.5 Cobertura de R3

- **Caminos** (cada `return` y cada `raise`):
  1. `raise ValueError(...)` si `horas_solicitadas < 1`, `horas_previas_hoy < 0` o `personas < 1`.
  2. `return False` si `(horas_previas_hoy + horas_solicitadas) > 4`.
  3. `return False` si `personas > 6`.
  4. `return True` si cumple horas diarias y cupo máximo.
- **Caminos que recorren mis pruebas:** 4 de 4 caminos.
- **Cobertura:** **100 %** de cobertura de caminos.
- **Resultado final de `pytest`:** `38 passed`
