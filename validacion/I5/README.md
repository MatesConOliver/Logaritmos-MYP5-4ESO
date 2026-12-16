# I5 · Espacio 6 — Logaritmos en el mundo real

**Entrega para revisión docente** · [HTML autocontenido](../../logaritmosMYP5.html) · [Pruebas I5](../../tests/i5.py) · [Capturas](capturas/)

Rama `chatgpt/i5-logaritmos-mundo-real`, desde `main` en `074f9d1839dd4871dba347bf0c6a65c992e645db`. Se activan las cuatro destrezas del espacio 6. Están disponibles las 23 fundamentales. Se mantienen aparte 4.3 y las ampliaciones de destrezas mixtas. I6 sigue pendiente.

## Correcciones finales R5–R6

**R5 · Intensidad.** En las ocho transferencias se conserva la expresión exacta hasta dividir por 0,25. En `n = 8`, (10⁻¹² · 10<sup>−0,7</sup>) / 0,25 ≈ 7,981 × 10⁻¹³ W/m². En `n = 11` se obtiene 7,981 × 10⁻⁷ W/m². Los dos resultados 7,980 con esos exponentes reciben E10. Se comprobaron en ES y EN las cuatro cifras significativas, la admisión de mayor precisión y el rechazo de valores fuera de tolerancia. [Solución y aviso de redondeo](capturas/R5-intensidad.png)

**R6 · Archivo.** Los seis expedientes históricos cubren las cinco etapas. En las tres intermedias se eliminó el acceso a la calculadora ausente. Se comprobó el foco de la calculadora en actividades activas, la lectura de respuestas y borradores y la apertura de series corregidas vacías. Tras recargar, los 72 registros originales y el dominio se conservaron con `levelup.logarithms` v7. [Archivo en Representa](capturas/R6-archivo-intermedio.png)

La suite completa `python -u tests/i5.py --final-screens validacion/I5/capturas` obtuvo **19 bloques PASS** en Chromium 156.0.8078.79 sin conexión, sin errores de página ni solicitudes externas. Esta opción genera únicamente las dos capturas de R5 y R6.

## Revisión docente R1–R4

Se reprodujeron los cuatro problemas con el [HTML de partida](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/blob/5f86589afe6dc407f59c0f1f104368d87b24f61f/logaritmosMYP5.html). La prueba carga esa versión desde Git antes de comprobar la nueva. Se consultaron las decisiones de ESPECIFICACION y DESTREZAS. Se mantiene la rama de I5, pendiente de revisión docente.

### R1 · Acumulados y ritmo

Las series 1, 3, 5, 7, 9 y 11 restaban casos. La primera terminaba en 160 → 210 → 190 y el modelo daba −20 casos nuevos. Ahora el generador suma incrementos y la primera serie es **10, 20, 40, 160, 210, 230**. El último día se registran **20 casos nuevos**. El acumulado aumenta aunque el factor diario baja de 210/160 ≈ 1,313 a 230/210 ≈ 1,095.

El oráculo comprueba las seis series iniciales y las seis de reserva. Verifica tiempos crecientes, recuentos enteros, incrementos no negativos, cambios de pendiente, factores por unidad de tiempo y coincidencia con la conclusión. Hay series donde sube el último factor y otras donde baja. Entre los días 2 y 4, el factor total es 160/40 = 4 y el diario es √4 = 2.

[Serie inicial](capturas/12-casos.png) · [Diferencias y factor diario](capturas/R4-casos.png) · [Conclusión tras redactar](capturas/R1-conclusion.png)

### R2 · Interpretación de los dos paneles

Con el porcentaje calculado a partir de la tabla y copiando la letra del enunciado se superaba Representa en **49 de 60** series, incluidas las **20 transferencias**. Se reprodujo también el recorrido recomendado hasta autonomía y consolidación.

Ahora se conserva el campo de posición y se pide en una única selección el panel que separa igual los factores iguales y el valor que señala allí un rombo. Hay un rombo en cada panel. La marca se lee en vertical salvo en sonido, donde se lee en horizontal. Su descripción accesible identifica la posición entre las marcas principales. El oráculo lee los ejes y las coordenadas del SVG. Comprueba que ninguna letra sola supera esta etapa y que solo se acepta una combinación de panel y lectura por serie.

| Serie | Destino A, log A | Destino A, log B | Destino B, log A | Destino B, log B |
|---|---:|---:|---:|---:|
| Todas | 15 | 15 | 15 | 15 |
| Transferencias | 5 | 5 | 5 | 5 |

Cada tema cubre las cuatro combinaciones en sus cuatro transferencias. Se varían el sentido de las comparaciones, el tramo de pendiente constante, las referencias de sonido y los tiempos consultados. Las respuestas de análisis varían dentro de cada tema. La prueba contrasta 240 SVG de construcción y análisis, con datos sin redondear.

Se probaron los 60 destinos en cada resolución, con coordenadas de clic redondeadas al píxel. La distancia mínima desde el punto solicitado hasta otra observación fue de 26,8 px en ambas. Se apartó un rombo que rozaba la etiqueta 28. Se verificaron las marcas, el acceso con teclado, la entrada numérica y el ratón.

[Transferencia con destino lineal A](capturas/R2-lineal.png) · [Destino logarítmico B y lectura explicada](capturas/R2-log.png) · [Eje horizontal de intensidad](capturas/18-eje-sonido.png)

### R3 · Redondeo escolar

La tolerancia anterior admitía las dos centésimas adyacentes en los doce empates. En bacterias con `n = 8` mostraba 1769,62. Se calculan las potencias racionales con enteros y se comparan fracciones antes de redondear. En el empate se elige la centésima que se aleja de cero. La respuesta corregida, la evaluación y la explicación coinciden. El oráculo independiente usa `Fraction` y verifica también el rechazo de la centésima inferior.

| Familia | Índices n en orden | Valor exacto → respuesta a centésimas |
|---|---|---|
| Bacterias | 5, 8, 12, 16 | 3796,875 → 3796,88 · 1769,625 → 1769,63 · 2909,125 → 2909,13 · 4412,625 → 4412,63 |
| Bacterias | 18, 20, 22 | 5315,875 → 5315,88 · 6328,125 → 6328,13 · 7455,375 → 7455,38 |
| Visualizaciones | 3, 9, 13 | 1443,065 → 1443,07 · 2649,455 → 2649,46 · 3684,715 → 3684,72 |
| Visualizaciones | 17, 21 | 4924,935 → 4924,94 · 6387,395 → 6387,40 |

Se probaron coma y punto, valor exacto, mayor precisión, fracciones, notación científica, intensidades pequeñas y periodos enteros. Las soluciones con base e muestran la expresión que se usa internamente y una aproximación adaptada al idioma.

[Empate con 650 · 1,65²](capturas/R3-empate.png) · [Reconstrucción con base e en inglés](capturas/R4-algas-en.png)

### R4 · Ayudas de Nova

La tabla del vídeo daba la fórmula general sin sustituir sus cifras. En sonido se pedía I₂/I₁ para las filas 4 y 3. La solución de crecimiento natural podía mostrar 796.4143124397409 en español.

La tercera ayuda desarrolla la etapa actual en ES y EN. El vídeo muestra 500/100 = 5, 50000/40000 = 1,25 y log₁₀(500) ≈ 2,699. Sonido identifica las filas mediante I[4] / I[3]. Las ayudas incluyen diferencias, porcentajes restantes, vida media, intensidad, cambios de nivel, posición en ambos tipos de escala y relación entre factor y pendiente. En las transferencias se muestra cómo recuperar el dato inicial cuando se solicita. Por ejemplo, Q(1) = Q₀ · eᵏ implica Q₀ = Q(1) / eᵏ.

Se verificaron los textos de las ayudas por etapa y en los dos idiomas. La conclusión modelo se muestra tras redactar y solicitar la comparación. La orientación general conserva la independencia. La pista específica, la solución o un error matemático convierten la serie en práctica con apoyo.

[Vídeo](capturas/R4-video.png) · [Filas de sonido](capturas/R4-sonido.png) · [Análisis](capturas/14-analisis-video.png)

### Recuperación y dominio

Se mantienen `levelup.logarithms` y v7. El HTML anterior generó una partida de prueba con las 60 investigaciones y 12 redondeos ya acreditados. Se contrastaron datos, etapas, respuestas, reservas, selecciones, ayudas, errores, borradores, autorrevisión, eventos, autonomía y consolidación después de cargar y recargar. Se conserva el crédito de las respuestas aceptadas por el criterio anterior.

Las investigaciones nuevas tienen claves propias. Las seis series con descensos quedan en un archivo de solo lectura con acceso a una actividad corregida, sin trasladar respuestas a otras cifras. Los demás expedientes se reanudan con sus datos. Si Representa ya estaba superada se conserva. Si solo había una letra en el borrador, se solicita completar la lectura sin penalizar esa letra.

[Archivo de una serie incoherente](capturas/R1-historico.png) · [Borrador y autorrevisión v7 recuperados](capturas/R2-recuperacion-v7.png)

### Regresiones de la revisión

Chromium 156.0.8078.79 sin conexión a 1280 × 800 y 1366 × 768. Se comprobaron 372 actividades, 2 164 campos, 49 grupos de opciones, 38 vistas por idioma y tamaño de texto en cada resolución, cinco secuencias de dominio de 6.4 y separación de ampliaciones. Sin errores de página ni solicitudes externas en I5. Los recuentos indican líneas PASS.

| Ejecución | Resultado | Bloques |
|---|---|---:|
| `python -u tests/i1.py` | PASS | 20 |
| `python -u tests/i2a.py` | PASS | 17 |
| `python -u tests/i2b.py` | PASS | 14 |
| `python -u tests/i3a.py` | PASS | 19 |
| `python -u tests/i3b.py` | PASS | 17 |
| `python -u tests/i4.py` | PASS | 18 |
| `python -u tests/i5.py --revision-screens validacion/I5/capturas` | PASS | 17 |

La opción `--revision-screens` actualiza solo las ocho capturas afectadas y añade diez evidencias. La reproducción necesita el historial de Git de las dos versiones de partida. La prueba es automatizada con datos simulados. La apertura por `file://` y WebKit se reservan para la auditoría final.

## Contenido y decisiones

| Destreza | Variantes | Evidencia y exploración |
|---|---|---|
| 6.1 · Examen y Proyecto | `level`, `intensity`, `factor`, `double` | Nivel, intensidad, factor, diferencia y comparación de dos ajustes. El laboratorio pide predecir el incremento, cambiar el nivel inicial y comparar con la lectura anterior. Sin audio. |
| 6.2 · Temario y Proyecto | `bacteria`, `views`, `interest`, `algae` | Elegir un modelo, identificar el factor o reconstruir el inicio, calcular el tiempo continuo y comprobar el umbral en dos periodos consecutivos. Modelos con base a y con base e. |
| 6.3 · Temario y Proyecto | `amount`, `time`, `loss`, `half` | Cantidad, umbral por ciclos, tiempo con e, pérdida y resto, vida media directa e inversa. El laboratorio parte de 100 unidades y admite tiempos intermedios. |
| 6.3 · Solo Extra | `cooling` | La diferencia respecto del ambiente determina la evolución. Se pide un instante o un intervalo definido por dos temperaturas y su duración. |
| 6.4 · Temario y Proyecto | `cases`, `video`, `decay`, `micro`, `sound` | Cinco investigaciones con datos matemáticos simulados. Cada una incluye comprensión, tabla editable, construcción gráfica, análisis, conclusión y autorrevisión. |

El banco tiene **108 instancias iniciales y 264 de reserva**. Las 13 variantes de 6.1–6.3, incluido el Extra, tienen 6 iniciales y 18 de reserva cada una. Los cinco expedientes tienen 6 series iniciales y 6 de reserva por tema. La clave incorpora el contenido matemático y la familia. Cambiar de idioma o revisar una solución conserva la identidad de la actividad.

Aprender muestra una idea, un ejemplo distinto y orientación. Practicar retira las indicaciones y permite consultar la teoría. Demostrar prioriza transferencias, como recuperar la cantidad inicial de una lectura posterior, interpretar un sensor que mide cada dos horas o deducir una vida media. Se reutilizan el banco, el evaluador, las tres ayudas de Nova, la calculadora, el motor SVG, la navegación y el registro de evidencias. El espacio enlaza la tarea D.6 de transformación de datos. El explorador, el comparador de escalas y la tabla de propiedades siguen en Herramientas.

### Precisión y diagnósticos

- Para cantidades y tiempos aproximados se piden dos decimales. Los cálculos de tabla y análisis indican tres cuando procede. Se acepta mayor precisión con un margen de media unidad de la última posición solicitada y el criterio de empate descrito en R3. La posición gráfica admite ±2,5 puntos porcentuales.
- Las intensidades y factores de sonido exigen cuatro cifras significativas o más. El margen depende del orden de magnitud. Se comprueba positividad, incluida la de intensidades inferiores a la referencia. Se admiten coma o punto, menos Unicode, fracciones y notaciones como `1e−13`, `1 × 10^−13` y `10⁻¹³`. La referencia habitual es 10⁻¹² W/m². Algunos ejercicios identifican expresamente otra referencia del instrumento.
- Los periodos completos se comprueban exactamente. Solo se corrige el ruido numérico junto a un entero antes de tomar el techo. Para 2 000 € al 4 % hasta 3 000 €, el cruce continuo es aproximadamente 10,34 años. Tras 10 años hay 2 960,49 € y tras 11 hay 3 078,91 €. Para 500 · 1,4ᵗ = 10 000, el cruce es aproximadamente 8,90 h y la primera lectura horaria válida es la novena.
- Se reutilizan E08–E10, E17 y E20 para base, despeje y cálculo. E21–E23 cubren factores y regularidad. E24–E27 permanecen en las actividades comunes de inversas, escalas y transformación. I5 aplica E25 en la colocación y enlaza D.6 para la positividad y la precisión interna. E28 distingue intensidad y dB, E29 pérdida y resto, E30 vida media, E31 tiempo y observación, y E32 límites de extrapolación. Hay mensajes propios para unidades, lectura, dominio y temperatura. Un campo vacío o de formato incompleto no se registra como fallo matemático.

### Expedientes y dominio

La tabla y los gráficos parten de los mismos datos. En los cuatro primeros temas se compara el eje vertical lineal con el logarítmico. Los tiempos se sitúan por su valor numérico. Con duraciones distintas se usa el factor por unidad de tiempo (Q₂/Q₁) elevado a 1/Δt. En sonido se cambia la escala de la intensidad horizontal y se mantienen lineales los dB, incluidos el cero y los negativos. El alumno coloca un punto que falta mediante ratón o porcentaje y puede explorar puntos con Tab e Intro. Las etiquetas redondeadas no alimentan la geometría.

Se registra un expediente al completar los cuatro pasos objetivos, redactar, comparar con el ejemplo y autorrevisar cuatro aspectos. El borrador sigue editable durante la revisión. El ejemplo de conclusión no modifica las ayudas. Los criterios A, C y D orientan el trabajo y no se asigna nota MYP ni se evalúa semánticamente el texto.

En `mastery()` se distinguen la clave de la serie y el tema. La autonomía requiere dos temas terminados y al menos uno independiente. En ese momento se fija la pareja acreditada en la reconstrucción cronológica. La consolidación exige una resolución independiente posterior de otro tema. Si todos se terminaron con apoyo, una serie nueva permite acreditar independencia y después otra de un tema ajeno a la pareja permite consolidar. Repetir una clave no añade crédito. Los errores posteriores no degradan el estado.

Se probaron dos temas con apoyo, uno independiente y otro con apoyo, dos independientes, tercero con apoyo e independiente, repetición, varios intentos con ayuda, los cinco con apoyo y recuperación posterior. Una orientación general conserva la independencia. Una pista específica, la solución o un fallo matemático la anulan en esa serie.

### Persistencia

Se mantiene `levelup.logarithms`. La migración explícita de v6 a v7 añade el estado de ambos laboratorios. Los nuevos registros de investigación guardan la clave de datos, el origen de reserva cuando procede, la etapa, respuestas, posición y selecciones gráficas, calculadora, ayudas, error, borrador, lectura del modelo y comprobaciones de autorrevisión. Al cargar se reconstruyen los datos y se comprueban clave, respuestas, etapa y orden de finalización. Las evidencias se derivan de los registros.

La prueba abrió el HTML real del SHA de partida y generó 12 registros de los espacios anteriores, con cinco finalizaciones y siete borradores de reserva. Contrastó los registros, el orden, la ruta pendiente, las preferencias y los laboratorios tras migrar. También probó recarga, cambio de idioma sin traducir el texto libre, exportación, restauración y siete importaciones incompatibles sin pérdida de la partida existente.

## Ejecución y resultados de la entrega inicial (antes de R1–R4)

Chromium **156.0.8078.79** con Playwright en modo sin conexión. HTML servido desde memoria. Los recuentos de la tabla son líneas PASS de cada ejecución, no cantidades de ejercicios. Para reproducir, ejecutar desde la raíz con el historial Git de las versiones anteriores disponible.

| Comando | Resultado | Bloques PASS |
|---|---|---:|
| `python -u tests/i1.py` | PASS | 20 |
| `python -u tests/i2a.py` | PASS | 17 |
| `python -u tests/i2b.py` | PASS | 14 |
| `python -u tests/i3a.py` | PASS | 19 |
| `python -u tests/i3b.py` | PASS | 17 |
| `python -u tests/i4.py` | PASS | 18 |
| `python -u tests/i5.py --screens validacion/I5/capturas` | PASS | 11 |

El oráculo de Python calculó respuestas a partir de los datos de las **372 instancias** y contrastó **2 164 campos**. Se comprobaron entradas erróneas y vacías, y variación de la posición correcta en 49 grupos de selección. Se verificaron 240 SVG de las etapas de construcción y análisis, con coordenadas reales, puntos ausentes y ejes. Los cinco expedientes se recorrieron de principio a fin. Se revisaron 38 vistas de actividad o etapa en ES y EN, con tamaño normal y ampliado, en 1280 × 800 y 1366 × 768. Se comprobaron etiquetas, desbordamiento, contraste de combinaciones de colores, foco, ratón y teclado. Sin errores de página ni solicitudes externas en la ejecución final.

Se corrigieron durante la validación la desaparición de un punto en el extremo de la escala por coma flotante, la proximidad de etiquetas junto al origen y la distinción entre tema e instancia al calcular dominio. La regresión de dominio de I1 se conservó.

**Ajustes de regresión.** I1 comprueba las entradas activas del espacio 6. I2a, I3a e I3b esperan el esquema v7 y, cuando comparan estados completos, los nuevos laboratorios iniciales. I4 espera 23 destrezas activas y añade los laboratorios a las comparaciones de migración, conservando el control de versión de los originales. I2b se ejecutó sin cambios.

## Revisión pedagógica simulada

Estos recorridos se simularon sobre el HTML. No participaron estudiantes reales.

| Perfil | Recorrido y observación |
|---|---|
| Empieza desde cero | Predijo el cambio de nivel y repitió el factor con otro nivel inicial. La lectura anterior permite comparar ambos incrementos. |
| Conoce fórmulas pero duda al elegir | Comparó dos duplicaciones y ensayó la selección de modelo. La orientación distingue dato, incógnita y unidad. Se añadieron tareas de reconstrucción desde una lectura posterior. |
| Confunde factores y porcentajes | Introdujo 0,75 como factor al perder el 75 %. E29 dirige la atención al complemento y permite corregir y practicar con datos nuevos. |
| Intenta terminar sin interpretar | Probó avanzar sin completar la gráfica, la reflexión y la revisión. La evidencia objetiva es obligatoria. Se variaron la gráfica de colocación y las preguntas sobre los intervalos. |
| Necesita ayudas frecuentes | Completó temas con apoyo, repitió con nuevas series y recuperó autonomía y consolidación. Ver el ejemplo tras redactar conserva el crédito matemático. |

## Fuentes y límites

Se consultaron los dos documentos aprobados de Diseño, en especial P1c, las fichas de aplicaciones, el examen formativo, el mini-proyecto, el proyecto, las rúbricas docentes ES/EN y la coevaluación. Los originales de MathBits y de los saberes de Aragón no figuraban en las referencias disponibles. Se utilizó la síntesis curricular aprobada. No se modificaron Diseño ni Referencias.

Las series son finitas. Los modelos son hipótesis matemáticas y no se realizan pronósticos sanitarios. El guardado depende del navegador y del origen. Quedan para la auditoría final WebKit y la apertura directa mediante `file://`. La entrega se limita a I5, sin simulacros, repaso inteligente ni logros completos.

## Capturas de Chromium

Las capturas son de página completa con ancho de portátil. Algunas incluyen el contenido que se ve al desplazarse verticalmente.

| Recorrido | Evidencias |
|---|---|
| Navegación y sonido | [01 Espacio 6](capturas/01-espacio.png) · [02 Laboratorio](capturas/02-sonido.png) · [03 Error y ayuda](capturas/03-error-duplicacion.png) · [04 Duplicaciones](capturas/04-duplicacion.png) |
| Crecimiento | [05 Interés](capturas/05-interes.png) · [06 Periodos](capturas/06-periodos.png) · [07 Transferencia EN](capturas/07-transfer-en.png) |
| Decrecimiento | [08 Pérdida](capturas/08-perdida.png) · [09 Vida media](capturas/09-vida-media.png) · [10 Enfriamiento Extra](capturas/10-enfriamiento.png) |
| Investigación | [11 Selector](capturas/11-expedientes.png) · [12 Casos](capturas/12-casos.png) · [13 Tabla recuperada EN](capturas/13-tabla-recuperada-en.png) · [14 Análisis del vídeo](capturas/14-analisis-video.png) |
| Construcción y reflexión | [15 Borrador previo](capturas/15-borrador.png) · [16 Desintegración](capturas/16-desintegracion.png) · [17 Recuentos](capturas/17-recuentos.png) · [18 Eje de intensidad](capturas/18-eje-sonido.png) |
| Revisión y progreso | [19 Autorrevisión](capturas/19-autorrevision.png) · [20 Autonomía](capturas/20-autonomia.png) · [21 Revisión EN](capturas/21-review-en.png) · [22 Consolidación](capturas/22-consolidacion.png) · [23 Reanudación](capturas/23-reanudacion.png) |
