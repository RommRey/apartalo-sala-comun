import pytest
from apartalo.reglas import calcular_total_reserva, calcular_reembolso, validar_reserva_r3


@pytest.mark.rnf
@pytest.mark.parametrize(
    "func,args",
    [
        (calcular_total_reserva, (0, False, 10)),
        (calcular_total_reserva, (-3, True, 10)),
        (calcular_total_reserva, (1, False, 7)),
        (calcular_total_reserva, (3, False, 21)),
        (calcular_reembolso, (-10.0, 2.0)),
        (calcular_reembolso, (100.0, -0.5)),
        (validar_reserva_r3, (0, 2, 0)),
        (validar_reserva_r3, (2, 0, 0)),
        (validar_reserva_r3, (2, 2, -1)),
    ],
)
def test_rnf_robustez_entradas_invalidas(func, args):
    """Verifica RNF-02: el 100% de las entradas fuera de dominio lanzan ValueError."""
    with pytest.raises(ValueError):
        func(*args)
