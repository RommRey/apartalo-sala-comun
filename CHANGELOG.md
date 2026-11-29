# Registro de cambios

Todos los cambios importantes de este proyecto, por versión. La versión más reciente va arriba.

## [v1.0] - Sprint 2 (11 – 23 nov 2026)

### Agregado
- Validación de límites operativos de Sala Común (`R3` en `reglas.validar_reserva_r3()`): máximo **4 horas acumuladas por persona al día** y cupo máximo de **6 personas por sala**.
- Escenario BDD `features/limite_r3.feature` y pruebas de aceptación parametrizadas para `R3`.
- Prueba no funcional de robustez `tests/rnf/test_rnf_robustez.py` (`RNF-02`) verificando que el 100 % de las entradas fuera de dominio lancen `ValueError`.
- Seguimiento diario de burndown (`burndown_sprint2.xlsx`), análisis de escalamiento organizacional y comparación SQL entre Sprint 1 y Sprint 2.

### Cambiado
- **Regla R1 (`reglas.calcular_total_reserva()`):** Se incorpora horario de operación de **8:00 a 23:00**, tarifa nocturna de **$50.00 MXN** a partir de las **20:00** (manteniendo **$70.00 MXN** de 8:00 a 19:59) y promoción de **1 hora gratis sobre la tarifa más barata** del bloque al reservar 4 horas o más, aplicando el 40 % de descuento estudiantil al final (`HU-16` / `#20`).

### Corregido
- Regresión controlada tras el cambio de tarifas del cliente mediante actualización previa de pruebas BDD/unitarias en ciclo `ROJO -> VERDE` sin afectar la regla de reembolsos `R2`.

## [v0.1] - Sprint 1 (27 oct – 9 nov 2026)

### Agregado
- Motor inicial de cálculo de tarifas (`R1`: tarifa base de $70/h, 1 hora gratis en reservas de 4+ horas y 40 % de descuento con credencial estudiantil vigente).
- Motor de reembolsos por cancelación (`R2`: 100 % con ≥ 6 h de anticipación, 50 % entre 1 h y < 6 h, y 0 % con < 1 h).
- Escenarios BDD iniciales (`features/tarifa_reserva.feature` y `features/cancelacion.feature`), pruebas unitarias, de aceptación, de regresión y prueba de desempeño en hora pico (`RNF-01`: 10,000 cálculos en < 1.0 s).
