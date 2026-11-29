"""Reglas de negocio de Variante 5: Salas de estudio Sala Común."""

TARIFA_DIURNA = 70.0
TARIFA_NOCTURNA = 50.0
HORA_APERTURA = 8
HORA_CIERRE = 23
HORA_INICIO_NOCTURNA = 20
UMBRAL_HORAS_PROMOCION = 4
FACTOR_DESCUENTO_ESTUDIANTE = 0.40
ANTICIPACION_REEMBOLSO_TOTAL = 6.0
ANTICIPACION_REEMBOLSO_PARCIAL = 1.0


def calcular_total_reserva(
    horas: int,
    es_estudiante: bool = False,
    hora_inicio: int = HORA_APERTURA,
) -> float:
    """Calcula el total de la reserva aplicando R1 actualizada (horario 8-23, nocturna 20h, hora más barata gratis y descuento estudiante)."""
    if not isinstance(horas, int) or isinstance(horas, bool) or horas < 1:
        raise ValueError("La reserva debe ser de al menos 1 hora entera.")
    if not isinstance(hora_inicio, int) or isinstance(hora_inicio, bool):
        raise ValueError("La hora de inicio debe ser un número entero.")
    if hora_inicio < HORA_APERTURA or (hora_inicio + horas) > HORA_CIERRE:
        raise ValueError("Las salas abren únicamente de 8:00 a 23:00.")

    tarifas_por_hora = [
        TARIFA_NOCTURNA if (hora_inicio + i) >= HORA_INICIO_NOCTURNA else TARIFA_DIURNA
        for i in range(horas)
    ]

    subtotal = sum(tarifas_por_hora)
    if horas >= UMBRAL_HORAS_PROMOCION:
        subtotal -= min(tarifas_por_hora)

    if es_estudiante:
        subtotal *= (1.0 - FACTOR_DESCUENTO_ESTUDIANTE)

    return round(subtotal, 2)


def calcular_reembolso(monto_pagado: float, horas_anticipacion: float) -> float:
    """Calcula el monto de reembolso según horas de anticipación (R2)."""
    if monto_pagado < 0 or horas_anticipacion < 0:
        raise ValueError("El monto pagado y las horas de anticipación no pueden ser negativos.")

    if horas_anticipacion >= ANTICIPACION_REEMBOLSO_TOTAL:
        porcentaje = 1.0
    elif horas_anticipacion >= ANTICIPACION_REEMBOLSO_PARCIAL:
        porcentaje = 0.5
    else:
        porcentaje = 0.0

    return round(monto_pagado * porcentaje, 2)

MAX_HORAS_POR_DIA = 4
MAX_PERSONAS_POR_SALA = 6


def validar_reserva_r3(
    horas_solicitadas: int,
    personas: int,
    horas_previas_hoy: int = 0,
) -> bool:
    """Valida R3: máximo 4 horas por persona al día y máximo 6 personas por sala."""
    if horas_solicitadas < 1 or horas_previas_hoy < 0 or personas < 1:
        raise ValueError("Las horas solicitadas y personas deben ser >= 1, y horas previas >= 0.")

    if (horas_previas_hoy + horas_solicitadas) > MAX_HORAS_POR_DIA:
        return False

    if personas > MAX_PERSONAS_POR_SALA:
        return False

    return True
