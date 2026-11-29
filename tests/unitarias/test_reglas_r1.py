import pytest
from apartalo.reglas import calcular_total_reserva


@pytest.mark.unitaria
def test_tarifa_diurna_y_nocturna_sin_descuento():
    assert calcular_total_reserva(1, hora_inicio=8, es_estudiante=False) == 70.00
    assert calcular_total_reserva(1, hora_inicio=19, es_estudiante=False) == 70.00
    assert calcular_total_reserva(1, hora_inicio=20, es_estudiante=False) == 50.00
    assert calcular_total_reserva(3, hora_inicio=20, es_estudiante=False) == 150.00


@pytest.mark.unitaria
def test_hora_gratis_sobre_la_mas_barata_en_4_o_mas_horas():
    # 18:00 ($70), 19:00 ($70), 20:00 ($50), 21:00 ($50) -> regala $50 = $190.00
    assert calcular_total_reserva(4, hora_inicio=18, es_estudiante=False) == 190.00
    # 10:00 a 13:00 (todas de $70) -> regala $70 = $210.00
    assert calcular_total_reserva(4, hora_inicio=10, es_estudiante=False) == 210.00


@pytest.mark.unitaria
def test_descuento_estudiante_al_final():
    assert calcular_total_reserva(4, hora_inicio=18, es_estudiante=True) == 114.00
    assert calcular_total_reserva(4, hora_inicio=19, es_estudiante=True) == 90.00


@pytest.mark.unitaria
def test_entradas_invalidas_y_fuera_de_horario_r1():
    with pytest.raises(ValueError):
        calcular_total_reserva(0, hora_inicio=10, es_estudiante=False)
    with pytest.raises(ValueError):
        calcular_total_reserva(1, hora_inicio=7, es_estudiante=False)
    with pytest.raises(ValueError):
        calcular_total_reserva(2, hora_inicio=22, es_estudiante=False)
