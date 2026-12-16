# I4 · Cambia de perspectiva

[HTML autocontenido](../../logaritmosMYP5.html) · [Pruebas de I4](../../tests/i4.py) · [Galería](#galería)

La rama `chatgpt/i4-cambia-de-perspectiva` parte de `94b0613177c317538864ae92477c145d380e1cef`. Con estas cuatro destrezas hay **19 fundamentales disponibles de 23**. El espacio 6 sigue pendiente. Tanto las dos ampliaciones como las investigaciones libres quedan fuera del cálculo del dominio fundamental.

## Recorrido y evidencias

Cada variante tiene seis actividades iniciales y dieciocho de reserva. En total son 114 iniciales y 342 reservas. Las claves combinan la tarea y su contenido matemático. Se mantiene la misma instancia al traducir. Aprender presenta una pregunta, la regla y un ejemplo. Practicar añade instrucciones para los pasos intermedios. Demostrar pide valores, decisiones y construcciones con datos nuevos y permite consultar la teoría.

| Destreza | Variantes fundamentales | Qué tiene que demostrar el alumno |
|---|---|---|
| 5.1 · Temario y Proyecto | `add`, `grow`, `decay`, `percent`, `irregular` | Calcular diferencias por día y factores diarios, decidir qué se conserva y comparar el primer y último factor. Distinguir la tasa con signo, el factor y la nueva cantidad. Se admite el caso constante como ambos patrones. |
| 5.2 · Temario | `graph`, `swap`, `domain`, `growth` | Reconocer familia y base, calcular coordenadas, pasar a la inversa y obtener otro punto, distinguir dominio y recorrido, predecir la variación de ambas funciones y comprobar una potencia. |
| 5.3 · Proyecto | `ticks`, `valid`, `distance`, `points` | Completar marcas, leer subdivisiones, comprobar positividad, comparar factores y distancias, leer un punto y colocar otro en una escala logarítmica. |
| 5.4 · Temario y Proyecto | `axes`, `growth`, `decay`, `irregular` | Identificar la ordenada, calcular un logaritmo, completar B o C, comparar las tres representaciones, justificar el ritmo con factores por día e interpretar los límites de una predicción. |

**Ampliaciones.** En `formal` se estudian la reflexión, las asíntotas y el desplazamiento vertical de la exponencial y su efecto en la inversa. En `slope` se deduce log₁₀(Q₀ · aᵗ) = log₁₀(Q₀) + t · log₁₀(a) y se interpreta y calcula la pendiente por día. Cada ampliación tiene su propio progreso.

## Investigaciones

- **Tres caminos desde 100.** Antes de ver los tres recorridos se predice la masa del segundo día. La tabla del recorrido elegido muestra qué se suma y por cuánto se multiplica. El alumno puede cambiar de regla y comprobar su conclusión.
- **Explorador de funciones.** Se elige una base entre 2, 3 y 1/2 y un exponente. Se completa el punto inverso y después se comparan la tabla, la potencia, el logaritmo y los puntos reflejados. La diagonal representa y = x. El reconocimiento autónomo usa el mismo trazo para ambas familias.
- **Comparador de escalas.** Se predice el punto medio logarítmico antes de comparar los dos ejes. Una cantidad escrita por el alumno puede añadirse a ambos. Se distinguen el formato inválido, el dominio y los valores positivos fuera de ventana. Las dos herramientas globales abren estos mismos laboratorios sin importar los datos del ejercicio.
- **Una tabla, tres gráficas.** Se anticipa la masa del día 3, se calcula su logaritmo y se coloca en B. Tras el intento se muestran las tres gráficas de los cinco días. El alumno identifica las dos alineaciones. En el recorrido evaluable se ocultan el logaritmo pendiente y ambos puntos equivalentes hasta completar la actividad.
- **Laboratorio de errores y D.6.** Siete casos piden localizar el primer fallo, corregirlo y transferir la idea. El ejercicio de tratamiento de datos pide corregir el orden de validación, cálculo, presentación y representación. La extrapolación se comprueba en 5.4. Las exploraciones no crean eventos de dominio.

## Geometría, precisión e interacción

El mismo `plot()` representa observaciones, funciones y ejes de lectura. Cada eje transforma el valor numérico antes de calcular su posición en la ventana. En el eje logarítmico se usa log₁₀ y las etiquetas muestran cantidades originales. Las subdivisiones corresponden a los múltiplos 2 a 9 de cada década. Un dato no positivo provoca un error explícito de dominio. El comparador lo explica al alumno.

Las curvas se muestrean en 801 posiciones, con interrupción en muestras no definidas y recorte SVG. El explorador usa una ventana cuadrada, los mismos límites en ambos ejes y escalas visuales iguales. Las tablas de mediciones se muestran como puntos discretos. B y C comparten tamaño y extremos transformados. Su orden en pantalla cambia, pero cada letra conserva su significado. Cada lectura se asocia a su gráfica, serie y fila original, incluso cuando se completa el punto que faltaba.

Los factores de las series decimales se aplican como razones exactas antes de convertir las cantidades a números de JavaScript. Las posiciones se calculan con los valores internos. En las aproximaciones se aceptan tres decimales o más precisión, con tolerancia de media milésima y un margen de 10⁻¹² para la aritmética binaria. Los campos exactos usan equivalencia racional. La calculadora está disponible para tasas normalizadas y aproximaciones, incluidos los logaritmos decimales. Los porcentajes exactos, las funciones inversas y la lectura exacta de marcas y saltos se resuelven sin ella.

El clic se convierte al sistema local mediante la inversa de la matriz de pantalla del SVG. En un eje se mide desde la izquierda y en las gráficas desde abajo, con el tiempo ya fijado. La alternativa de teclado permite introducir directamente el porcentaje. La tolerancia de ±2,5 puntos porcentuales equivale a ±17 unidades de las 680 del eje o ±4,075 de las 163 de altura de B y C. El punto leído y la transformación numérica se comprueban por separado. Los puntos consultables admiten Tab, Intro y espacio. Las marcas que se deben descifrar no llevan una etiqueta con la respuesta.

## Comprobaciones

Chromium 156.0.8078.79 con Playwright. El contexto de navegador se configuró sin conexión y recibió el HTML desde memoria. Se comprobaron las peticiones y excepciones de página. Para repetir las pruebas desde la raíz con el historial Git disponible se puede ejecutar cada comando de la tabla. El argumento `--screens` vuelve a generar las capturas.

| Comando | Resultado y cambios |
|---|---|
| `python3 tests/i1.py` | PASS. Se espera selector de variante también en 5 y se mantiene el estado pendiente en 6. Se conserva la prueba del ejemplo anterior de escalas, las posiciones y el rechazo de cero. |
| `python3 tests/i2a.py` | PASS. La migración desde v1 debe terminar en v6. |
| `python3 tests/i2b.py` | PASS. Sin cambios. |
| `python3 tests/i3a.py` | PASS. Las comparaciones de partidas v3 y v4 incluyen v6 y el estado inicial de I4. Se conserva la comparación integral de los datos anteriores. |
| `python3 tests/i3b.py` | PASS. Los perfiles históricos migran a v6 con el estado inicial de I4. Se verifican las 352 instancias retiradas, las reservas y la gráfica de 4.4 con teclado y clic. |
| `python3 tests/i4.py --screens validacion/I4` | PASS. Banco completo de 456 instancias, SVG, interacciones, migración, progreso, ES/EN y dos resoluciones. Sin solicitudes externas ni errores de página. |

El oráculo de Python usa los datos de las tareas, las etiquetas y el DOM. Recalcula diferencias, razones, potencias, posiciones y logaritmos sin consultar las soluciones del generador. Cambia cada respuesta por separado y comprueba su diagnóstico. Se verificaron E06, E07, E21–E27 y E32, los errores de formato, la precisión insuficiente y el aviso de ventana.

- Con t = 0, 1, 3, 4 y Q = 0,1, 1, 100, 1000 se obtuvieron abscisas SVG 0, 75, 225, 300. Las coordenadas de B y C coincidieron con etiquetas distintas. También se contrastaron las posiciones de los logaritmos no enteros en todo el banco de 5.4.
- En la escala de 0,01 a 1000 cada década mide 136 unidades SVG. Las posiciones de 2 y 5 dentro de su década corresponden a 0,30103 y 0,69897. Cero y negativos se rechazaron. Se admitieron 0,01 y 0,1.
- Se leyeron los trazados, puntos, marcas y matrices de pantalla para tres bases y tres exponentes. Se comprobaron la positividad de las entradas logarítmicas y la igualdad de las unidades visuales.
- Se realizaron clics con coordenadas de pantalla, entradas por teclado, cambios de idioma, correcciones, navegación, consulta de ayudas y recargas. En ambos tamaños y ambos idiomas se comprobaron las tres etapas de cada variante, las ayudas completas, las etiquetas SVG y la visibilidad de las gráficas.

## Guardado y dominio

La clave sigue siendo `levelup.logarithms`. La migración v5 → v6 añade el estado de los laboratorios y conserva los registros anteriores. Se creó una partida con el HTML de la base aprobada que incluía crédito, reservas de I3a e I3b, borradores parciales, errores, ayuda, idioma y tamaño de texto. Tras recargar con I4 se compararon la partida y los eventos. Se verificaron exportación, confirmación de sustitución, recuperación válida y rechazo de copias con versión, modo, selección o respuesta incoherentes.

La prueba agota las iniciales con ayuda, obtiene autonomía en reservas con cobertura de todas las variantes y exige otra evidencia independiente posterior para consolidar. Comprueba las ampliaciones por separado y recupera las 456 instancias al recargar. Una corrección tras error conserva el trabajo y cuenta como práctica con apoyo.

## Revisión pedagógica simulada

Se recorrieron las pantallas desde la perspectiva de un alumno de 15 años que empieza. Es una simulación de uso. No se ha probado con alumnado real.

1. Al partir de 100 g, sumar 100 y duplicar coinciden el primer día. Predecir el segundo obliga a distinguir las reglas antes de ver la gráfica.
2. En la tabla de 11, 22, 198 y 396 g, el tramo de 22 a 198 dura dos días. El factor total 9 se convierte en 3 diario. Los factores de los extremos son ambos 2. Se pidió también el intermedio para que el alumno pueda justificar por qué el patrón es irregular.
3. En el reto de colocación se conserva la lectura correcta de 0,5 g mientras se corrige la cruz. La consigna distingue el porcentaje de la longitud total del eje de la fracción recorrida en una sola década.
4. En 5.4 se puede volver de la tabla a las tres gráficas sin desplazarse. El rótulo de la ordenada permite explicar por qué la misma altura se lee en gramos en B y como exponente en C. La comparación de factores ayuda a detectar un cambio pequeño aunque los puntos parezcan alineados.

## Límites

El banco es finito. Las respuestas estructuradas permiten verificar cálculos e interpretaciones concretas. No se evalúa una argumentación manuscrita. Algunos valores pequeños coinciden visualmente en el eje lineal del comparador y se pueden recorrer con Tab. En las tareas largas hay que desplazarse para acceder al resto de campos, ayudas o correcciones. Las capturas de la vista inicial muestran qué queda a la vista sin desplazarse.

Se consultaron el mini-proyecto, el proyecto, las rúbricas docentes ES/EN y de coevaluación, las aplicaciones, el examen y los materiales de teoría disponibles. En esta revisión de Referencias faltan los originales de MathBits y Saberes citados en Diseño. Para funciones, representaciones y D.6 se siguieron las decisiones aprobadas de P1c y la especificación general. No se copiaron páginas ni se modificaron las fuentes. Quedan para la auditoría técnica final WebKit y la apertura directa mediante `file://`.

## Galería

Las vistas iniciales se capturaron en la parte superior de la página. La actividad autónoma en inglés se capturó en 1366 × 768 y el resto en 1280 × 800. El progreso mostrado procede de una partida de prueba.

| Pantalla | Página completa | Vista inicial |
|---|---|---|
| Espacio 5 | [Ver página](01-espacio.png) | — |
| Laboratorio desde 100 g | [Ver página](02-laboratorio.png) | [Ver vista](02-laboratorio-vista.png) |
| Tasa y factor | [Ver página](03-porcentajes.png) | — |
| Intervalos desiguales | [Ver página](04-intervalos.png) | — |
| Inversas crecientes | [Ver página](05-inversas.png) | [Ver vista](05-inversas-vista.png) |
| Base 1/2 | [Ver página](06-fraccionaria.png) | [Ver vista](06-fraccionaria-vista.png) |
| Intercambio de coordenadas | [Ver página](07-coordenadas.png) | — |
| Dos escalas | [Ver página](08-escalas.png) | [Ver vista](08-escalas-vista.png) |
| Colocación con error | [Ver página](09-error.png) | [Ver vista](09-error-vista.png) |
| Colocación corregida | [Ver página](09-corregido.png) | [Ver vista](09-corregido-vista.png) |
| Ejemplo introductorio | [Ver página](10-introduccion.png) | [Ver vista](10-introduccion-vista.png) |
| Crecimiento | [Ver página](11-crecimiento.png) | [Ver vista](11-crecimiento-vista.png) |
| Decrecimiento | [Ver página](12-decrecimiento.png) | [Ver vista](12-decrecimiento-vista.png) |
| Ritmo irregular | [Ver página](13-irregular.png) | [Ver vista](13-irregular-vista.png) |
| Explorador con base 3 | [Ver página](14-explorador.png) | [Ver vista](14-explorador-vista.png) |
| Comparador con una cantidad añadida | [Ver página](15-comparador.png) | [Ver vista](15-comparador-vista.png) |
| Laboratorio de errores | [Ver página](16-errores.png) | — |
| Actividad autónoma en inglés | [Ver página](17-autonomous.png) | [Ver vista](17-autonomous-vista.png) |
| Progreso y ampliaciones | [Ver página](18-progreso.png) | — |
| D.6 | [Ver página](19-procedimiento.png) | — |
| Simetría y asíntotas | [Ver página](20-simetria.png) | — |
| Pendiente | [Ver página](21-pendiente.png) | — |
