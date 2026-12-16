# I3b · Encuentra lo desconocido

[HTML autocontenido](../../logaritmosMYP5.html) · [Pruebas de I3b](../../tests/i3b.py) · [Vista del espacio 4](01-espacio.png)

Rama `chatgpt/i3b-encuentra-lo-desconocido`. Base aprobada de `main` en [9e153910e8fa7077ece1be2b4e1f53c97fa6634a](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/commit/9e153910e8fa7077ece1be2b4e1f53c97fa6634a). El cambio se limita al espacio 4 y a su integración en el motor común. Los espacios 5 y 6 siguen pendientes. Se conservan el SVG de Nova, la interfaz de Level Up y el HTML único en español e inglés.

## Qué debe hacer el alumno

Aprender presenta una pregunta, la razón del procedimiento y un ejemplo con otros datos. Practicar añade dos indicaciones. Demostrar retira esas indicaciones y mantiene accesible la teoría. Las tres entradas comparten actividad, corrector y registro. Al avanzar desde Demostrar en este espacio se mantiene la etapa aunque cambie la variante.

| Destreza | Variantes | Evidencia |
|---|---|---|
| 4.1 · Encuentra la incógnita | `exp`, `arg`, `base`, `frac`, `fracBase` | Identificar la posición, el dominio y la conversión directa. Resolver exactamente y revisar la sustitución en las dos escrituras. En una potencia par con base desconocida se pide también la raíz negativa y el motivo del descarte. |
| 4.2 · Despeja el exponente | `exact`, `approx`, `factor`, `model`, `natural` | Elegir un método y construir su expresión. Con factor se clasifica el valor aislado. En el modelo de base e se distingue el argumento del logaritmo del coeficiente por el que se divide. En las aproximaciones se pide sustituir el valor redondeado y comparar los miembros. |
| 4.2 · Extra | `algebraicExponent` | Si el exponente es Z, completar los datos para despejar x mediante (Z + C) / D y comprobar el resultado. |
| 4.3 · Extra completa | `single`, `equal`, `combined`, `invalid` | Determinar la intersección de las condiciones, elegir la transformación y resolver. Verificar el primer argumento. En la cuadrática se exigen las dos raíces, la solución y el valor del primer argumento que invalida la otra raíz. |
| 4.4 · Infinitos caminos | `same`, `different`, `pair`, `general` | Crear tres parejas distintas para cada tipo de ecuación, construir una con alguna coordenada no entera y, por separado, elegir una regla y aplicarla con otras bases y otro objetivo. |
| 4.4 · Extra | `parametric` | Completar las dos potencias con parámetro real p, identificando bases y constante. Aplicarlas al valor de p indicado. Cambia la coordenada a la que se asigna p. |

Cada variante tiene seis actividades iniciales. El banco finito suma **120 iniciales y 2.142 reservas**. La clave combina tarea y datos matemáticos. El índice de reserva permite reconstruirlos, y el idioma y la etapa no cambian la identidad. Las listas de parámetros acotan el tamaño de los números. Las ayudas de Nova mantienen sus tres niveles. La pista específica, la solución o un error matemático impiden acreditar independencia en esa instancia aun después de corregir. La orientación general conserva la posibilidad de acreditarla.

## Decisiones matemáticas

- **Dominio.** Para logₓ 16 = 2, tanto 4 como −4 satisfacen la potencia. La condición de base elimina −4. En log(x + 6) + log(x + 3) = 1 se necesita x > −3. Se admite −1 y se descarta −8. También hay argumentos decrecientes que imponen cotas superiores. Se calcula la frontera como fracción, incluso cuando, por ejemplo, vale −19/3.
- **Métodos y precisión.** En el método de bases comunes se buscan exponentes enteros exactos de una base indicada. Por definición se introduce la base y el argumento. En los cocientes se introducen los datos del numerador y denominador en ese orden. Con e se admite ln, log y definición. Se valida el planteamiento antes de abrir la calculadora en las aproximaciones de las tres etapas. El cálculo exacto permanece sin calculadora. Se conserva el valor interno hasta redondear a las dos o tres cifras decimales pedidas. Para comprobar, se sustituye el valor ya redondeado en el miembro original, con todos sus factores. No se exige igualdad exacta después del redondeo.
- **Parejas abiertas.** Se normalizan enteros, decimales y fracciones con enteros de precisión arbitraria. Se verifican ambas coordenadas positivas y la ecuación original. Para bases b y c con bᵘ = cᵛ se puede comprobar exactamente xᵘ yᵛ = (bᵍ)ᵘ, siendo g el objetivo. La búsqueda usa u y v de 1 a 5, suficientes para las bases relacionadas de estas actividades. La misma base exige igualdad exacta. Para bases distintas se admiten también las aproximaciones decimales según el criterio de R2 detallado más abajo.
- **Errores.** Se reutilizan E02–E07, E09, E10, E13 y E14. E17 señala el factor exterior, E18 vuelve a las condiciones y E19 distingue una pareja incorrecta de otra correcta repetida. El corrector conserva las otras filas. Se pospone la comparación que depende de un redondeo aún incorrecto. En el laboratorio común hay seis casos de este bloque con primer fallo en distintas posiciones, corrección y aplicación a otros datos.
- **Exploración libre.** La investigación A enlaza las parejas propuestas con la tabla y la ventana lineal de la hipérbola. El motor SVG coloca los puntos según las coordenadas reales. La investigación B usa el reparto p y 3 − p. Se necesita un intento numérico antes de presentar la regla. Cada tabla conserva las últimas doce parejas aceptadas. Planifica la resolución presenta seis ecuaciones para seleccionar las decisiones pertinentes, con métodos alternativos cuando proceden. Estas actividades y el laboratorio no aportan dominio.

## Progreso y compatibilidad

El recuento del espacio es de tres fundamentales y el general permanece en 23. La recomendación global excluye los extras. Desde 4.2 se puede seguir directamente a 4.4. Dentro de 4.3, Recomendada recorre las cuatro variantes. Las ampliaciones de 4.2 y 4.4 disponen de registros propios. Para adquirir autonomía se requieren al menos dos actividades independientes y cobertura completa. La consolidación requiere otra evidencia independiente posterior y al menos tres en total. Los errores posteriores no eliminan el dominio.

Se mantiene `levelup.logarithms`. La migración explícita de v4 a v5 añade `paths` para borradores, parejas, planificación y laboratorio. Se comprueba la estructura anterior antes de ampliarla y se validan todos los campos antes de sustituir la partida. La prueba carga una partida generada con el HTML de la revisión aprobada, con idioma, tamaño de texto, navegación, ejercicios anteriores, reservas extra, eventos, ayuda, error, fracción parcial y exploraciones. Compara los registros y los eventos antes y después. Se exporta un JSON, se prueba la recuperación con confirmación y se comprueba que una pareja alterada, un índice cambiado o una versión incompatible no destruyen la partida.

## Pruebas reproducibles

Python 3.12.14, Playwright 1.62.0 y Chromium 156.0.8078.79. Desde la raíz del repositorio con el historial de Git disponible, incluida la revisión `80f0a4b`, ejecutar

```sh
python3 tests/i1.py
python3 tests/i2a.py
python3 tests/i2b.py
python3 tests/i3a.py
python3 tests/i3b.py --screens validacion/I3b
```

| Prueba | Resultado y alcance |
|---|---|
| [I1](../../tests/i1.py) | PASS · Catálogo, navegación, accesibilidad por teclado, almacenamiento y motor común. Se comprueba el selector en 3 y 4 y el estado pendiente a partir del 5. |
| [I2a](../../tests/i2a.py) | PASS · 228 instancias. La migración desde v1 debe terminar ahora en v5. |
| [I2b](../../tests/i2b.py) | PASS · 99 iniciales y 60 reservas. Sin cambios en la prueba. |
| [I3a](../../tests/i3a.py) | PASS · 63 iniciales y 331 reservas. El filtro de los dos recorridos de propiedades explicita el espacio 3 porque 4 reutiliza el constructor. Conserva sus 19 variantes y los recuentos anteriores. Las comparaciones de partidas v3 y v4 exigen el nuevo destino v5 y el estado inicial de `paths`. |
| [I3b](../../tests/i3b.py) | PASS · 2.262 instancias de las 20 variantes, métodos alternativos, rechazo de campos incorrectos, identidades, diagnósticos, agotamiento, recuperación, cobertura, navegación, teclado, recarga, exportación e importación. |
| Portátil y red | PASS · 1280 × 800 y 1366 × 768. Se generaron las tres etapas en ES y EN y se midió el ancho en Aprender con todas las ayudas. Chromium recibió el HTML en memoria con la red desactivada. Sin errores de página ni solicitudes externas. |

El oráculo de I3b interpreta el MathML y las consignas renderizadas. Usa fracciones, potencias, resolución de ecuaciones lineales y cuadráticas y logaritmos decimales de precisión ampliada en Python. No consulta la solución del generador. La comprobación de agotamiento total simula registros ocupados hasta la última reserva. La prueba del recorrido usa la interfaz después de ocupar las seis iniciales de cada variante y comprueba la recarga de las reservas. La captura de progreso procede de esa partida de prueba.

## Revisión pedagógica simulada

Esta revisión reproduce el recorrido de un principiante de 15 años. **No se ha probado con alumnado real.**

1. En 4.1 probé −4 porque su cuadrado también da 16. Al ver la sustitución en las dos escrituras puedo localizar qué falla en la base. Se añadió esa vista antes de entregar.
2. En 4.2 interpreté ln(5000/1200) como el tiempo. El aviso dirige la atención al 0,3 que aún multiplica a t. Volví a calcular, redondeé y sustituí. Se aclaró que la segunda comparación se hace sin redondear de nuevo. La corrección con apoyo ofrece un caso nuevo.
3. En 4.3 intenté descartar los dos números negativos. Al sustituir −1 aparecen 5 y 2. El criterio útil es comprobar cada argumento. El oráculo detectó que un límite periódico se había convertido a decimal antes de comparar. Se corrigió para conservar el valor racional.
4. En 4.4 escribí 0,5 y 2/4 en dos filas de la misma pareja. El aviso reconoce que la pareja satisface la ecuación y pide otra. Pude cambiar solo esa fila. En la transferencia se conservó el tipo de relación entre bases y se cambiaron bases y objetivo para poder aplicar la regla descubierta.

## Capturas reales de página completa

| Actividad | Capturas |
|---|---|
| Espacio y 4.1 | [01 · Vista general](01-espacio.png) · [02 · Base inválida](02-base.png) |
| 4.2 | [03 · Guía](03-guia.png) · [04 · Modelo de base e](04-natural.png) · [05 · Demostrar](05-autonomia.png) · [14 · Planificación](14-plan.png) |
| 4.3 | [06 · Dominio y descarte](06-dominio.png) |
| 4.4 | [07 · Tabla e hipérbola](07-curva.png) · [08 · Reparto](08-reparto.png) · [09 · Tres parejas](09-parejas.png) · [10 · Repetición](10-repetida.png) · [13 · Transferencia completa en inglés](13-english.png) |
| Integración | [11 · Laboratorio de errores](11-errores.png) · [12 · Progreso y extras](12-progreso.png) |

## Revisión docente R1–R4

Se partió de [80f0a4b](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/commit/80f0a4b2e8e50c7b005944ea1e0ead275474bf30) en la misma rama. [La prueba ampliada](../../tests/i3b.py) abre también ese HTML desde el historial de Git para reproducir los cuatro problemas antes de comprobar la corrección. Se mantienen las 20 variantes, las 23 destrezas fundamentales, el esquema v5 y la clave de almacenamiento.

### R1 · Transferencia entre actividades de 4.4

En el HTML anterior las 176 instancias de `pair` coincidían con una ecuación de tres parejas y aceptaban una pareja ya mostrada. La nueva distribución separa las 580 ecuaciones iniciales y de reserva de las cuatro variantes fundamentales. El oráculo contrasta además las parejas no enteras mostradas en las soluciones con las ecuaciones de `pair`. Así detectaría una respuesta reutilizable incluso si dos ecuaciones diferentes se cortasen en ese punto.

| Recorrido recomendado de Demostrar | Bases | Objetivo | Instancias |
|---|---|---:|---:|
| [1 · Misma base](R1-1-same.png) | 2 y 2 | 2 | 88 |
| [2 · Bases distintas](R1-2-different.png) | 2 y 3 | 2 | 140 |
| [3 · Pareja no entera](R1-3-pair.png) | 5 y 5 | −2 | 176 |
| [4 · Generalización y transferencia](R1-4-general.png) | 30 y 30 | 1 | 176 |

En la tercera actividad ahora se necesita xy = 1/25. Copiar (1/2, 8) da 4. Se comprobaron el recorrido completo y la recuperación tras pedir la solución, tanto en las iniciales como al pasar de una reserva a otra. La teoría y sus ejemplos siguen disponibles.

### R2 · Precisión y parejas equivalentes

Se reprodujeron los 20 rechazos de `different` y los 12 de `pair` con bases relacionadas. Las 32 aproximaciones pasan ahora. También se ensayó una solución a 13 cifras significativas para cada una de las 268 tareas actuales de construcción con bases distintas. En [el caso con bases 2 y 4](R2-aproximacion.png), (3, 4/9), (3, 8/18) y (3, 0,4444444444444) son válidas por separado. Introducidas juntas solo cuentan una vez. Se rechaza (3, 0,444444444).

Para bases distintas relacionadas se prioriza la igualdad exacta con fracciones. Cuando se aporta una aproximación decimal se admite el mismo residuo máximo de 10⁻¹⁰ que en el resto de bases distintas. Se mide en la suma de los exponentes. A 13 cifras significativas el error relativo de redondeo por coordenada es como máximo 5 × 10⁻¹³. El efecto sobre cada logaritmo es aproximadamente ese error dividido por el logaritmo natural de su base. Para bases de al menos 2, el margen cubre ambos redondeos y el cálculo numérico sin aumentar la tolerancia previa.

Dos aproximaciones son indistinguibles si ambos exponentes difieren como máximo en 2 × 10⁻¹⁰, un margen por punto. Se usa el mismo criterio frente a la pareja de enteros más cercana. Con x = 1,0000000000001 e y = 9 para bases 2 y 3 y objetivo 2, se pide una coordenada claramente no entera, sin acreditar la actividad ni penalizar la autonomía por precisión. Dos puntos que se pueden verificar exactamente se comparan como racionales, aunque estén muy próximos. Se probaron coma y punto, coordenadas menores que 1, parejas intercambiadas, equivalencias, duplicados y corrección de una fila conservando las demás.

### R3 · Procedimiento validado y calculadora

Antes, trasladar literalmente A y B producía 0,473197… y −3,951131… en los ejemplos de la revisión. Ahora **Calcular con mis datos** toma la expresión ya validada. Se muestran los valores sustituidos y el cálculo libre utiliza U y V. **Sustituir mi respuesta** lee el resultado que el alumno escribe en el ejercicio, incluido su redondeo. La calculadora de 2.4 conserva A y B y sus operaciones.

- [Por definición](R3-definicion.png), A = 5 y B = 30 producen log₅(30) ≈ 2,113282.
- [Modelo de base e](R3-base-e.png), A = 25/6 y B = 3/10 producen ln(25/6) / (3/10) ≈ 4,757054 h.

Se contrastaron definición, log y ln con el oráculo decimal. Se comprobaron factores exteriores, modelos de base a, ambos signos del coeficiente con e, exponentes algebraicos y la comparación después de sustituir. El cálculo sigue deshabilitado hasta verificar el procedimiento. La variante exacta se resuelve sin calculadora.

### R4 · Explicación final del laboratorio

En la versión anterior ambos casos E19 mostraban «La pareja no satisface la ecuación» tras una entrega correcta. Ahora cada caso confirma el acierto, identifica el primer paso incorrecto, justifica el valor y aplica la idea a los nuevos datos. Se verificaron los seis casos en español e inglés, comprobando el texto, el paso, los cálculos y la ausencia del diagnóstico de error en el mensaje de éxito.

[Producto 23, ES](11-errores.png) · [Producto 29, ES](R4-E19.png) · [Producto 29, EN](R4-E19-en.png)

### Compatibilidad y resultados de esta revisión

La partida creada con el HTML anterior contiene las **352 instancias sustituidas** de `pair` y `general`. Se reconstruyen por índice y clave completa. Las retiradas siguen disponibles para reanudar o revisar desde el historial y no se ofrecen como retos nuevos. En un borrador anterior, si ya se mostró la misma pareja en la actividad de tres parejas de esa ecuación, se pide otra construcción sin registrar un fallo.

La prueba compara enunciados, respuestas, ayudas, errores, borradores, idioma, navegación, datos de la calculadora y eventos de dominio antes y después de recargar. Conserva la consolidación ya obtenida, incluida una respuesta admitida por la regla anterior. Un borrador marcado con E19 por el antiguo rechazo de decimales conserva los datos y el historial de error. Se retira el aviso desactualizado y queda pendiente de una nueva entrega. Se rechazó una reserva con el índice alterado.

Las cinco pruebas de la tabla anterior se ejecutaron de nuevo en Chromium. El recorrido matemático de I3b mantiene las 120 iniciales y 2.142 reservas. Se probaron ambas resoluciones de portátil, sin errores de página ni solicitudes externas. Solo se amplió `tests/i3b.py`.

## Alcance y límites

Se consultaron los documentos de Diseño, las fichas generales de ejercicios, las teorías, la introducción y el examen formativo disponibles en Referencias. Los originales de Saberes y MathBits citados en Diseño no aparecen en esta revisión del repositorio. Para A.2 y D.6 se usó la síntesis curricular aprobada. No se modificaron Diseño ni Referencias.

Las plantillas revisan decisiones y valores objetivos dentro de los formatos indicados. No interpretan un desarrollo manuscrito ni álgebra libre. La reserva es finita y repetir una actividad no crea nueva evidencia. WebKit y la apertura directa mediante `file://` se reservan para la auditoría técnica final.
