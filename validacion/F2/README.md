# F2 · Correcciones y validación de Level Up · Logaritmos

**16 de diciembre de 2026. Candidata para la prueba en navegador.** Se han aplicado las doce correcciones de [F1](../F1/README.md) al [HTML autocontenido](../../logaritmosMYP5.html). Las comprobaciones de cálculo, progreso y estado se superaron en el entorno disponible. La presentación y la interacción en navegadores reales siguen pendientes.

La rama `chatgpt/f2-correcciones-finales` parte de [F1, b05c185](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/commit/b05c1856515192771a4d541b5bab4f1d4023eb3d). El identificador Git del HTML es `3218f8e6632ccc0246d26cf08256706f4417360c`. Se mantienen la aplicación en un solo archivo, los materiales de referencia, el diseño aprobado y la clave `levelup.logarithms`. Sin fusión con main, despliegue público ni códigos de canje.

## Qué cambia para el alumnado

| Incidencia | Cambio aplicado | Comprobación realizada |
|---|---|---|
| F1-01 | Las ayudas específicas, la solución y los errores con los mismos datos durante una pausa impiden que la pregunta acredite autonomía. El informe lo explica. | La conversión de $3^x=9$ sigue sumando 0,50. La orientación general y la ayuda con otros datos preservan la autonomía. Se comprobó también que una consulta posterior no cambia la entrega. |
| F1-02 | Una entrega representa un único momento de evaluación, aunque cubra varias variantes. | En 3.4, las tres operaciones suman 1,50 y permiten pasar de «En desarrollo» a «Autónomo». Otra actividad independiente consolida. |
| F1-03 | «Existencia del logaritmo» agrupa las dos condiciones en el selector y en el progreso de 1.4. Las dos evidencias se mantienen separadas internamente. | Se comprobaron los títulos pendientes en español e inglés, la respuesta a cada tipo y la selección del que falta. |
| F1-04 | La práctica da prioridad a datos que no han aparecido en simulacros. El mensaje de acierto consulta la evidencia de esa práctica. | Se ofrece una conversión distinta. Repetir deliberadamente la anterior deja una sola evidencia y muestra el aviso correcto en ES y EN. |
| F1-05 | Los errores sin fecha de borradores migrados se sitúan en el momento de la importación. | En v7 y v8, la nueva resolución sin ayuda retira la dificultad y concede una única huella «Reparador de errores», incluso tras recargar. |
| F1-06 | La teoría cambia los datos del ejemplo si coinciden con la actividad de reserva. | Se verificaron los tres casos de 1.1 con bases 64, 6 y 12 en ambos idiomas. |
| F1-07 | Tras ver la solución, «Probar otra parecida» permite repetir la variante con datos nuevos en la misma posición. También se puede seguir con el plan inicial. | En los cinco turnos, incluido el último, el trabajo anterior queda guardado y se puede reanudar la nueva actividad. Sin ampliación automática de la sesión. |
| F1-08 | Las potencias enteras de diez del intervalo de cálculo directo del simulacro llevan la etiqueta Examen, además de Temario y Proyecto. El filtro utiliza la etiqueta. | Las diez actividades del repaso mostraron Examen. Las raíces y las potencias fuera del intervalo quedan excluidas de ese grupo. |
| F1-09 | Herramientas incluye una calculadora libre. Sus entradas son temporales y no modifican respuestas. Queda oculta mientras haya un simulacro pendiente. | Se probaron log, ln, potencias, ambos cocientes de cambio de base, notación científica, base 1 y las restricciones del simulacro y del cálculo exacto. |
| F1-10 | El reto global prioriza aplicaciones de transferencia. | La sexta actividad usa transferencia y la alternativa conserva ese nivel. |
| F1-11 | El idioma conserva el alcance, la longitud y la ampliación elegidos antes de empezar. | Se simularon la reconstrucción de los controles y el cambio ES → EN → ES. Se inició el repaso de diez actividades con ampliación. |
| F1-12 | Se oscurece el borde de los campos a `#817099`. | Contraste calculado de 4,46 a 1 sobre blanco y 3,98 a 1 sobre `#f4f0ff`. Falta la comprobación visual. |

## Guardado y compatibilidad

El esquema pasa de **v8 a v9**. Cada entrega guarda los índices de las preguntas con apoyo previo en `assisted`. La puntuación se sigue calculando a partir de las respuestas. Se rechazan índices repetidos, fuera de rango o sin registro compatible. Este guardado local está pensado para práctica formativa.

- Al abrir una copia anterior se aplica la migración. Las entregas antiguas carecen de un registro temporal de ayudas. Se conservan sus respuestas y se deja vacía la nueva lista para evitar atribuirles consultas posteriores.
- El progreso se deriva de las evidencias. Una destreza que se hubiera consolidado únicamente por dos ascensos en una misma entrega puede volver a «Autónomo» hasta que el alumno complete otra actividad independiente. La nota de la entrega se conserva.
- Se comprobó un perfil generado con I5 con **49 resultados y 23 borradores**. Otro perfil generado con I6 conservó el historial, una entrega de 0,50, un simulacro con respuesta parcial, una sesión en curso y un error.
- Es aconsejable exportar una copia antes de cambiar de versión o de dirección. Un HTML anterior no reconoce el formato v9. El almacenamiento del navegador depende del origen y del perfil. Las pruebas usaron datos sintéticos.

## Evidencia reproducible

El [registro](resultados.txt) recoge las ejecuciones, versiones, identificador del HTML y fallos de arranque de Playwright. [f1.py](../../tests/f1.py) y [f1.cjs](../../tests/f1.cjs) repiten la auditoría matemática y de estructura. Las comprobaciones de F1-07 y F1-09 detectan ahora la oferta de un ejercicio análogo y los campos de la calculadora integrada. [f2.cjs](../../tests/f2.cjs) exige además que las funciones se comporten como se indica en la tabla. [f2_jsc.py](../../tests/f2_jsc.py) reutiliza estas comprobaciones en JavaScriptCore.

- En 115 familias y 3.835 actividades se aceptaron 7.670 respuestas completas de referencia en ES y EN y se rechazaron 37.762 alteraciones de un campo. Se activaron los 32 diagnósticos. La muestra incluye el banco activo inicial y parte de la reserva.
- Un recorrido de 121 actividades alcanzó las 23 destrezas consolidadas y los cinco sellos sin ampliaciones. El recorrido extendido validó 196 registros.
- Se analizaron 1.392 fragmentos de aprendizaje y 54 rutas en dos idiomas. La suite de I6 generó 11 líneas PASS, incluidas 350 variantes de preguntas por idioma y ocho simulacros consecutivos con 120 preguntas distintas.
- Las pruebas específicas de los doce hallazgos pasaron en Node y JavaScriptCore con elementos de interfaz y almacenamiento simulados. Las pruebas de migración con versiones anteriores se ejecutaron en Node. Se ajustaron las expectativas de las suites históricas al esquema v9 y se amplió la prueba de navegador de I6.

Desde una copia con historial completo, Python con lxml y Node 20 o superior, ejecutar los siguientes comandos. El último requiere la biblioteca JavaScriptCoreGTK 4.1.

```sh
git show a8a38affbd0b9be9d04e7810a764da889eb43cb8:logaritmosMYP5.html > /tmp/logaritmos-i5.html
git show d27deac00e88163b2a3cae1c13ff4b6b76075355:logaritmosMYP5.html > /tmp/logaritmos-i6.html
python tests/f1.py
node tests/i6.cjs /tmp/logaritmos-i5.html
node tests/f2.cjs /tmp/logaritmos-i6.html
python tests/f2_jsc.py
```

## Validación pendiente antes de distribuir

Playwright no encontró los ejecutables de Chromium y WebKit. La descarga de Chromium recibió HTTP 403. El navegador WebKitGTK disponible tampoco pudo abrir una pantalla. Los dos intentos con Playwright terminaron antes de cargar la aplicación. No se generaron capturas. JavaScriptCore por sí solo no representa la página.

Queda comprobar el recorrido en portátil, el teclado y el foco, el tamaño del texto, la presentación real de MathML y SVG, el acceso a la calculadora, el cambio de idioma, la persistencia del navegador, el intercambio de JSON y la ausencia de peticiones externas y errores de página. Para hacerlo con Playwright y los navegadores instalados, ejecutar la serie de regresión de [F1](../F1/README.md) y, en particular, las comprobaciones ampliadas.

```sh
python tests/i6.py --engine chromium --screens validacion/F2/capturas
python tests/i6.py --engine webkit --screens validacion/F2/capturas
```

La prueba de aula queda para el final del proyecto.
