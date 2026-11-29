# 13. Apártalo crece
> Evidencia 2 · Ejercicio 5 · Tema 10 · SM de toda la empresa

## 13.1 La estructura

¿Figura 1, Figura 2 o una combinación? Por qué:
- Uso **una combinación de la Figura 1 y la Figura 2**: un **Equipo de Núcleo Común** con su propio backlog técnico compartido (reservas, pagos y cancelaciones, similar a Figura 1) y **4 equipos orientados a dominios de clientes** (cada uno atendiendo un par de variantes afines con backlogs de producto propios que reportan a un **Product Manager**, similar a Figura 2). Así se evita duplicar código del núcleo central y cada cliente siente atención dedicada sin crear 8 microequipos desbalanceados.

![Estructura de Apártalo](img/estructura_apartalo.png)

| Equipo | Integrantes (devs, testers, otros) | Backlog | PO | Qué construye |
| :--- | :--- | :--- | :--- | :--- |
| **Equipo 1: Núcleo Común** | **9** (6 devs, 2 testers, 1 PO) | Backlog del Núcleo | PO-1 (Product Manager) | Motor central de reservas, tarifas base, pagos y cancelaciones compartido por las 8 apps. |
| **Equipo 2: Salud (Var. 2 y 7)** | **6** (4 devs, 1 tester, 1 PO) | Backlog Salud | PO-2 | Funciones propias de Veterinaria Huellitas y Consultorio Sonrisa (expedientes y políticas). |
| **Equipo 3: Espacios (Var. 5 y 8)** | **5** (4 devs, 1 tester, PO-2 compartido) | Backlog Espacios | PO-2 | Funciones propias de **Sala Común** (mi variante) y Canchas La Cancha (horarios y cupos). |
| **Equipo 4: Bienestar (Var. 4 y 6)** | **5** (4 devs, 1 tester, PO-1 compartido) | Backlog Bienestar | PO-1 | Funciones propias de Gimnasio Pulso y Escuela Lingo (planes y paquetes de sesiones). |
| **Equipo 5: Oficios (Var. 1 y 3)** | **5** (4 devs, 1 tester, PO-2 compartido) | Backlog Oficios | PO-2 | Funciones propias de Barbería Filo y Taller Pistón (turnos y recolección por km). |
| **Transversales (Compartidos)** | **4** (2 DBA + 2 diseñadores UX/UI) | — | — | Soporte de bases de datos e interfaz compartido bajo demanda entre los 5 equipos. |

¿Hay *Product Manager*? ¿Quién?
- **Sí:** **PO-1** actúa como **Product Manager (PM)** general de Apártalo y dueño del backlog del Núcleo Común, coordinándose con **PO-2** para alinear prioridades entre los 8 clientes sin conflictos de arquitectura.

## 13.2 Los tamaños, justificados

- **Regla de Deloitte 1 (más de 10 se divide):** Ningún equipo supera los 10 integrantes: el equipo más grande es el de Núcleo Común con **9 personas** (6 devs, 2 testers y 1 PO), y los equipos de clientes tienen entre **5 y 6 personas** (dentro del rango ideal de 5 a 9 integrantes de Scrum).
- **Regla de Deloitte 2 (un par de testers por cada 4 o 5 desarrolladores):** El Equipo 1 (6 devs) tiene **2 testers** (relación 3:1), y cada equipo de 4 desarrolladores cuenta con **1 tester** dedicado (relación 4:1, equivalente a 2 testers por cada 8 devs), asegurando pruebas continuas sin cuellos de botella.
- **Otra cifra del Tema 10:** La literatura de escalamiento ágil y la regla de las *"dos pizzas"* establecen un tamaño óptimo de **7 ± 2 personas (5 a 9 integrantes)** por equipo Scrum, ya que a partir de 10 personas las líneas de comunicación ($n(n-1)/2$) crecen exponencialmente (de 36 canales en 9 personas a 45 en 10) y reducen la velocidad individual.
- **Qué hago con los 2 DBA y los 2 diseñadores:** Como 2 especialistas no alcanzan para asignarse de tiempo completo a 5 equipos, forman un **pool transversal de servicios compartidos** que asiste a los equipos por sprint según demanda (por ejemplo, el DBA apoya cuando se modifican esquemas de reservas y el diseñador UX cuando un cliente pide pantallas nuevas), evitando que rompan el límite de tamaño de cada equipo.

## 13.3 Scrum de scrums

- **Quién va:** Un representante técnico elegido por cada uno de los **5 equipos** (5 embajadores técnicos), facilitado por el Scrum Master corporativo.
- **Cada cuánto:** **2 veces por semana** (martes y jueves, 15 minutos de pie, justo después de las juntas diarias de equipo).
- **Qué se coordina:** Dependencias técnicas entre las apps de clientes y el Núcleo Común, cambios en contratos de APIs/funciones compartidas, bloqueos de bases de datos (DBA) o diseño UX, y ventanas de integración antes de cada release.
- **Ejemplo con el cambio de mi cliente:** Cuando Rubén pidió para **Sala Común** (Equipo 3) cambiar el cálculo de tarifas por franja horaria (8:00–23:00 y tarifa nocturna desde las 20:00), el representante del Equipo 3 lo llevó al **Scrum de Scrums** para acordar con el **Equipo 1 (Núcleo Común)** que la función central de tarifas aceptara el parámetro `hora_inicio` con valor por defecto, evitando romper las otras 7 aplicaciones que no usan tarifas nocturnas.

## 13.4 La colaboración, con mis datos

| Medición | Operación | Resultado |
| :--- | :--- | :---: |
| Velocidad del periodo, Sprint 1 | `21 entregados ÷ 21 comprometidos` | **1.00 (100 %)** |
| Velocidad del periodo, Sprint 2 | `13 entregados ÷ 13 comprometidos` | **1.00 (100 %)** |
| Velocidad del periodo completo | `(21 + 13) ÷ (21 + 13) = 34 ÷ 34` | **1.00 (100 %)** |
| PO-cliente (0 a 10) | — | **9 / 10** |
| Equipo-cliente (1 a 10) | — | **9 / 10** |

**Justificación de las calificaciones de mi cliente:**
- Rubén calificaría la relación **PO-cliente con 9/10** porque su solicitud de tarifa nocturna del 9 de noviembre fue escuchada, refinada en historia de usuario (`#20`) e incorporada de inmediato en el Sprint 2 sin fricciones; no es 10/10 porque aún falta automatizar la validación de vigencia de credencial estudiantil (`HU-12`).
- Calificaría la relación **Equipo-cliente con 9/10** porque se entregó el 100 % de lo comprometido en ambos sprints con pruebas automatizadas verificables en revisión, quedando como oportunidad mostrar prototipos visuales interactivos además de pruebas en consola.

**La relación más débil y qué cambiaría primero:**
- Ambas están en 9/10, pero la que tiene mayor margen de mejora es **Equipo-cliente** (al ser un equipo técnico de 1 persona que muestra resultados principalmente en pruebas/terminal). Lo primero que cambiaría es incluir en cada revisión del sprint una **demostración visual interactiva** (pantalla web/prototipo conectado al motor Python) para que Rubén valide la experiencia final de reserva como usuario.

## 13.5 Las estrategias

| Característica | ¿La protege mi diseño? | Cómo |
| :--- | :---: | :--- |
| **1. Equipos multifuncionales y autoorganizados** | Sí | Cada equipo integra desarrolladores, tester y PO capaces de llevar una historia desde refinamiento hasta pruebas sin depender de departamentos externos. |
| **2. Propiedad clara del producto y alineación** | Sí | Existe un Product Manager (`PO-1`) que mantiene la visión global de Apártalo y coordina prioridades con `PO-2` sobre los backlogs de dominio. |
| **3. Comunicación continua y sincronización ligera** | Sí | Mediante juntas diarias dentro de cada equipo y un **Scrum de Scrums** bisemanal de 15 minutos para resolver dependencias del Núcleo Común. |
| **4. Especialistas integrados en todo momento en cada célula** | No del todo | **Cómo reduzco el riesgo:** Al contar solo con 2 DBA y 2 diseñadores para 5 equipos, planifico su participación desde la planeación del sprint (*Capacity*) y documento estándares de base de datos y guías de estilo UI reutilizables para que los equipos no se bloqueen esperando soporte. |
