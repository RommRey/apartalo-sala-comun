# language: es
Característica: Límites de tiempo diario y capacidad por sala (R3)
  Como dueño de Sala Común
  Quiero limitar cada reserva a máximo 4 horas por persona al día y máximo 6 personas por sala
  Para evitar acaparamiento de salas y garantizar comodidad

  Esquema del escenario: Validar límite diario de horas y capacidad de sala
    Dado que el límite diario es de 4 horas y el cupo máximo por sala es de 6 personas
    Cuando un usuario con <horas_previas> horas previas solicita <horas> horas para <personas> personas
    Entonces la reserva debe ser "<permitida>"

    Ejemplos:
      | horas_previas | horas | personas | permitida |
      | 0             | 4     | 6        | si        |
      | 2             | 2     | 4        | si        |
      | 0             | 5     | 4        | no        |
      | 3             | 2     | 3        | no        |
      | 0             | 2     | 7        | no        |
