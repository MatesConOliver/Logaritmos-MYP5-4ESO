# I3a · El poder de las propiedades

Rama `chatgpt/i3a-propiedades-logaritmos` desde `de3baac`. El [HTML autocontenido](../../logaritmosMYP5.html) incluye el espacio 3 en español e inglés. El espacio 4 y los bloques posteriores siguen pendientes. Los PDF se han usado solo para consulta.

## Qué demuestra cada actividad

Cada variante tiene tres instancias iniciales y un generador de reserva, salvo `simplify` y `repair`, que parten de seis instancias desde R1. Las cuatro destrezas están disponibles desde el principio. En Aprender se razona a partir de un ejemplo, en Practicar se propone un primer paso y en Demostrar se retira la guía. Se puede consultar la teoría general sin perder autonomía.

| Destreza | Variantes | Etiquetas | Evidencia |
|---|---|---|---|
| 3.1 Productos y cocientes | `product`, `sum`, `quotient`, `difference`, `bases` | 📝 Examen · 📚 Temario | Elegir argumentos y operación en los dos sentidos, distinguir la suma interior y comparar dos parejas de bases. |
| 3.2 Potencias y raíces | `extract`, `integer`, `root`, `fraction` | 📚 Temario | Elegir dónde va el valor y escribir el coeficiente, exponente o índice. Se distingue la potencia del logaritmo. |
| 3.3 Desarrollar y reducir | `expand`, `roots`, `reduce`, `fractions` | 📚 Temario | Construir los términos o los factores, con su signo o posición y su coeficiente o exponente. |
| 3.3 Combinación larga | `nested` | ⭐ Ampliación · Extra | Distribuir una raíz exterior sobre un cociente de cuatro factores. |
| 3.4 Combinar propiedades y estrategias | `separate`, `simplify`, `known`, `repair` | 📝 Examen · 📚 Temario | Justificar la estrategia con valores parciales o argumento intermedio, aplicar datos dados e identificar, corregir y transferir el primer error. |
| 3.4 Descomposición decimal | `advanced` | ⭐ Ampliación · Extra | Combinar las aproximaciones de log(2) y log(3) con una potencia de diez de exponente negativo. |

Las tres exploraciones libres conservan su propio estado. El laboratorio de base 2 exige predecir antes de comprobar, permite comparar con el caso anterior y pide una conclusión. El selector de estrategia contrasta la propuesta con una vía posible. El laboratorio de errores reutiliza la plantilla de 3.4. No generan evidencia. La tabla de Herramientas incluye condiciones, reglas, ejemplos y falsas propiedades. En las actividades de este espacio no se habilita la calculadora integrada.

## Corrección y recuperación

El logaritmo de un producto de potencias se representa por una lista de letras positivas y exponentes racionales con signo. Una raíz divide los exponentes por su índice. Un denominador cambia el signo. Se exige una fila por letra. El corrector compara numeradores y denominadores normalizados con enteros de precisión arbitraria y vincula cada error a su campo. No evalúa expresiones del alumno ni usa pruebas numéricas por sustitución.

- En la reducción de 2 log(x) + (3/2) log(y) − log(z), se admitió z en el denominador con 2/2, seguido de y con 6/4 y x con 4/2 en el numerador. También se aceptan 1,5 y 1.5 para 3/2.
- En desarrollo, un signo menos con coeficiente −1/2 equivale a un signo más con 1/2. Al cambiar de forma se conservan letras y valores, y se vuelven a pedir las decisiones sobre signos o posiciones.
- Si se pide un solo logaritmo y la combinación aún desarrollada es equivalente, se orienta sobre la forma. Lo mismo ocurre con el exponente 2/6 cuando se pide la raíz cúbica. No se acredita la entrega hasta completar la forma, y se conserva la posibilidad de resolverla de forma independiente.
- Con log(2) ≈ 0,3010, tanto 3 log(2) + 1 como −3 log(5) + 4 dan 1,9030 para log(80). Se usan diezmilésimas de los datos suministrados. La respuesta 1,9031 obtenida con el logaritmo directo se rechaza. La entrada 1,90301 requiere redondeo sin penalización. Se aceptan ceros finales y fracciones del mismo valor.

Los diagnósticos cubren E11 (distribuir sobre una suma), E12 (sumar argumentos), E13 (invertir el cociente), E14 (unir bases distintas), E15 (potencia del logaritmo), E16 (multiplicar por el índice) y E20 (datos o precisión). Cuando la respuesta no identifica una causa concreta se pide revisar la operación, la posición, el exponente o el cálculo correspondiente.

La clave de cada ejercicio combina la tarea con sus datos matemáticos. Se normalizan los operandos conmutativos y las letras con sus exponentes. Cambiar orden, presentación o idioma no crea crédito. Las reservas se reconstruyen con familia y parámetro y se comprueba su clave. El dominio exige cobertura independiente y al menos dos instancias. La consolidación requiere otra evidencia posterior y al menos tres independientes. Una pista específica, una solución o un error matemático impiden el crédito independiente de esa instancia. Las ampliaciones se contabilizan aparte.

## Guardado

Se conserva `levelup.logarithms`. La versión 4 añade el estado de las tres exploraciones. La migración 3 → 4 inicializa solo ese estado y conserva el contenido anterior. Las versiones 1 y 2 siguen la cadena de migraciones. Se verificó una partida creada con el HTML de `de3baac`, con respuesta histórica de precisión anterior a R1, ayuda, error, borradores, reserva de ampliación, laboratorio, exploración, idioma y tamaño de texto. Se mantienen los campos parciales, incluso una fracción incompleta. La validación precede a la sustitución del progreso.

## Validación inicial de 407f70a

Python 3.12.14, Playwright 1.62.0 y Chromium 156.0.8078.79. El navegador recibe el HTML en memoria con la red desactivada.

| Prueba | Resultado |
|---|---|
| [I1](../../tests/i1.py) | PASS · 20 comprobaciones. Se verifica el selector disponible en el espacio 3 y el estado pendiente desde el 4. |
| [I2a](../../tests/i2a.py) | PASS · 228 instancias, laboratorios, cobertura y recuperación. Se actualizó el destino de la migración desde v1 a v4. |
| [I2b](../../tests/i2b.py) | PASS · 99 iniciales y 60 reservas, precisión R1, ejemplos R2, procedimientos R3 y regresiones. Sin cambios en esta prueba. |
| [I3a](../../tests/i3a.py) | PASS · 57 iniciales y 133 reservas, siete por cada una de las 19 variantes. El oráculo en Python lee el MathML visible, los datos decimales y el caso de transferencia. Reconstruye expresiones con Fraction y busca exponentes mediante potencias exactas. Se modificó cada campo para comprobar el rechazo. |
| Recorrido y dominio | PASS · Inicio desde cero, teclado y foco, tres niveles de Nova, actividad análoga, exploraciones sin crédito, agotamiento, recarga de reservas, consolidación posterior de las cuatro destrezas y las dos ampliaciones, sin pérdida del nivel por un fallo posterior. |
| Integración | PASS · Exportación e importación con confirmación, rechazo de opciones, respuestas, parámetros y laboratorio alterados, migración desde main, cambio de idioma durante un borrador, sin solicitudes externas ni errores de página. |
| Portátil | PASS · Se generaron las tres etapas en ambos idiomas. En las 57 iniciales de Aprender se comprobó el ancho de la página y el encaje de las fórmulas con las ayudas abiertas a 1280 × 800 y 1366 × 768. |

## Recorrido simulado y correcciones

Desde una partida vacía se siguió la deducción por potencias, se practicó con otros datos y se pasó al desafío sin guía. Se comprobó un cociente de exponente negativo en el laboratorio, se provocó una unión de bases incompatibles y se usó la solución de Nova antes de pasar a otra raíz. En 3.3 se reanudó una fracción a medio escribir y se cambió de idioma. En 3.4 se ensayaron dos descomposiciones y la transferencia de una corrección.

Durante la revisión se detectó una coincidencia entre la tabla y una reserva de bases. Se cambiaron los argumentos de la tabla. Algunas soluciones largas excedían la columna de Nova. Ahora se parten entre términos, manteniendo el signo junto a su término. También se separaron los campos del nuevo caso en la actividad de corrección y se aclaró qué deben contener A y B según la estrategia elegida.

### Capturas de página completa

| 1280 × 800 | 1366 × 768 |
|---|---|
| [01 · Espacio 3](01-espacio.png) | [07 · Reducción en Demostrar, EN](07-condense.png) |
| [02 · Deducción del producto](02-producto.png) | [08 · Orden y fracciones equivalentes, EN](08-equivalent.png) |
| [03 · Predicción y comparación](03-laboratorio.png) | [09 · Datos conocidos](09-datos.png) |
| [04 · Incompatibilidad de bases](04-bases.png) | [10 · Primer error y transferencia](10-error.png) |
| [05 · Raíz con Nova](05-raices.png) | [11 · Ampliación anidada](11-extra.png) |
| [06 · Desarrollo guiado](06-desarrollo.png) | [12 · Tabla de propiedades](12-tabla.png) |

## Reproducción y límites

Desde la raíz, con Python, Playwright, Chromium y el historial de Git que contiene `de3baac` y `407f70a` para las pruebas de compatibilidad, ejecutar

```sh
python3 tests/i1.py
python3 tests/i2a.py
python3 tests/i2b.py
python3 tests/i3a.py
python3 tests/i3a.py --screens /tmp/capturas-i3a
```

La plantilla corrige las representaciones admitidas y no interpreta álgebra libre ni razonamientos manuscritos. Las reservas se generan con parámetros enteros de 3 a 10 000 por familia de I3a. En rondas lejanas los números pueden crecer. La revisión de principiante fue simulada, sin alumnado real. WebKit y apertura directa por `file://` quedan para la auditoría final.

Se consultaron los documentos de Diseño, las tres teorías, las dos fichas generales, la introducción y el examen formativo disponibles. Los originales de Saberes y MathBits citados en Diseño no figuran en el árbol de `de3baac`. Para A.2 y D.6 se siguió la síntesis curricular aprobada en Diseño.

## Revisión docente R1–R3

La revisión parte de `407f70a` en la misma rama. Se conservaron las 17 variantes fundamentales, las dos ampliaciones, la plantilla de racionales exactos, el esquema v4 y la clave `levelup.logarithms`.

### R1 · Diversidad y evidencia

Antes del cambio se reprodujeron el resultado 2 en las 40 simplificaciones, el 3 y el 1 fijos según la operación de transferencia y el patrón +, +, − en 160 expresiones de 3.3.

- **Simplificar.** Los seis casos iniciales dan 2, −1, 0, 1/2, 2 y 3. En las reservas se varían el argumento combinado, los dos argumentos de partida y la base. Se incluyen potencias negativas y raíces exactas. [Ejemplo con resultado −1](R1-simplificar.png).
- **Corregir y transferir.** Se combinan pasos previos válidos, una transformación falsa y uno o dos pasos que conservan el valor erróneo. Los dos argumentos centrales son múltiplos de cuatro distintos y mayores que uno. Así se evita que la suma coincida con el producto o que el cociente coincida con su inverso. En estas dos cadenas de cuatro pasos el [primer error está en el paso 3](R1-primer-error.png) y [en el paso 2](R1-misma-longitud.png). El laboratorio libre ofrece doce casos con datos de transferencia propios.
- **Desarrollar y reducir.** Las cuatro variantes combinan productos sin divisor y cocientes con uno o dos factores debajo. En el desarrollo se respeta el orden natural de la fracción. Al reducir varía la posición de las restas. Se comprueban raíces arriba y abajo y la aceptación de letras reordenadas y fracciones sin simplificar. [Dos factores en el denominador](R1-dos-denominadores.png).

### R2 · Interpretación de A y B

La [captura del caso reproducido](R2-estrategia.png) muestra log₆(2) + log₆(18), con la opción de calcular por separado y las entradas 6, 36 y 2. Antes se marcaban las tres entradas como correctas. Ahora se explica la dificultad de expresar ambos valores parciales en el formato exacto y se suspende la corrección de los tres campos dependientes. Cambiar la estrategia actualiza las etiquetas y retira los mensajes anteriores. Se conservan el error y las ayudas tras cambiar de idioma y recargar. La corrección de la misma instancia queda como práctica con apoyo y un ejercicio análogo permite recuperar la independencia.

Cuando ambos logaritmos tienen valor racional se admiten las dos vías exactas. Por ejemplo, log₄(2) + log₄(8) admite tanto 1/2 + 3/2 como log₄(16). Al introducir una base equivocada en una unión compatible, el aviso pide conservar la original. E14 se reserva para bases de partida distintas.

### R3 · Hipótesis y práctica guiada

Las hipótesis están visibles junto a las expresiones simbólicas en los tres modos y en ambos idiomas. [Condiciones en Demostrar](R3-condiciones.png). En Practicar, dos indicaciones distinguen los factores y sus signos al desarrollar, o los términos y su posición al reducir. Se adaptan a la presencia de un denominador. [Reducción guiada](R3-reduccion-guiada.png) · [Producto sin denominador](R3-producto.png). En Demostrar desaparece esa secuencia. Los campos siguen vacíos y el alumno elige cada elemento en ambas etapas.

### Compatibilidad y comprobaciones

Para recuperar una reserva se prueba el generador actual y, si la clave difiere, se reconstruye el ejercicio con los parámetros de la edición anterior. Solo se acepta una coincidencia completa. Las instancias iniciales retiradas siguen disponibles para sus registros anteriores y se conservan los índices 0–3 del laboratorio antiguo. Una comprobación adicional de las seis familias modificadas recorrió las 60 012 claves actuales, incluidas todas las reservas hasta el parámetro 10 000. No hubo duplicados ni claves compartidas con la edición anterior que hubieran cambiado de índice.

| Prueba ejecutada en Chromium 156.0.8078.79 sin conexión | Resultado |
|---|---|
| `python3 tests/i1.py`, `python3 tests/i2a.py`, `python3 tests/i2b.py` | PASS · Se conservaron los tres programas sin cambios. |
| `python3 tests/i3a.py` | PASS · 63 actividades iniciales y 331 reservas. El oráculo lee el MathML y usa fracciones exactas. Comprueba 40 reservas por familia revisada y siete por cada una de las otras 13. Comprueba cada igualdad de las cadenas y las transferencias, incluidos los doce casos libres. |
| Compatibilidad v4 | PASS · Se cargó una partida creada con el HTML de `407f70a` con 18 instancias iniciales y 30 reservas. Se compararon datos, enunciados, eventos, respuestas de transferencia y laboratorio. Se reanudó una fracción incompleta con ayuda y error previos y se rechazó un parámetro manipulado. |
| Interacción y presentación | PASS · Se probaron las dos estrategias, el cambio de método, el historial de ayudas, la recarga, las hipótesis en ES/EN y la retirada de la guía. Se generaron capturas con la opción `--screens` indicada arriba y se verificó el ancho en 1280 × 800 y 1366 × 768. |

La prueba matemática por lectura del enunciado cubre la muestra indicada. El recorrido completo de claves solo comprueba identidad y compatibilidad de índices. Las respuestas siguen limitadas a las representaciones exactas de la plantilla. WebKit y la apertura directa por archivo local permanecen fuera de esta revisión.
