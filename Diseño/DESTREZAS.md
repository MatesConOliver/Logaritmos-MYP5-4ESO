# Level Up · Logaritmos — Inventario de destrezas y aceptación

**Diseño aprobado:** P1a–P1c (15/12/2026). Aplicar siempre las reglas generales de `ESPECIFICACION.md` (P0 y P1d). Los ejemplos que siguen ilustran familias, no constituyen un listado exhaustivo ni deben aparecer todos literalmente en la app. Cada familia puede tener variantes y compartir generador. Las cifras de planificación (37 + 35 + 34 = 106 familias/variantes) son estimaciones, no cuotas rígidas. Priorizar diversidad matemática y evidencias esenciales, no volumen de código.

## Convenciones

E = 📝 Examen; T = 📚 Temario; P = 🔬 Proyecto; X = ⭐ Ampliación · Extra. Las etiquetas se muestran completas en la app y se aplican por actividad: las X de una destreza mixta no son necesarias para el dominio fundamental. El examen se refiere al formativo aportado, no a cualquier examen posible. Las actividades de proyecto acordadas pertenecen al recorrido fundamental. Todos los ejemplos logarítmicos operan en los reales, con base positiva distinta de 1 y argumento positivo, salvo tareas explícitas de detección de no existencia. `log` sin base significa base 10 y `ln` base e. Variables simbólicas positivas cuando se desarrollen propiedades, salvo ejercicios de condiciones/dominio expresamente planteados. En autónomo retirar colores y andamiajes que regalen la estrategia; las ayudas generales permanecen disponibles según política aprobada.

# P1a · Espacios 1 y 2 (I2)

## Espacio 1 — 🌱 Descubre los logaritmos

### 1.1 El exponente perdido [E, T]
- Aprender: recuperar potencias, notación científica y radicales solo en lo necesario. Si hay error, microexplicación de la propiedad relevante (no repetir unidades enteras).
- Familias esenciales (5): exponente entero positivo (`2^x=16`, x=4); nulo (`5^x=1`, x=0); negativo (`10^x=0,001`, x=−3); fraccionario (`9^x=3`, x=1/2); base fraccionaria (`(1/2)^x=8`, x=−3).
- Evidencia: identificar y calcular el exponente en las cinco situaciones. E03, E04, E05, E07.

### 1.2 ¿Qué es un logaritmo? [E, T]
- Aprender: conectar `2^3=8` con `log₂8=3`; base, argumento y exponente/resultado con colores consistentes y etiquetas. ¿Qué exponente necesito? Con base y exponente buscamos potencia; con exponente y resultado buscamos base (radical atendiendo a signo y dominio); con base y resultado buscamos exponente (logaritmo).
- Familias (3): identificar elementos; interpretar significado y verificar mediante potencia; elegir operación según incógnita (potencia/radical/logaritmo).
- Evidencia: significado y elementos, no mera identificación de símbolos. E01, E02, E04. Laboratorio máquina de exponentes: predicción, modificar parámetros, verificar igualdad, deducir relación.

### 1.3 Dos formas de decir lo mismo [E, T]
- Aprender: `a^b=c ↔ log_a(c)=b` con a>0, a≠1, c>0. Cuando a es incógnita, hacer explícita la restricción; transformar no implica resolver.
- Familias (6): ambas direcciones × las tres posiciones de x. Ejemplos `5^x=125`, `x^3=8`, `7²=x`; en sentido inverso `log_5 125=x`, `log_x8=3`, `log_7 x=2`. Plantilla MathML con campos de base, exponente/argumento y resultado correctamente colocados; diagnóstico por posición. Incluir números, letras y fracciones sencillas.
- Evidencia: seis variantes, sin limitarse a incógnita en exponente. E02, E05, E06.

### 1.4 Existencia, signo y tamaño [T]
- Aprender: condiciones de existencia en reales y diferencia entre argumento negativo y resultado negativo. Para base a>1, log de argumento entre 0 y 1 es negativo; para 0<a<1, positivo; se invierte para argumento >1. `log_a1=0`, `log_aa=1`.
- Familias (aprox. 5): detectar base inválida (0, 1, negativa); argumento inválido (0, negativo); casos especiales; signo y tamaño para a>1; signo y tamaño para 0<a<1. Ej. log₂(1/4)=−2, log_(1/2)(1/4)=2. No confundir log inexistente con cero.
- Laboratorio ¿Cuándo cambia el signo?: predicción antes de revelar; variar 2 o 1/2 y argumentos positivos menores/iguales/mayores que 1, recta numérica de resultados, concluir regla. Distinguir estimación cualitativa de estimación numérica en 2.4.
- Evidencia: distinguir ambos tipos de invalidez, casos especiales y signo con ambos tipos de base. E03, E04, E06, E07.

## Espacio 2 — 🎯 Calcula con precisión

### 2.1 Cálculo exacto [E, T]
- Aprender: convertir en potencia, expresar como potencias de una misma base cuando convenga, igualar exponentes. Guiado `log₃81=x → 3^x=3^4 → x=4`; en autónomo resultado y evidencia breve seleccionada.
- Familias (6): entero positivo, argumento 1, argumento igual a base, argumentos fraccionarios/decimales, resultado negativo, resultado fraccionario sencillo. Incluir log decimal y base fraccionaria según corresponda. Sin calculadora integrada.
- Evidencia: resultados positivos, negativos, nulos, fraccionarios y casos especiales. E01–E05, E07.

### 2.2 Fracciones, raíces y bases comunes [E/T en básicas; X en combinaciones]
- Aprender: `log₈4=x → (2³)^x=2² → 3x=2 → x=2/3`. Reutilizar la relación de Radicales con exponentes racionales.
- Familias (4 aprox.): base/argumento potencias comunes, base o argumento recíproco, raíz en base o argumento, combinación. Fundamentales: log₂₅5=1/2; log₄(1/8)=−3/2; log_(√2)8=6. Extra: log_(2√2)(1/4)=−4/3; log_(1/3)(∛9)=−2/3; log_(∛5)(1/√5)=−3/2. Generar racionales exactos p/q con base común b, exponentes m≠0 y n; resultado n/m. No forzar radicales anidados complejos en fundamental.
- Evidencia: bases comunes, fracciones, raíces sencillas. E03, E05, E07. Aceptar fracción equivalente, decimal exacto cuando proceda.

### 2.3 Logaritmos decimales y neperianos [T, P; X combinaciones avanzadas]
- Aprender: `log=log₁₀`, `ln=log_e`, e≈2,71828, sin límites ni derivadas. Laboratorio de notación científica: modificar exponente, anticipar 10^n y log correspondiente, observar números <1.
- Familias (4): potencias de 10 positivas/nulas/negativas, raíces y potencias fraccionarias de 10, potencias de e positivas/nulas/negativas, raíces y potencias fraccionarias de e. Ej. log(0,0001)=−4; ln(e³)=3; ln(1/e)=−1; ln√e=1/2. Extra: combinaciones complejas de radicales con e.
- Evidencia: log decimal y ln, casos de exponente negativo o fraccionario. E03, E04, E08.

### 2.4 Estimación y cambio de base [T, P; X identidades encadenadas]
- Secuencia: estimar → cambiar de base → calcular → comprobar. Ej. 27<40<81 implica 3<log₃40<4; log(40)/log(3) ≈ 3,358; también ln(40)/ln(3). Incluir bases entre 0 y 1, invertir orden de comparación cuando corresponda.
- Familias (4): acotar con potencias vecinas, escribir cambio de base decimal, escribir con ln y comparar, aproximar/comprobar con precisión pedida. Calculadora permitida cuando corresponda, no exigir decimales no solicitados. Extra: cadenas de cambios de base e identidades avanzadas.
- Evidencia: estimación, cambio de base correcto, precisión. E07, E09, E10.

### Exploraciones compartidas P1a
Cuatro principales: máquina de exponentes; signo; notación científica/log; elige tu estrategia (clasificar potencia directa, base común, cambio de base, inexistencia antes de calcular). Reto de creación: inventar log_a(x)=−2; admitir cualquier a válida y x=a^−2, comprobar condiciones y nuevas parejas distintas. Aceptar fracciones, no restringir a listas prefijadas. Pedir predicción y razonamiento antes de mostrar resultado. No exigir todos los laboratorios como bloqueos para demostrar destreza.

### Diagnósticos P1a
| ID | Señal | Feedback específico |
|---|---|---|
| E01 | Dividir argumento por base | Buscamos exponente, comprobar potencia. |
| E02 | Intercambiar base/argumento (p. ej. log₂8=1/3) | Identificar número elevado y resultado de potencia. |
| E03 | Confundir exponente negativo con valor negativo / omitir signo | Recuperar inverso de potencia y verificar. |
| E04 | Confundir log_a1 con log_aa | Comparar a^0=1 y a^1=a. |
| E05 | Invertir exponente fraccionario | Relacionar índice de raíz con exponente. |
| E06 | Aceptar base/argumento inválidos | Comprobar condiciones en reales; inexistencia no es resultado negativo. |
| E07 | Regla de signo errónea para base fraccionaria | Explorar potencias de base entre 0 y 1. |
| E08 | Confundir log y ln | Identificar base implícita. |
| E09 | Invertir cambio de base | Argumento en numerador, base en denominador. |
| E10 | Redondear demasiado pronto | Conservar precisión y redondear al final. |

Aceptación I2: exactitud racional, validez intencionada de base/argumento, ambos sentidos de conversiones y dominio de incógnita, equivalencia de entradas, precisión, E01–E10 y error genérico, novedad y cobertura de variantes, ampliaciones separadas, recarga y cambio de idioma preservan estado, teclado y legibilidad. Oráculo independiente.

# P1b · Espacios 3 y 4 (I3)

## Espacio 3 — 🧩 El poder de las propiedades

### 3.1 Productos y cocientes [E, T]
- Aprender a deducir a partir de potencias: a^m·a^n=a^(m+n), a^m/a^n=a^(m−n). Laboratorio con base 2 y dos exponentes modificables, comparar operaciones y logaritmos. Generalizar `log_a(xy)=log_a x+log_a y`; `log_a(x/y)=log_a x−log_a y`, x,y>0 y base válida.
- Familias (5): desarrollar producto, reducir suma, desarrollar cociente, reducir resta, detectar incompatibilidad de bases. Ej. log₂4+log₂8=log₂32=5; log(80/5)=log80−log5; log₂8+log₃9 se calcula por separado, no se une directamente. No confundir suma dentro del argumento y suma de logaritmos.
- Evidencia: cuatro sentidos/tipos y compatibilidad de bases. E11–E14.

### 3.2 Potencias y raíces [T]
- Aprender: `(a^m)^n=a^(mn)`, `log_a(x^n)=n log_a x`; raíz de índice entero n≥2 → `(1/n) log_a x`, x>0. No generalizar a x negativa sin condiciones.
- Familias (4): extraer exponente, introducir coeficiente entero, desarrollar raíz, introducir coeficiente fraccionario. Ej. log(x⁴)=4 log x, 3 log x=log(x³), log∛x=(1/3)log x, (1/2)log x=log√x.
- Evidencia: cuatro tipos en ambos sentidos. E15, E16.

### 3.3 Desarrollar y reducir [T; X combinaciones largas]
- Familias (4 aprox.): desarrollar con coeficientes enteros; desarrollar con raíces; reducir con producto/cociente; reducir coeficientes fraccionarios. Ej. `log(x³√y/z²)=3 log x+(1/2)log y−2 log z`; `2 log x+3 log y−4 log z=log(x²y³/z⁴)`.
- Usar plantilla estructurada de coeficientes o factores/exponentes con signo, selección numerador/denominador; guiado muestra estructura, desafío exige elegirla. Aceptar órdenes equivalentes y fracciones equivalentes; validar por campo sin CAS general. Si forma pedida no se cumple pero es equivalente, indicarlo.
- Fundamental expresiones breves; X anidamientos y combinaciones largas. Evidencia: desarrollar y reducir con combinación real de propiedades. E12, E13, E15, E16.

### 3.4 Combinar propiedades y estrategias [E, T; X combinaciones avanzadas]
- Familias (4): calcular por separado (log₄64+log₈64=5); simplificar antes de calcular (log4+log25=2); usar valores conocidos (log2≈0,3010 → log80≈3·0,3010+1=1,9030); detectar/corregir falsa igualdad. Evidencia de descomposición cuando se dan aproximaciones, no solo el resultado de calculadora.
- Extra: descomposiciones decimales poco evidentes, encadenar cambio de base o identidades avanzadas. Evidencia: selección razonada, valores conocidos y depuración de error. E11–E16, E20.

## Espacio 4 — 🔍 Encuentra lo desconocido

### 4.1 Encuentra la incógnita [E/T según tipo]
- Aprender: identificar qué se busca antes de transformar y resolver; comprobar base/argumento. Diferente de 1.3 (solo conversión).
- Familias (5): exponente (log₃81=x →4), argumento (log₂x=−3 →1/8), base (log_x125=3 →5), exponente fraccionario dado (log₉x=1/2 →3), base fraccionaria (log_x16=−2 →1/4). Ej. log_x16=2 da x²=16 pero x=−4 se descarta, solo base 4 válida. Evitar generadores con casos degenerados no trabajados, salvo tareas explícitas.
- Evidencia: las tres posiciones, comprobar condiciones y variantes con fracciones. E02–E07, E18.

### 4.2 Despeja el exponente [T, P; X exponentes algebraicos más complejos]
- Familias (5): bases conocidas (3^x=81); no exacta (5^x=30); factor multiplicativo (4·2^x=28); modelo base a (500·1,2^t=2000); modelo base e (1200e^(0,3t)=5000). Extra: exponentes tipo 3^(2x−1)=17 en ecuación descontextualizada. No relegar los modelos de base e necesarios para aplicaciones al extra por contener k·t.
- Ej. 3·2^x=15 →2^x=5 →x=log₂5=log5/log2≈2,322; comprobar en ecuación inicial. Admitir definición o aplicar logaritmos a ambos miembros positivos. Aislar potencia, verificar miembro positivo, bases iguales si posible, en otro caso logaritmos. Si el miembro aislado es no positivo, no hay solución real; enseñar comprobación sin complejizar banco fundamental.
- Evidencia: exacta/no exacta, factor multiplicativo y modelo base e, con procedimiento adecuado. E09, E10, E17, E18.

### 4.3 Ecuaciones logarítmicas [X — destreza completamente extra]
- Familias (4): un log con argumento algebraico (log₂(x+1)=3 →x=7); igualdad de logaritmos (log(x+3)=log(2x−1) →x=4); combinación (log x+log3=2 →x=100/3); candidato inválido (log x+log(x−3)=1 →x(x−3)=10 →x=5 o −2; solo x=5 cumple x>3).
- Enseñar condiciones de argumentos originales, candidatos algebraicos y comprobar soluciones originales. No incluir sustituciones complicadas, sistemas ni cocientes de logs con incógnitas múltiples. Evidencia extra: resolver y descartar candidatos, sin contribuir al denominador 23. E13, E17, E18.

### 4.4 Infinitos caminos [E, T]
- Investigación misma base: log₁₂x+log₁₂y=1 →xy=12; obtener parejas positivas enteras (1,12), (2,6), (3,4), luego no enteras (5,12/5); generalizar y=12/x con x>0. Gráfica de parte de la hipérbola, no confundir ventana con conjunto completo. Pedir intento antes de revelar patrón.
- Investigación bases diferentes: log₂x+log₁₀y=3. Repartir exponentes p y 3−p, x=2^p, y=10^(3−p); p=0,1,2,3 ofrece (1,1000),(2,100),(4,10),(8,1). Explorar enteros negativos y parejas no enteras; no aplicar propiedad de producto entre bases distintas.
- Familias (4 aprox.): parejas misma base, parejas bases distintas, encontrar pareja no entera o comprobar candidata, construir/reconocer procedimiento general. Desafío con bases/objetivo nuevos y tres parejas distintas; aceptar cualquier pareja positiva válida dentro del formato numérico permitido, no lista cerrada. Comprobar con logaritmos y tolerancia numérica justificada; duplicados canónicos (0,5 y 1/2) no cuentan. Extra: parametrización algebraica más formal, sin exigirla en fundamental.
- Evidencia: ambos tipos de ecuación, construcción y generalización de procedimiento. E14, E18, E19.

### Exploraciones compartidas P1b
De potencias a propiedades (producto/cociente y breve extensión potencia/raíz), elige estrategia, infinitos caminos (misma base), reparte exponentes (bases distintas), laboratorio de errores común. En error pedir primer paso incorrecto, corregirlo y transferir; no atribuir error nuevo a todos los pasos que arrastran un dato anterior. Ej. log4+log25 → log(4+25) → log29 →1,4624: primer error es unir sumando argumentos. Pensamiento algorítmico: ordenar/seleccionar pasos para aislar potencia, comprobar valor positivo, elegir bases iguales o logaritmos, comprobar resultado. No exigir memorizar diagramas ni programar.

### Diagnósticos P1b
| ID | Señal | Feedback específico |
|---|---|---|
| E11 | log de suma distribuido | Suma de argumentos no es producto. |
| E12 | Sumar argumentos al unir logaritmos | Sumar exponentes implica multiplicar potencias. |
| E13 | Invertir cociente | Identificar log que se resta y denominador correspondiente. |
| E14 | Unir logs de bases distintas | Comprobar bases; calcular o transformar correctamente. |
| E15 | Confundir coeficiente/exponente o potencia de log | Distinguir n log x, log(x^n), (log x)^n. |
| E16 | Multiplicar por índice de raíz | Recuperar exponente 1/n. |
| E17 | No aislar potencia | Identificar operación a deshacer primero. |
| E18 | Solución incompatible con condiciones | Verificar base y argumentos originales. |
| E19 | Parejas inválidas o repetidas | Comprobar ambas coordenadas y su novedad. |
| E20 | No usar datos conocidos o precisión pedida | Revisar descomposición y redondeo con datos suministrados. |

Aceptación I3: condiciones de propiedades, equivalencia de factores/coeficientes, campos localizados, bases distintas, aproximaciones dadas, soluciones originales y candidatos, parejas válidas no previstas y duplicados, E11–E20 y error genérico, extra separado; regresión I1–I2 afectada.

# P1c · Espacios 5 y 6 (I4–I5)

## Espacio 5 — 📈 Cambia de perspectiva (I4)

### 5.1 Sumar no es multiplicar [T, P]
- Aprender: en intervalos iguales, cambio lineal tiene diferencias constantes y exponencial no constante tiene cocientes constantes (con cantidades positivas). Caso constante puede satisfacer ambos patrones; no forzar clasificación única. Distinguir cantidad de ritmo de cambio.
- Familias (5): aditivo (+200 por día), multiplicativo creciente (×3), decreciente (×1/2), porcentual (+15 %→×1,15), irregular (factores variables). Laboratorio con 100 inicial, +100, ×2 o ÷2 por periodo: tabla de cantidades, diferencias, cocientes y gráfica; completar/predicción antes de mostrar regularidad.
- Evidencia: reconocer y justificar los cinco tipos, incluidas tasas irregulares. E21–E23.

### 5.2 Funciones que se deshacen [T; X formalización avanzada]
- Aprender: y=a^x y y=log_a x son inversas, intercambian coordenadas. Dominio/recorrido exponencial R/(0,∞), logarítmica (0,∞)/R; puntos (0,1)/(1,0); ambas crecientes si a>1, decrecientes si 0<a<1. Mostrar gráficas con escala de ambos ejes coherente, bases 2,3,1/2 y puntos correspondientes.
- Familias (4): reconocer gráficas y bases, intercambiar coordenadas, dominio/recorrido y puntos, crecimiento/decrecimiento. Fundamental reconocimiento e interpretación; X estudio formal de simetría y asíntotas, transformaciones gráficas avanzadas. No unidad exhaustiva de funciones.
- Evidencia: conectar tabla, gráfica y expresión, incluyendo base fraccionaria. E06, E07, E24.

### 5.3 Aprende a leer escalas logarítmicas [P]
- Aprender: en eje lineal distancias iguales ↔ diferencias iguales; en eje log de base 10 ↔ factores iguales. Marcas 0,1;1;10;100;1000 equidistantes. Posiciones menores según log10 (no interpolación aditiva); no representar directamente cero o negativos; positivos <1 sí válidos. Etiquetar cantidades reales, no sus logs cuando sea eje log.
- Familias (4): completar marcas (entre 1 y 100, a igual distancia log está 10), identificar valores válidos, comparar distancias y factores, colocar/leer puntos en eje o gráfica con clic o entrada. Pedir predicción antes de mostrar.
- Evidencia: lectura, validez, construcción/posicionamiento y razonamiento multiplicativo. E25–E27.

### 5.4 Lo que esconden las gráficas [T, P; X formalización de pendiente]
- Tres representaciones: datos Q frente a t en ejes lineales, mismos Q en eje vertical logarítmico, valores log10(Q) frente a t en ejes lineales. Últimas dos geometrías equivalentes con etiquetas diferentes. Mostrar simultáneamente tabla y gráficas, predecir → calcular → representar → comparar → interpretar. Ej. Q=10,100,1000,10000,100000 en t=0…4; logs=1…5. No confundir representación semilog con función logarítmica.
- Familias (4): distinguir ejes/transformaciones; exponencial creciente exacta → recta ascendente; decreciente exacta → recta descendente; irregular → cambios de pendiente. No afirmar que toda gráfica de aspecto lineal demuestra ajuste exacto, distinguir datos discretos y modelo. X: derivación algebraica de pendiente log10(a) por unidad temporal.
- Evidencia: comparar e interpretar las tres representaciones para crecimiento, decrecimiento e irregularidad. E23, E25–E27, E32.

Aceptación I4: motor gráfico SVG con coordenadas reales, ventana y ejes etiquetados, marcas log correctas y datos <1, rechazo explícito de no positivos, intervalos desiguales, comparación lado a lado, puntos con teclado/entrada alternativa, no redondear datos para posicionar, E21–E27 pertinentes, evidencias gráficas auténticas, extras y regresión afectada.

## Espacio 6 — 🌍 Logaritmos en el mundo real (I5)

Tres modalidades: guiado con fórmula e identificación de datos; autónomo sin procedimiento indicado; transferencia con contexto distinto y selección de estrategia. Proporcionar fórmulas específicas y supuestos científicos necesarios, no evaluar ciencia/economía nueva. Enunciado, tabla, variables, unidades, gráfica, pregunta y solución deben corresponder al mismo fenómeno.

### 6.1 El mundo del sonido [E, P]
- `L=10 log10(I/I₀)`; L en dB, I e I₀ en W/m². Proporcionar siempre I₀, normalmente 10^−12; si se elige otra referencia explícita mantenerla. `I=I₀·10^(L/10)`; `ΔL=10 log10(I₂/I₁)`. No equiparar intensidad con potencia ni percepción de volumen.
- Familias (4): calcular nivel, calcular intensidad, comparar factores (40→60 dB implica ×100), comparar duplicación de intensidad/dB a partir de nivel inicial concreto (40→43,01 o 80 dB). Diferencia 30 dB con segundo más alto implica ×1000 de intensidad. Laboratorio de factor ×2/10/100/1000 y nivel inicial variable; predecir aumento, observar que no depende del inicial. No reproducir audio como simulación física.
- Evidencia: cálculos directo e inverso, factor y comparación contextual razonada. E08–E10, E28, E20.

### 6.2 ¿Cuánto tardará en crecer? [T, P]
- Modelos `Q(t)=Q₀a^t` (a>1) y `Q(t)=Q₀e^(kt)` (k>0). Identificar cantidad inicial, variable tiempo y unidad, convertir porcentajes a factores, elegir modelo, despejar e interpretar. Contextos (4): bacterias, visualizaciones de vídeo, interés compuesto, algas con e. Asegurar que factor temporal corresponda a unidad.
- Ej. 2000 € al 4 % anual compuesto, alcanzar 3000 €: t=log(1,5)/log(1,04)≈10,34 años, si abono anual hacen falta 11 años completos. Diferenciar modelo continuo/periodos completos, no redondear por rutina; verificar umbral antes/después si procede. Ej. 500·1,4^t=10000 →t≈8,90 h (9 si solo se evalúan horas completas). Modelos como hipótesis, no prometer predicción real.
- Evidencia: selección de modelo, despeje y cálculo, interpretación en unidades y redondeo contextual, distintos modelos base a/e. E17, E21–E23, E31, E32.

### 6.3 Cuando las cantidades disminuyen [T, P; X término aditivo]
- Modelos Q₀a^t (0<a<1), Q₀e^(kt) (k<0), vida media H>0: `Q(t)=Q₀(1/2)^(t/H)`. Laboratorio con 100 unidades iniciales, vida media y tiempo modificables, porcentaje restante y gráfica. Distinguir porcentaje perdido vs restante, ejemplo desaparece 75 % →queda 25 %. No confundir vida media con reducción lineal.
- Familias (4 aprox.): cantidad restante y tiempo con factor fijo, porcentaje de pérdida, vida media (cálculo directo e inverso), enfriamiento X. Ej. `T(t)=20+60·0,8^t`, inicial 80 °C, ambiente 20 °C, factor se aplica a diferencia térmica. Si se pide intervalo, definir rango de temperatura; si solo se especifica una temperatura, pedir instante. Todo modelo con término aditivo como enfriamiento, aunque figure en ficha, lleva X.
- Evidencia fundamental: decrecimiento, porcentajes y vida media, cálculo de tiempo y cantidad. E17, E29–E31.

### 6.4 Investiga como un matemático [T, P]
- Cinco expedientes (datos nuevos, originales, exactos o simulados con irregularidad; indicar su procedencia y supuestos):
  1. Evolución de una epidemia: acumulados, factores, cambios de tendencia. No confundir casos totales y nuevos; modelo simulado, no pronóstico sanitario.
  2. Un vídeo se hace viral: visualizaciones acumuladas, crecimiento inicial y reducción del ritmo; no mezclar seguidores y vistas.
  3. Paso del tiempo: desintegración radiactiva, vida media, porcentajes; distinguir tiempo y fracción restante, indicar modelo y unidades.
  4. Crecimiento microscópico: bacterias, factores multiplicativos, límites de crecimiento.
  5. Matemáticas del sonido: intensidad en eje x y dB en eje y; comparar x lineal y x logarítmico (o transformar log(I/I₀) con etiqueta correcta), no aplicar eje log vertical de cantidades por costumbre. dB puede ser cero/negativo; I>0.
- Plantilla compartida de cinco etapas: Comprende (variables/unidades/situación); Calcula (tabla, diferencias, cocientes/logs apropiados); Representa (completar/construir gráfica, no mostrar todo resuelto); Analiza (comparar representaciones, patrón y evidencia); Concluye (reflexión breve y autorrevisión con modelo posterior). Etapas progresivas sin revelar conclusiones antes de intento. Guardar borrador y etapa.
- En los cuatro primeros, comparar Q(t) con eje y lineal/log y/o log(Q) en ejes lineales, con etiquetas. Usar tiempos numéricos reales; intervalos desiguales: para comparar ritmo, calcular factor por unidad de tiempo `(Q₂/Q₁)^(1/Δt)` o pendiente log por unidad según conocimientos, explicarlo o dar la fórmula; no tratar cocientes de periodos distintos como directamente comparables. Seleccionar actividades acordes a cada contexto.
- Ejemplo simulado vídeo: t=0…6 h, vistas [100,500,2500,12500,25000,40000,50000]; factores sucesivos 5; 5; 5; 2; 1,6; 1,25. Logaritmos calculados sin redondear para gráfica. Crecimiento exponencial exacto de 0 a 3 h, después sigue aumentando cantidad pero baja factor/ritmo relativo. No extrapolar indefinidamente el modelo inicial. Pide justificar con datos y aportación de gráfica.
- Comunicación: borrador libre, comparación con ejemplo después de redactar y autoevaluación de identificación del patrón, evidencia numérica, interpretación gráfica y limitación. Adaptar checklist al fenómeno; no autocorregir texto semántico ni producir nota MYP. Criterios A, C, D como referencia pedagógica; evidencia objetiva de cálculos, gráficas e interpretación mediante tareas estructuradas.
- Evidencia especial: 2 expedientes distintos completos (al menos uno matemáticamente independiente) para autonomía; tercero distinto independiente para consolidar. No exigir los 5. La reflexión/autorrevisión completa recorrido pero no acredita por sí sola el dominio. E21–E32 según contexto.

### Diagnósticos P1c
| ID | Señal | Feedback específico |
|---|---|---|
| E21 | Confundir aditivo/multiplicativo | Comparar diferencias y cocientes en intervalos iguales. |
| E22 | Confundir tasa con factor | Conservar el 100 % inicial y sumar/restar porcentaje. |
| E23 | Todo crecimiento rápido es exponencial | Examinar factores por unidad de tiempo. |
| E24 | Intercambiar mal variables inversas | Relacionar (x,y) con (y,x). |
| E25 | Leer log como eje lineal | Saltos iguales representan factores iguales. |
| E26 | Situar cero/negativo en eje log | Solo cantidades positivas para log real. |
| E27 | Confundir original y transformado | Leer etiqueta y unidades del eje. |
| E28 | Confundir cambios de intensidad y dB | Distinguir factor de intensidad y diferencia de nivel. |
| E29 | Restante frente a perdido | Identificar qué porcentaje se pide; complementario a 100 %. |
| E30 | Vida media incorrecta | Relacionar t/H con número de reducciones a mitad. |
| E31 | Redondeo temporal descontextualizado | Distinguir tiempo continuo, umbral y periodos completos. |
| E32 | Extrapolación injustificada | Comprobar si regularidad sigue vigente y reconocer límites. |

### Herramientas y pensamiento computacional
Reutilizar calculadora, explorador de funciones, comparador de escalas y tabla de propiedades. Procedimiento de transformar tabla: leer valor, verificar positividad, calcular log decimal si procede, mostrar redondeado sin perder precisión interna, repetir, representar. Tareas de ordenar, interpretar y corregir algoritmo; no introducir editor de código. Vincular con D.6. Laboratorios piden predicción y conclusión, no solo mover deslizadores.

Aceptación I5: referencia sonora consistente, unidades, porcentajes/factores, vida media, tiempo/umbral, contexto coherente, intervalos desiguales y eje x log en sonido, reflexiones sin calificación automática, no desvelar conclusiones, recuperación por etapa, regla especial 6.4, E28–E32 y reutilización del resto, regresión I1–I4 afectada.

# I6 · Repaso, simulacros, logros

Aplicar `ESPECIFICACION.md` §§4–6. Matriz de vinculación orientativa del simulacro: cálculo directo → 2.1/2.2/2.3 y 1.1 según evidencia; operaciones → 3.1/3.4 (3.2 solo si realmente se evalúa esa propiedad); conversión → 1.3 (no 4.1 si no resuelve); parejas → 4.4 (no cubrir ambos tipos si solo se usa una base/tipo); razonamiento sobre sonido → 6.1. No atribuir dominio de destrezas que no hayan sido demostradas. Repaso inteligente puede cubrir las variantes de examen de estos espacios; reto global añade las demás fundamentales y extra voluntario. Verificar puntuaciones parciales, total, historial, revisión, ausencia de feedback hasta entrega, reanudación, duplicados y créditos de dominio; logros de esfuerzo y dominio separados.

# Referencias por bloque

- P1a: `¡Logaritmos!.pdf`, fichas de ejercicios generales, tres documentos de teoría, Radicales y Notación científica, MathBits (potencias y logaritmos), saberes A.2.
- P1b: fichas de ejercicios y teoría, saberes A.2 (ejemplo de parejas misma base), D.6, examen formativo (parejas bases distintas, conversiones, operaciones).
- P1c: MathBits (funciones exponenciales/logarítmicas, págs. 26–27 inversas y propiedades), saberes D.1–D.6, `Mini-proyecto logaritmos.pdf`, `Proyecto Logaritmos.pdf`, `Ejercicios logaritmos-aplicaciones.pdf`, rúbricas docente ES/EN y coevaluación, examen (sonido). Usar referencias para alcance y coherencia, no reproducir páginas o material de terceros.

