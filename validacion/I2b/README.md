# I2b · Calcula con precisión

La rama `chatgpt/i2b-calculo-precision` parte de `bd7cdab` en `main`, con I2a y R1–R4 integrados. El [HTML autocontenido](../../logaritmosMYP5.html) está disponible para revisión docente.

## Qué puede hacer el alumno

| Destreza | Evidencia fundamental | Captura |
|---|---|---|
| 2.1 Cálculo exacto | Dar el resultado y reconocer la potencia que lo verifica. Se trabajan enteros positivos, argumento 1, argumento igual a la base, fracciones o decimales, resultados negativos y fraccionarios. | [Corrección del signo](calculo.png) |
| 2.2 Fracciones, raíces y bases comunes | Reconstruir los exponentes de la base y del argumento, igualar exponentes y resolver. Se distinguen potencias comunes, recíprocos y raíces sencillas. | [Fracción equivalente](base-comun.png) |
| 2.3 Logaritmos decimales y neperianos | Identificar la base implícita y el exponente exacto en potencias y raíces de 10 y de e. | [Raíz de e](neperiano.png) |
| 2.4 Estimación y cambio de base | Acotar con enteros consecutivos, construir cocientes con log y con ln, comparar y aproximar. La variante de comprobación pide sustituir el exponente redondeado en la potencia. | [Calculadora y verificación en inglés](precision.png) |

Hay 17 variantes fundamentales y tres de ampliación. Las combinaciones de raíces y recíprocos, las expresiones avanzadas con e y las identidades encadenadas se eligen expresamente. Cada ampliación tiene su propio registro de dominio. [Ejemplo con la solución de Nova](extra.png)

Las exploraciones libres piden una predicción y una razón antes de revelar el resultado. En [notación científica](notacion.png) se varía el exponente de 10 de −5 a 5. En [Elige tu estrategia](estrategia.png) se comparan la potencia directa, la base común, el cambio de base y la inexistencia en los reales. El [reto de creación](creacion.png) acepta bases y argumentos racionales dentro del formato de los campos, comprueba el dominio y verifica exactamente que el argumento multiplicado por el cuadrado de la base sea 1. Se detectan parejas repetidas aunque cambie la escritura.

## Decisiones didácticas y técnicas

- La revisión se basó en los dos documentos de Diseño, la introducción, los apuntes de teoría, las fichas generales y de repaso y el examen formativo. Se tomó del examen la exigencia de mostrar un procedimiento breve.
- El recorrido empieza por una pregunta y un ejemplo con otros datos. En Practicar se indica un primer paso. En Demostrar quedan la consigna y los campos de evidencia. Las ayudas conservan los tres niveles de I2a.
- En 2.4 el alumno compromete primero los dos extremos del intervalo y después los argumentos del cociente. La calculadora se habilita tras validar esos pasos en las actividades de aproximación. Admite potencias con base positiva, log, ln y ambos cocientes. Se calcula con valores internos sin redondear. La tolerancia es media unidad de la última cifra solicitada. Para la sustitución se usa expresamente el exponente redondeado.
- Durante la revisión de portátil se aclararon las etiquetas de los exponentes y del cociente para evitar confundir separadores con productos. Se añadió una indicación sobre el papel de los dos campos de la calculadora al verificar una potencia. La revisión simuló el recorrido de un alumno de 15 años. Queda pendiente el contraste con alumnado real.
- La versión 3 del guardado conserva la clave de almacenamiento, migra versiones 1 y 2 y mantiene las claves de los cuatro ejercicios originales de 2.1. Se guardan también los pasos, entradas de calculadora, predicciones y parejas. El motor reconstruye las instancias de reserva a partir de la familia y un parámetro entero y contrasta su identidad antes de admitir el progreso.

## Validación ejecutada

Chromium 156.0.8078.79, Playwright para Python 1.62.0. Las tres suites terminaron correctamente en modo sin conexión, con el HTML servido en memoria. Se utilizaron perfiles de prueba.

| Prueba | Resultado |
|---|---|
| [I2b](../../tests/i2b.py) · Oráculo independiente | 99 actividades iniciales y 60 de reserva, tres por variante. Python usa fracciones exactas para buscar exponentes, lee MathML para contrastar potencias y radicales y usa Decimal con 50 cifras para logaritmos, cotas y redondeos. Se comprobó que solo una igualdad de verificación fuera correcta en cada actividad inicial de 2.1. |
| Diagnóstico y precisión | Pasaron E01–E10, entradas erróneas por campo, fracciones equivalentes, denominador cero, coma decimal, menos Unicode, rechazo de aproximaciones en cálculo exacto y control de redondeo en 2.4. |
| Navegación y recuperación | Pasaron los tres modos en ES/EN, ayudas, reintento análogo, permisos de calculadora, recarga, exportación e importación y rechazo de parejas y parámetros alterados. El reto admitió 7/13 con 169/49 y detectó su duplicado 14/26 con 338/98. |
| Cobertura | En cada destreza se simuló el agotamiento de todas las instancias iniciales con solución revelada. Se cubrieron las variantes con ejercicios nuevos y se comprobó la consolidación en un evento independiente posterior, incluida la recarga. Se verificó el registro separado de ampliación y la ausencia de crédito de las exploraciones. |
| [I1](../../tests/i1.py) | Pasaron las 20 comprobaciones informadas, incluidas las de almacenamiento, conflictos, precisión, revisión y portada. La prueba selecciona ahora explícitamente la variante fraccionaria original y espera contenido pendiente desde el espacio 3. |
| [I2a](../../tests/i2a.py) | Pasaron el oráculo de 228 instancias, las pruebas de laboratorios, idioma, migración, ayudas, recuperación y progresión de las cuatro destrezas. Se actualizó la versión de destino de la migración. |
| Portátil y acceso HTTP | Capturas de página completa en ventanas de 1366 × 768 y 1280 × 800. Se comprobó la entrada por HTTP, resolución por teclado y recarga de 2.1. Las 99 vistas de Aprender con ayudas abiertas se revisaron en ambos idiomas a 1280 × 800 sin desbordamiento horizontal de la página. |

## Reproducción y límites

Desde la raíz del repositorio con Python, Playwright y Chromium instalado se pueden repetir las suites y generar capturas en una carpeta temporal.

```sh
python3 tests/i1.py
python3 tests/i2a.py
python3 tests/i2b.py --screens /tmp/capturas-i2b
```

La variante `python3 tests/i1.py --file` se detuvo al abrir el archivo por la política de Chromium (`ERR_BLOCKED_BY_ADMINISTRATOR`). WebKit carecía de ejecutable y los servidores oficiales de descarga devolvieron HTTP 403. En un entorno con acceso a esos servidores se puede repetir la comprobación con `python3 -m playwright install webkit` y `python3 tests/i2b.py --webkit`.
