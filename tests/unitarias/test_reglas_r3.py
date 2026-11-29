import pytest
from apartalo.reglas import validar_reserva_r3


@pytest.mark.unitaria
def test_r3_permite_hasta_4_horas_al_dia():
    assert validar_reserva_r3(horas_solicitadas=4, horas_previas_hoy=0, personas=4) is True
    assert validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=2, personas=6) is True


@pytest.mark.unitaria
def test_r3_rechaza_mas_de_4_horas_al_dia():
    assert validar_reserva_r3(horas_solicitadas=5, horas_previas_hoy=0, personas=3) is False
    assert validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=3, personas=2) is False


@pytest.mark.unitaria
def test_r3_entradas_invalidas():
    with pytest.raises(ValueError):
        validar_reserva_r3(horas_solicitadas=0, horas_previas_hoy=0, personas=2)
    with pytest.raises(ValueError):
        validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=-1, personas=2)


@pytest.mark.unitaria
def test_r3_rechaza_mas_de_6_personas_por_sala():
    assert validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=0, personas=6) is True
    assert validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=0, personas=7) is False


@pytest.mark.unitaria
def test_r3_rechaza_mas_de_6_personas_por_sala():
    assert validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=0, personas=6) is True
    assert validar_reserva_r3(horas_solicitadas=2, horas_previas_hoy=0, personas=7) is False
