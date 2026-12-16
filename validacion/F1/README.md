# F1 · Auditoría integral de Level Up · Logaritmos

**Dictamen del 16 de diciembre de 2026 — Pasar a F2 y aplazar la publicación definitiva.** Las respuestas de referencia y el recorrido fundamental funcionan en la muestra. Tres fallos de prioridad alta afectan a la autonomía que se atribuye al alumno. Falta validar la interfaz en navegadores reales.

Se auditó [logaritmosMYP5.html](../../logaritmosMYP5.html) de [I6, d27deac](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/commit/d27deac00e88163b2a3cae1c13ff4b6b76075355) con el diseño aprobado en ESPECIFICACION.md y DESTREZAS.md. El identificador Git del HTML es `180d98f20b593ba0ae63297186f5757e1fe50e3c`. F1 añade este informe, el [registro de ejecución](resultados.txt) y dos pruebas. El HTML, el esquema v8, la clave `levelup.logarithms`, el diseño y los materiales originales se conservan.

## Qué indica el progreso del alumno

Un recorrido sin errores, con respuestas calculadas fuera del motor, llegó a **23 de 23 fundamentales consolidadas y cinco sellos** tras 121 actividades, sin ampliaciones. Es un recorrido posible, no una cuota de ejercicios. Al añadir las ampliaciones, incluida 4.3, se alcanzaron 196 registros y el estado volvió a superar la validación. En 6.4 se usaron tres expedientes distintos, con reflexión de prueba y autorrevisión. Se comprobó la secuencia de pasos, sin valorar la calidad de la redacción.

En la práctica ordinaria, la orientación general preservó la autonomía. Una pista específica, la solución y una respuesta errónea seguida de corrección la impidieron. Los problemas más graves aparecen al salir de una actividad, cambiar de modalidad o reunir varias respuestas en una entrega. **Hay que conservar los puntos matemáticos legítimos al corregir la atribución de autonomía.**

Los cinco sellos y las huellas son indicadores locales de aprendizaje. Según la sección 6 de la especificación, esta versión excluye el canje externo. F1 no ha incorporado ni validado códigos de recompensa.

## Prioridades para F2

Alta implica que puede acreditarse un dominio que el alumno no ha demostrado. Media afecta a la orientación, a la recuperación de dificultades o a una función prevista. Baja corresponde a ajustes de uso o presentación. Los diez primeros casos tienen una reproducción en el motor o en el marcado generado. Los dos últimos proceden de inspección estática.

| ID | Prioridad | Dónde | Problema y criterio de cierre |
|---|---|---|---|
| F1-01 | Alta | Simulacro y práctica | La solución consultada durante una pausa permite obtener autonomía. Conservar puntos y excluir esa evidencia. |
| F1-02 | Alta | 3.4 y simulacro | Una entrega concede dos niveles. Exigir otra actividad independiente posterior para consolidar. |
| F1-03 | Alta | 1.4 · Tus actividades | El título revela la clasificación. Usar títulos neutros antes de responder. |
| F1-04 | Media | 1.3 tras simulacro | Al repetir se anuncia una evidencia inexistente. Comparar el mensaje con el evento actual. |
| F1-05 | Media | Importación v7 y repaso | Un error antiguo queda pendiente tras superarlo. Fijar su posición temporal al migrar. |
| F1-06 | Media | 1.1 · Aprender | Tres ejemplos de teoría resuelven ejercicios de reserva. Cambiar automáticamente los datos del ejemplo. |
| F1-07 | Media | Repaso inteligente | Tras mostrar la solución se pierde la oportunidad de probar otra similar. Ofrecer un ejercicio equivalente. |
| F1-08 | Media | Repaso de examen | Aparece una actividad sin la etiqueta Examen. Unificar etiqueta y filtro por actividad. |
| F1-09 | Media | Herramientas | Falta la calculadora global prevista. Añadir acceso con los permisos definidos. |
| F1-10 | Baja | Reto global | Una aplicación inicial se presenta como desafío autónomo. Preferir la variante de transferencia. |
| F1-11 | Baja | Idioma | Se pueden perder las opciones de una sesión aún sin iniciar. Conservarlas al traducir. |
| F1-12 | Baja | Formularios | El borde sobre blanco tiene contraste 2,64 a 1. Reforzar el límite de los campos y comprobarlo en pantalla. |

## Evidencia y pruebas de aceptación

Cada caso parte de un perfil nuevo salvo que se indique lo contrario. Las posiciones de las preguntas corresponden al primer simulacro. Los nombres de función permiten localizar el código en la versión auditada. Los escenarios invocan el motor con entradas controladas y eventos simulados. Las rutas descritas sirven también para repetirlos en la interfaz.

### F1-01 · La solución de una pregunta en pausa

1. Iniciar un simulacro, volver a la preparación y salir al inicio sin entregar.
2. En 1.3, elegir «A logaritmo · exponente». Pedir las tres ayudas de $3^x=9$ y dejar abierto el borrador sin responder.
3. Reanudar el simulacro. En la primera conversión escribir $3$, $9$, $x$ para formar $\log_3 9=x$. Entregar el resto en blanco.

Se reciben 0,50 puntos y una evidencia independiente. Ambas actividades tienen la clave `convert.log:3/1:9/1:2`. La selección inicial mediante `seenMath` evita exposiciones previas, pero `timeline` omite el borrador con solución visto después de preparar el simulacro.

**Cierre.** Al entregar, registrar por pregunta si hubo ayuda específica, solución, error o trabajo previo con los mismos datos. Mantener el 0,50 y excluir la evidencia afectada. Repetir con una pista general, con otros datos y tras recargar. Consultas posteriores a la entrega deben dejar intacto el historial. No hace falta impedir las pausas.

### F1-02 · Una sola entrega consolida 3.4

Resolver sin ayuda «Valores conocidos» y «Corregir errores» de 3.4. Sigue «En desarrollo» porque faltan variantes. Enviar el primer simulacro con solo las tres primeras operaciones correctas. Las respuestas de prueba son cálculos separados $(3,2,5)$, producto $(10,1000,3)$ y cociente $(3,9,2)$.

Se obtienen 1,50 puntos y el nivel pasa directamente de 1 a 3. `timeline` registra una fila por pregunta y `mastery` permite que una fila posterior de la misma entrega consolide. Se interpreta la entrega como un único momento de evaluación, según la sección 4 y el comentario de `timeline`. El orden de las preguntas en el informe no demuestra práctica posterior.

**Cierre.** Mantener los 1,50 puntos y la cobertura completa. Agrupar las evidencias de la entrega para que el nivel quede en «Autónomo». Otra instancia independiente posterior debe consolidar. Si ya era autónomo antes de entregar, permitir que el simulacro consolide.

### F1-03 · La respuesta figura en el nombre del borrador

Abrir en 1.4 el ejercicio que pide clasificar $\log_0 3$. Volver a «Ver recorrido» antes de responder. En «Tus actividades», `skillPage` muestra «Base inválida» junto al ejercicio y «Reanudar». Elegir esa respuesta al volver produce una evidencia independiente. El mismo patrón de título afecta a «Argumento inválido».

**Cierre.** Presentar «Existencia del logaritmo» y la expresión en los borradores. Mezclar bases y argumentos en la comprobación autónoma, reservando las etiquetas que dan la respuesta para orientación o revisión. Comprobar ambos idiomas y que los títulos accesibles tampoco revelen la solución.

### F1-04 · La repetición se anuncia como nueva

Completar primero la conversión de F1-01 en el simulacro sin ayudas. Después elegir esa variante en 1.3. `choose` vuelve a ofrecer $3^x=9$. Tras resolverla se lee «Evidencia independiente registrada». El motor conserva correctamente una sola evidencia. El mensaje de `feedback` encuentra la primera respuesta correcta al buscar cualquier evento con esa clave.

**Cierre.** Priorizar datos inéditos y vincular el mensaje al intento actual. Una repetición voluntaria debe figurar como práctica, con el contador estable antes y después de recargar.

### F1-05 · La dificultad antigua reaparece al migrar

En un perfil de prueba con estructura v7, dejar un error sin terminar al responder 999 a $3^x=27$. Importarlo en v8 y comenzar un repaso de examen de cinco actividades. Resolver $2^x=32$ con 5 sin ayuda. La variante `1.1.positive` permanece pendiente y falta «Reparador de errores». El mismo tipo de reparación funciona con un error nuevo de v8.

Al no existir fecha del primer error en v7, `timeline` usa la longitud actual del trabajo completado. Al crecer la lista, el error también se desplaza. Esta prueba usa un estado mínimo reconstruido. La prueba separada de 72 registros sí se genera con el HTML anterior de I5.

**Cierre.** Fijar el error pendiente en el momento conocido de la migración. Evitar conceder huellas retroactivas sin evidencia. Verificar reparación, exportación, recarga y ausencia de duplicados.

### F1-06 · La teoría resuelve parte de la reserva de 1.1

Elegir «Aprender» en la misma variante y solicitar las tres ayudas en cada actividad anterior para pasar a datos nuevos. Se detectaron tres coincidencias del ejemplo de teoría con el ejercicio en curso.

| Variante | Posición | Ejercicio | Dato que ya aparece en la teoría |
|---|---:|---|---|
| Exponente fraccionario | 10 | $64^x=8$ | $64^{1/2}=8$ |
| Exponente positivo | 14 | $6^x=36$ | $6^2=36$ |
| Exponente cero | 11 | $12^x=1$ | $12^0=1$ |

**Cierre.** Comparar el ejemplo con el ejercicio antes de mostrarlo y elegir otros datos si coinciden. Volver a probar tras agotar el banco inicial. Leer la teoría debe seguir siendo gratuito.

### F1-07 · Se pierde la práctica análoga en el repaso

En el primer repaso de examen de cinco actividades, revelar la solución de la primera y pulsar «Siguiente actividad». Se pasa de exponentes positivos de 1.1 a fracciones de 2.1. En una sesión, `forward` sigue el plan de `advanceRun` sin ofrecer otra instancia de lo que acaba de costar.

**Cierre.** Ofrecer «Probar otra parecida» con datos nuevos y permitir también continuar. Probar el último ejercicio, la salida anticipada y la reanudación. Evitar que la actividad resuelta con ayuda adquiera crédito independiente o que se alargue la sesión sin avisar.

### F1-08 · El filtro y la etiqueta de examen discrepan

En un primer repaso de examen de diez actividades aparece en sexto lugar «Potencias de 10» de 2.3. La familia `precision.ten` entra por una excepción en `inReview` y lleva las etiquetas Temario y Proyecto. El alumno no puede deducir por las etiquetas por qué aparece en ese filtro.

**Cierre.** Contrastar los cálculos concretos con la tabla del simulacro. Marcar solo las instancias examinables o seleccionar las equivalentes ya etiquetadas. Preservar el resto de 2.3 y comprobar la coherencia de las diez actividades en ES y EN.

### F1-09 · Calculadora en Herramientas

La vista global de `other('tools')` presenta la tabla, ejemplos, enlaces a 5.2 y 5.3 y un texto sobre la calculadora. Las únicas acciones detectadas son volver al inicio y abrir esos dos laboratorios. El diseño prevé también una calculadora en la caja global. La incidencia se limita a ese acceso.

**Cierre.** Reutilizar la calculadora de potencias, logaritmo decimal, neperiano y cambio de base. Mantener las restricciones del simulacro, el cálculo exacto y los expedientes archivados. No modificar la respuesta en curso al consultar una herramienta.

### F1-10 · Dificultad del reto global

En un reto fundamental nuevo, avanzar por las cinco primeras actividades revelando sus soluciones. La sexta es `world.level` con parámetro 0 y `transfer=false`, aunque se presenta como «Demostrar lo que sabes · Autónoma». El selector del reto, `freshReview`, toma la primera disponible. La ruta ordinaria de `chooseWorld` da preferencia a los datos del nivel elegido.

**Cierre sugerido.** Priorizar la transferencia cuando haya una instancia nueva disponible y ajustar el rótulo si se utiliza una inicial. Se mantienen los seis temas previstos. Es una recomendación de dificultad.

### F1-11 · Preferencias antes de comenzar una sesión

Por inspección, al cambiar de idioma el controlador conserva `#variant` y vuelve a generar los controles de preparación con los valores iniciales. Falta confirmar en navegador si se restablecen «Examen», cinco actividades y la ampliación desmarcada.

**Prueba de cierre.** Elegir «Fundamental + Extra», diez actividades y la ampliación del reto, cambiar a inglés y volver a español. Comprobar los tres controles antes de comenzar y la configuración efectiva al iniciar cada modalidad. No se observó pérdida de respuestas de un simulacro ya iniciado en la prueba de motor.

### F1-12 · Contraste de los campos

Sobre blanco, el cálculo de luminancia relativa da 14,28 a 1 para el texto principal, 6,32 para el secundario, 7 para el morado y 4,85 para el verde del foco. El borde `#a798c8` de entradas, selectores y algunas áreas de texto da 2,64 a 1. Son pares de colores del CSS, sin medición de pantalla.

**Prueba de cierre.** Tomar 3 a 1 como objetivo mínimo de diseño para distinguir el campo del fondo. Verificar los fondos reales, el foco por teclado y los estados de error con texto grande. No se emite una certificación de accesibilidad.

## Cobertura matemática y técnica

[tests/f1.py](../../tests/f1.py) reutiliza las funciones de cálculo de las pruebas de I2a a I5. Reconstruye respuestas a partir de parámetros, expresiones MathML, tablas y coordenadas SVG, según la familia. [tests/f1.cjs](../../tests/f1.cjs) ejecuta el JavaScript del propio HTML con elementos de interfaz y almacenamiento simulados. Las respuestas se calculan fuera del corrector. Ambas partes comparten los datos de partida de la aplicación, por lo que un error común en el planteamiento podría pasar inadvertido.

| Espacio | Iniciales | Reserva ensayada | Total | Campos objetivos | Respuestas completas aceptadas ES + EN | Alteraciones rechazadas ES + EN |
|---|---:|---:|---:|---:|---:|---:|
| 1 · Descubre los logaritmos | 192 | 0 | 192 | 415 | 384 | 830 |
| 2 · Calcula con precisión | 99 | 60 | 159 | 438 | 318 | 876 |
| 3 · El poder de las propiedades | 63 | 331 | 394 | 2.670 | 788 | 5.340 |
| 4 · Encuentra lo desconocido | 120 | 2.142 | 2.262 | 11.154 | 4.524 | 21.012 |
| 5 · Cambia de perspectiva | 114 | 342 | 456 | 2.688 | 912 | 5.376 |
| 6 · Logaritmos en el mundo real | 108 | 264 | 372 | 2.164 | 744 | 4.328 |
| **Total** | **696** | **3.139** | **3.835** | **19.529** | **7.670** | **37.762** |

- Se probaron **115 familias activas**. La muestra incluye el banco inicial y una selección determinista de la reserva. Las tres coincidencias de teoría del espacio 1 se comprobaron aparte. Los archivos históricos quedaron fuera del recuento de actividades nuevas.
- Para cada respuesta se cambió un solo campo por otra opción o un número incorrecto. Se excluyeron los selectores de procedimientos con estrategias alternativas válidas. Este ensayo no agota los errores posibles ni todas las equivalencias algebraicas.
- Se comprobaron coma y punto decimal, menos Unicode, fracciones equivalentes, cantidades pequeñas, entradas incompletas, separadores mezclados y denominador cero. Se activaron los 32 diagnósticos E01–E32 y se comprobó la presencia de texto en ambos idiomas. Falta revisar con alumnado cómo se interpretan los mensajes.
- Se generaron 54 rutas en cada idioma. En 1.392 fragmentos de «Aprender» se comprobaron etiquetas de campos, identificadores únicos, destinos de referencias ARIA y ausencia de valores de programación sin resolver. Esto no evalúa por sí solo la calidad de la traducción, la pronunciación de las fórmulas o la visibilidad de las etiquetas.
- Se simularon almacenamiento corrupto, cuota agotada y escritura desde otra pestaña. Se detectaron las tres incidencias y se preservaron el dato corrupto y la escritura ajena. La migración del perfil generado con I5 conservó 49 resultados y 23 borradores. No se utilizaron datos de alumnos.
- La ejecución adicional de I6 terminó con **11 líneas PASS**. Incluye 350 variantes de preguntas por idioma, créditos parciales, estrategias, duplicados, respuestas en blanco, totales de 10 y 8,25, historial, revisión, recuperación, importaciones inválidas y ocho simulacros consecutivos con 120 preguntas distintas. Se contrastó la distribución de 3 + 2 + 1,5 + 1,5 + 2 puntos con la rúbrica aprobada. No se realizó una nueva calibración de dificultad con alumnado.

## Reproducción y límites

Desde la raíz del repositorio con historial completo, Python 3.11 o posterior con lxml y Node 20 o posterior, ejecutar lo siguiente sin desactivar las aserciones.

```sh
python tests/f1.py
git show a8a38affbd0b9be9d04e7810a764da889eb43cb8:logaritmosMYP5.html > /tmp/logaritmos-i5.html
node tests/i6.cjs /tmp/logaritmos-i5.html
```

En el registro, `REPRODUCED` **confirma la incidencia**. El proceso termina normalmente para permitir ver todos los hallazgos. En F2 hay que convertir cada criterio de cierre en una aserción positiva y revisar los casos con `NOT REPRODUCED` para descartar que el recorrido haya dejado de alcanzar la situación estudiada.

**Pendiente de navegador.** Se intentaron ambos motores con Playwright. Chromium carecía de `chrome-headless-shell` y WebKit de `pw_run.sh`. El fallo se produjo al iniciar el navegador, antes de cargar el HTML. La inspección del código no encontró referencias de carga externa ni llamadas de red habituales. Quedan sin verificar el tráfico real sin conexión, errores de página, teclado, foco, presentación, interacción con gráficas, descarga del JSON, confirmación de sustitución e importación real entre dispositivos. No se generaron capturas de F1.

Con Playwright y sus navegadores disponibles, ejecutar el siguiente conjunto desde una copia con acceso a los commits históricos que usan las pruebas de migración. Revisar cualquier expectativa de etapas anteriores frente al diseño actual.

```sh
python tests/i1.py
python tests/i1.py --webkit
python tests/i1.py --file
for suite in i2a i2b i3a i3b i4 i5; do python "tests/$suite.py"; done
python tests/i2b.py --webkit
python tests/i6.py --engine chromium --screens validacion/F2/capturas
python tests/i6.py --engine webkit --screens validacion/F2/capturas
```

### Recorridos de aceptación antes de publicar

| Perfil simulado | Recorrido de comprobación en portátil | Señal que debe observarse |
|---|---|---|
| Quiere repasar rápido | Elegir diez actividades de examen, cambiar de idioma y terminar antes | Filtro coherente, controles conservados y borradores recuperables |
| Conoce la teoría y falla al calcular | Equivocarse, corregir con apoyo y resolver datos nuevos | Crédito de práctica primero y huella de reparación después, una sola vez |
| Duda del procedimiento | Usar dos estrategias válidas en operaciones y repasar el informe | Puntuar por separado procedimiento y resultado, con desglose exacto |
| Lee poco y avanza deprisa | Volver al recorrido de 1.4, pausar el simulacro y consultar una solución | Títulos neutros y separación entre puntos y autonomía |
| Necesita ayuda frecuente | Abrir las tres ayudas, probar un ejercicio análogo y reanudar tras exportar | Sin bloqueo, sin pérdida del trabajo y con oportunidad real de demostrar autonomía |

La prueba en clase queda para el final del proyecto. Antes de publicar conviene cerrar las tres incidencias altas, repetir la regresión específica de las medias y completar la validación real en ambos navegadores. Las mejoras de presentación se pueden comprobar en esa misma pasada.
