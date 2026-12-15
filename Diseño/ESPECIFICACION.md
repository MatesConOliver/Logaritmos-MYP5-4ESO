# Level Up · Logaritmos — Especificación general aprobada

**Nivel:** 4.º ESO / MYP 5 · **Estado:** diseño P0 + P1a–P1d aprobado (15/12/2026).  
**Entregable:** `logaritmosMYP5.html`, autocontenido.  
**Documento complementario:** `DESTREZAS.md` (contenidos, familias, errores y aceptación por espacio).

Este documento reúne las decisiones de diseño aprobadas. Los ejemplos son originales e ilustrativos: no son un banco cerrado. Los detalles técnicos no fijados podrán resolverse con la solución más sencilla que satisfaga estos requisitos; cualquier cambio de alcance o de reglas pedagógicas requiere revisión docente. Los bocetos visuales previos no son pruebas ni especificaciones de píxeles.

## 1. Propósito y límites

- Práctica autónoma voluntaria y formativa, no examen seguro ni sistema de calificación oficial. El alumno puede comenzar sin conocer los logaritmos, practicar una dificultad concreta o preparar examen y mini-proyecto.
- Razonamiento, transferencia, comunicación matemática y feedback específico por delante de la repetición mecánica. No dar por dominada una destreza por acertar muchas preguntas de una sola familia.
- Público adolescente de 4.º ESO. Español de España por defecto e inglés completo; tono claro, cercano y no infantilizador. Nova, estrella acompañante de Level Up.
- Solo ordenador/portátil personal: aprovechar el ancho para comparar tablas, gráficas y explicaciones; no dedicar desarrollo ni pruebas a interfaces específicas de iPad o móvil. Teclado, foco visible, contraste y lectura sin depender exclusivamente del color. Probar Chromium y WebKit en resoluciones habituales de portátil.
- HTML estático local y publicable por URL, sin registro, servidor, base de datos, IA, React ni dependencias de red en tiempo de ejecución. HTML/CSS/JS nativos, MathML o composición matemática equivalente, SVG. Se permiten módulos fuente y herramientas de compilación/pruebas si producen un solo HTML autocontenido.
- No diseñar un CAS, editor de programación, hoja de cálculo completa, calculadora científica completa ni editor gráfico general. No añadir derivadas, límites, regresión avanzada, póster completo, simulación sonora real ni autocorrección semántica de texto libre. No usar códigos locales como evidencia fiable ni para recompensas externas de valor.

## 2. Navegación y diseño

Marca Level Up, Nova, paleta luminosa morado/menta/melocotón/lila, tarjetas redondeadas, contraste legible. Referencias de interfaz: `referencias/radicales.html`, `referencias/monica.html`, `referencias/racionalesMYP4.html`. Adoptar el acceso libre y cobertura de variantes de Racionales, no el bloqueo secuencial de Radicales. No copiar código sin valorar su adecuación.

Inicio: acción principal de continuar; seis tarjetas (nombre, contenidos, progreso); Prepara el examen; Mi progreso; herramientas; guardar/recuperar; idioma y ajustes. Sin secciones adicionales principales. Cada espacio muestra cuatro destrezas; todas son accesibles desde el principio. En cada destreza: Aprender / Practicar / Demostrar lo que sabes como entradas al mismo recorrido, no tres aplicaciones duplicadas. Secuencia recomendada: explicación breve con pregunta, ejemplo o exploración, práctica guiada, desafío autónomo/transferencia. Las indicaciones se retiran progresivamente. Mostrar siempre la destreza y las etiquetas. Botones coherentes: volver al espacio, menú, siguiente actividad; reanudar exactamente lo pendiente. Recomendación: retomar actividad pendiente > variantes esenciales sin demostrar > próxima destreza. El progreso también permite navegar directamente a cada destreza.

Etiquetas literales ES: `📝 Examen`, `📚 Temario`, `🔬 Proyecto`, `⭐ Ampliación · Extra`. EN: `📝 Exam`, `📚 Syllabus`, `🔬 Project`, `⭐ Extension · Extra`. No usar «Currículo» como etiqueta de alumno ni «Ampliación · Opcional». Las etiquetas pueden coexistir. Clasificación por actividad, no declarar extra toda una destreza mixta. Temario se basa en los saberes aportados, no en una verificación legislativa externa. Examen se refiere al formativo aportado. Proyecto identifica los aprendizajes necesarios para el mini-proyecto: por decisión aprobada se mantienen fundamentales aunque no estén expresamente en el examen o como saber independiente. Los contenidos que exceden estos tres alcances son extra; una ficha de práctica puede contener contenidos extra. 23 destrezas fundamentales y 4.3 enteramente extra. Progreso de ampliaciones separado; ninguna es necesaria para el 100 % fundamental, sellos fundamentales o simulacro fiel.

## 3. Motores compartidos

Usar datos declarativos por actividad/familia: ID estable, destreza, variante(s) esenciales, etiquetas y dificultad, semilla/parámetros serializables, enunciado y datos, tipo de entrada, solución/oráculo, condiciones, precisión, feedback y errores aplicables, ayudas, explicación, evidencias exigidas y permisos de herramientas. Identidad de instancia basada en contenido matemático y contexto pertinente, no solo en un ID aleatorio o idioma. No considerar distintos dos ejercicios idénticos con diferente formato, semilla o traducción. No generar variantes matemáticamente inválidas; reservar valores inválidos para ejercicios de existencia deliberados.

Tipos reutilizables: respuesta numérica/fraccionaria, selección/clasificación, plantilla matemática estructurada, pasos guiados, tabla editable, laboratorio/gráfica, reflexión escrita. Aceptar coma y punto decimal no ambiguos, signo menos Unicode y fracciones equivalentes cuando proceda; comprobar formato, finitud, denominador no nulo, dominio y unidades exigidas. Fracciones exactas para exponentes/coeficientes/valores racionales; evitar tolerancias absolutas indiscriminadas para magnitudes pequeñas. Aproximaciones según precisión indicada, conservar valores internos sin redondear. Cuando se requiera usar datos aproximados facilitados, la solución esperada parte de ellos. Plantillas de factores y exponentes para álgebra; aceptar orden equivalente, signos y representaciones equivalentes si se ajustan a la consigna. No ejecutar entradas del alumno (eval o equivalentes). Validación por campo y feedback localizado. Distinguir equivalencia matemática de forma pedida. En caso de diagnóstico ambiguo decir «revisa…», no atribuir un pensamiento al alumno con certeza. No identificar como error un campo vacío/inválido antes de una entrega de respuesta válida; no revelar solución sin petición o fase de corrección.

Motor gráfico SVG único: escalas lineales y logarítmicas positivas, funciones y datos; transformar coordenadas reales, no índices de fila; indicar variable/unidad/escala, marcar valores reales en eje log, no omitir silenciosamente datos incompatibles, representar valores positivos menores que 1, mantener proporción de ejes al mostrar simetría. Puntos seleccionables por clic y alternativa de teclado/campos; no editor de gráficos general. Distinguir función logarítmica, eje logarítmico y datos transformados en eje lineal.

Caja de herramientas global: calculadora de potencias, log, ln y cambio de base; explorador de funciones; comparador de escalas; tabla de propiedades con condiciones y ejemplos. Reusar laboratorios. Calculadora deshabilitada donde se exija cálculo exacto sin ella y durante simulacro fiel (no herramientas internas que desvelen soluciones); en otras actividades usar permisos explícitos. No afirmar que se puede controlar una calculadora externa. Teoría general y ejemplos distintos accesibles cuando corresponda a práctica, no durante un simulacro sin ayudas.

## 4. Ayudas, recuperación y evaluación de dominio

Tres niveles: (1) orientación general que no proporciona un paso específico, (2) pista específica que proporciona información de esa instancia, (3) procedimiento/solución completa. Leer teoría, consultar ejemplos de otros datos o herramientas permitidas y pista general no penaliza autonomía. Pista específica o solución, o cualquier respuesta matemática incorrecta en la misma instancia, impiden que dicha instancia cuente como independiente aunque se corrija. Una vez revelada solución, ofrecer una nueva instancia análoga para demostrar el aprendizaje. Mantener el estado de ayudas/errores al recargar, cambiar de idioma o navegar. No borrar ayudas/errores cerrando una pista. El alumno conserva crédito de práctica y esfuerzo; no pierde dominio anterior, no hay vidas, rachas obligatorias ni bloqueos. Los intentos fallidos no son una vía de explotación de logros.

Estados por destreza: Por explorar (Not explored), En desarrollo (Developing), Autónomo (Independent), Consolidado (Consolidated). Al iniciar trabajo, en desarrollo. Autónoma: mínimo dos instancias nuevas independientes correctas Y todas las variantes esenciales cubiertas independientemente; un ejercicio puede acreditar varias variantes si exige sus evidencias reales. Consolidada: mínimo tres independientes y al menos una nueva evidencia independiente después de adquirir autonomía (no conceder ambos estados en el mismo evento). Por tanto, si cubrir variantes exige cinco instancias, se necesita al menos una posterior para consolidar. No degradar estados por fallos posteriores. Mantener conjunto de instancias y evidencias ya acreditadas; repetición no aporta nuevo dominio. No exigir extras para cubrir variantes fundamentales.

Excepción 6.4: dos expedientes distintos completados para autonomía, al menos uno con apartados matemáticos objetivos independientes (sin errores ni ayuda específica); tercero distinto completado con evidencia objetiva independiente para consolidar. Las reflexiones y autoevaluación forman parte de completar recorrido, pero no son evidencias automáticas de calidad matemática. No exigir los cinco expedientes.

Repaso y simulacros pueden aportar evidencias solo cuando las instancias son nuevas, correctas, sin ayuda específica ni errores, y acreditan la variante realmente demostrada. No usar nota global como sustituto de cobertura. Revisión de simulacro corregido no es un intento nuevo ni evidencia independiente. Si una parte de un ejercicio falla, se podrá reconocer crédito parcial en simulacro sin conceder automáticamente autonomía de esa actividad.

## 5. Repaso, simulacro y reto global

Tres modalidades, sin añadir nuevas secciones principales:

1. Repaso inteligente (reglas, no IA): errores pendientes de superar, variantes esenciales pendientes, destrezas en desarrollo, mantenimiento. Filtro examen o recorrido fundamental; extras solo si se seleccionan expresamente. Sesión de 5–10 actividades, se puede terminar antes, feedback inmediato y ayudas.
2. Simulacro fiel: estructura y dificultad del `Examen formativo logaritmos.pdf`, instancias nuevas sin copiar literalmente. 6 cálculos directos (3 pt), 4 operaciones (2 pt), 3 conversiones a logaritmo (1,5 pt), 3 parejas distintas válidas de una ecuación (1,5 pt), problema de sonido (2 pt). Total 10. Sin corrección ni pistas hasta entregar. Permitir blanco, navegación entre preguntas, edición antes de entregar, reanudación, sin límite temporal ni premio por velocidad. Mostrar tiempo solo como referencia si se implementa. Entrega original inmutable en historial; revisión posterior separada, sin crédito de simulacro nuevo. Informe orientativo /10, desglose, respuestas y procedimientos, enlaces a repaso de puntos débiles. No nota oficial ni predicción garantizada.
3. Reto global: existencia, propiedades, cambio de base, ecuaciones exponenciales, gráficas y aplicaciones, no se confunde con examen fiel. Fundamental por defecto; ampliaciones activables. No añadir un examen seguro.

### Rúbrica objetiva del simulacro fiel (aprobada)

- Cada cálculo directo: 0,25 procedimiento + 0,25 resultado (6 × 0,50).
- Cada operación: 0,25 procedimiento + 0,25 resultado (4 × 0,50).
- Cada conversión: 0,50 por equivalencia completa correcta (3 × 0,50). Validar las tres posiciones de la incógnita; indicar dominio si base desconocida.
- Cada pareja positiva válida y distinta: 0,50 (máximo tres). Duplicados no puntúan adicionalmente; aceptar equivalencias numéricas y no solo soluciones listadas.
- Sonido: 4 × 0,50: aumento de nivel al duplicar intensidad, nivel al duplicar dB, comparación cuantitativa, interpretación objetiva razonada. Ofrecer justificación libre con modelo y autorrevisión, sin puntuación automática. Para el reparto conceptual, 1 pt de cálculo/procedimiento y 1 pt de comparación/interpretación.

Procedimiento y resultado se valoran por separado y con sentido matemático; no pedir dos campos idénticos que solo repiten una respuesta. Usar pasos breves estructurados, permitir estrategias válidas distintas. No dar puntos por campos vacíos o inválidos. Mostrar suma exacta y desgloses coherentes (múltiplos de 0,25 o 0,50 según apartado). Una práctica orientativa no puede verificar el razonamiento manuscrito completo: hacer explícita esa limitación.

Sonido: proporcionar siempre nivel inicial concreto (p. ej., 40 dB), referencia de intensidad si se necesita; duplicar intensidad añade 10 log(2) ≈ 3,01 dB; duplicar 40 dB da 80 dB (intensidad ×10 000 respecto de la inicial). No equiparar factor de intensidad con factor de volumen percibido. Diseñar niveles iniciales positivos apropiados para comparar, sin asumir la conclusión para cualquier nivel.

## 6. Mi progreso y logros

Panel: número y porcentaje de destrezas fundamentales con estado autónomo o consolidado /23; número de consolidadas /23; desglose por espacio (4,4,4,3,4,4 fundamentales), acceso a destrezas y detalle de variantes pendientes; extras separados; esfuerzo y dominio por separado. Indicadores derivados del estado real, no contadores decorativos o hardcodeados.

Huellas de esfuerzo (IDs técnicos sugeridos estables):
- `eff_first` Primera huella: primera actividad de aprendizaje completada.
- `eff_explorer` Explorador: trabajar al menos una destreza en cada uno de los seis espacios.
- `eff_repair` Reparador de errores: superar dificultad resolviendo posteriormente una variante nueva.
- `eff_growth` Superación personal: alcanzar autonomía en destreza que costaba anteriormente.
- `eff_curious` Mente curiosa: completar investigación y revisar conclusiones.

Sellos de dominio:
- `master_exp` Maestro del exponente: autonomía en espacios 1 y 2.
- `master_props` Arquitecto de logaritmos: autonomía en las cuatro destrezas del espacio 3.
- `master_paths` Infinitos caminos: autonomía en las tres fundamentales del espacio 4.
- `master_world` Más allá de los números: autonomía en espacios 5 y 6.
- `master_all` Visión global: autonomía en las 23 fundamentales.

Los sellos son únicos por condición; huellas pueden contar nuevas experiencias que cumplan condiciones, con deduplicación y sin premiar pulsaciones, pistas abiertas o repetición de instancia. Las condiciones de dificultad deben proceder de errores naturales previamente registrados, no de una cuota obligatoria de fallos. No exigir huellas de recuperación para completar el recorrido. Sin economía, monedas, compras, PKM ni canje en esta versión. Identificadores internos estables para eventual integración, sin darles valor probatorio.

## 7. Persistencia e idiomas

Clave de almacenamiento estable, independiente del nombre de archivo, con versión de esquema. Guardado automático: actividad/instancia y parámetros, respuestas y campos parciales, etapa, ayudas/errores, evidencia y cobertura, progreso extra, logros, idioma/preferencias, investigaciones y borradores, simulacros pendientes y entregas originales/revisiones. Cambiar de idioma no genera nueva instancia ni altera respuestas/evidencia. Exportar JSON portable. Importar mediante validación completa antes de sustituir; rechazar datos incompletos/incompatibles/malformados, sin destruir progreso existente. Confirmación previa cuando haya progreso, ofrecer exportar respaldo. Manejar almacenamiento no disponible, errores de cuota y datos corruptos con aviso comprensible y opción de exportar; no fingir que se guardó. Migraciones futuras explícitas y probadas; no cambiar clave en una actualización. Guardado web ligado a origen/navegador; no garantizar persistencia en modo privado, otro origen, otro dispositivo, borrado de datos o distintos file://. Comprobar conflictos entre pestañas sin sobrescribir silenciosamente progreso reciente.

Todos los enunciados, feedback, ayuda, botones, etiquetas gráficas, unidades y avisos en ES/EN. No cambiar valor de respuesta al traducir; formato decimal de presentación localizado. MathML o representación equivalente, no sintaxis informática cruda para matemáticas. Etiquetas accesibles para campos. No enviar datos de alumnos a terceros.

## 8. Plan de desarrollo y aceptación

P0, P1a–P1d: aprobados. I1 motor común e interfaz; I2 espacios 1–2; I3 espacios 3–4; I4 espacio 5; I5 espacio 6; I6 repaso, simulacros y logros completos; F1 auditoría transversal matemática/pedagógica/técnica; F2 correcciones, publicación del HTML definitivo. No implementar todas las familias en I1. Usar una rama por bloque, informar archivos/commit y resultados, no fusionar sin aprobación docente. Mantener el HTML ejecutable en cada fase; lo pendiente se muestra como pendiente, nunca como completado o botón roto. Evitar auditorías redundantes: pruebas específicas y regresión afectada por bloque, cobertura integral en F1/F2. Si el entorno no permite pruebas de navegador, informar qué no se ejecutó y comandos reproducibles, no inventar PASS.

Pruebas: oráculo matemático independiente de generadores, casos válidos/incorrectos/ambiguos, cobertura, deduplicación, ayudas, transición de autonomía a consolidación, 23 fundamentales + extra, score e historial, persistencia de borradores y reanudación, importación válida/inválida/confirmación, idiomas, navegación, contraste y teclado, Chromium/WebKit portátil, funcionamiento offline sin peticiones externas. En cada entrega: estado, cambios exactos, evidencia de pruebas ejecutadas y limitaciones, ruta del HTML y commit. No publicar los PDFs de terceros ni incluirlos en el HTML final; repositorio de referencia privado. Generar enunciados y diseños originales.

## 9. Materiales y decisiones de coherencia

Carpeta `referencias/material_didactico/`: 15 PDFs aportados (introducción, tres teorías, dos fichas de ejercicios generales, ficha de aplicaciones, saberes Aragón, MathBits, examen formativo, mini-proyecto y proyecto, dos rúbricas docentes ES/EN y coevaluación). Leer los originales pertinentes por fase. Para P1d, examen de dos páginas fechado 13/01/2025: estructura descrita en §5. Para currículo: A.2 (operaciones inversas y parejas), D.1–D.5 (patrones, modelos, representaciones), D.6 (pensamiento computacional). La función logarítmica puede introducirse adicionalmente según el documento; no exigir un estudio completo. Para proyecto: cinco contextos y criterios A, C, D; no generar calificación MYP automática.

Inconsistencias identificadas durante el diseño: referencias de intensidad distintas (examen 10^-6, tabla del proyecto 10^-10); usar normalmente 10^-12 W/m² en nuevos ejercicios e indicar siempre el valor, nunca mezclar. Si se usa otra referencia explícita, respetarla sin presentarla como umbral físico estándar. W/m² es intensidad, no potencia; dB es nivel, no percepción de volumen. Distinguir visualizaciones de seguidores, cantidades acumuladas de tasas, datos exactos/simulados de datos reales. En intervalos temporales desiguales no comparar cocientes sin normalizar por duración. Enfriamiento: si se pide intervalo, definir rango de temperatura; si solo se da un valor, pedir instante. Estas decisiones son adaptaciones pedagógicas aprobadas, no correcciones de los archivos fuente.

