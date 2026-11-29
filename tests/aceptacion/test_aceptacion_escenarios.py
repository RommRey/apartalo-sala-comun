import pytest
from apartalo.reglas import calcular_total_reserva, calcular_reembolso


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "hora_inicio,horas,estudiante,total_esperado",
    [
        (8, 1, "no", 70.00),
        (19, 1, "no", 70.00),
        (20, 1, "no", 50.00),
        (20, 3, "no", 150.00),
        (18, 4, "no", 190.00),
        (18, 4, "si", 114.00),
        (19, 4, "si", 90.00),
    ],
)
def test_escenario_tarifa_reserva(hora_inicio, horas, estudiante, total_esperado):
    # Dado que las salas abren de 8:00 a 23:00 con tarifa de 70 pesos antes de las 20:00 y 50 pesos desde las 20:00
    es_est = estudiante == "si"
    # Cuando reservo una sala iniciando a las <hora_inicio> horas por <horas> horas y mi condición de estudiante es <estudiante>
    total = calcular_total_reserva(horas, hora_inicio=hora_inicio, es_estudiante=es_est)
    # Entonces el total a pagar debe ser <total_esperado> pesos mexicanos
    assert total == total_esperado


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "pagado,horas_antes,reembolso_esperado",
    [
        (140.00, 6.0, 140.00),
        (140.00, 10.0, 140.00),
        (140.00, 5.99, 70.00),
        (140.00, 1.0, 70.00),
        (140.00, 0.99, 0.00),
        (126.00, 3.0, 63.00),
    ],
)
def test_escenario_cancelacion_reembolso(pagado, horas_antes, reembolso_esperado):
    # Dado que pagué una reserva por un monto de <pagado> pesos mexicanos
    # Cuando cancelo la reserva con <horas_antes> horas de anticipación
    reembolso = calcular_reembolso(pagado, horas_antes)
    # Entonces el reembolso debe ser de <reembolso_esperado> pesos mexicanos
    assert reembolso == reembolso_esperado
