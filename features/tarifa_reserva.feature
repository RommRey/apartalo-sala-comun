# language: es
Característica: Cálculo del total de reserva en Sala Común con tarifa nocturna (R1 actualizada)
  Como cliente o estudiante de Sala Común
  Quiero conocer el costo exacto según la hora de inicio, duración y condición de estudiante
  Para pagar la tarifa diurna ($70) o nocturna ($50 desde las 20:00) con promociones aplicadas

  Esquema del escenario: Calcular total de reserva con horario diurno, nocturno y hora gratis sobre la más barata
    Dado que las salas abren de 8:00 a 23:00 con tarifa de 70 pesos antes de las 20:00 y 50 pesos desde las 20:00
    Cuando reservo una sala iniciando a las <hora_inicio> horas por <horas> horas y mi condición de estudiante es "<estudiante>"
    Entonces el total a pagar debe ser <total> pesos mexicanos

    Ejemplos:
      | hora_inicio | horas | estudiante | total  |
      | 8           | 1     | no         | 70.00  |
      | 19          | 1     | no         | 70.00  |
      | 20          | 1     | no         | 50.00  |
      | 20          | 3     | no         | 150.00 |
      | 18          | 4     | no         | 1102.00 |
      | 18          | 4     | si         | 114.00 |
      | 19          | 4     | si         | 102.00  |
