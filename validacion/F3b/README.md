# F3b · Huellas, sellos y Detectives de errores

**16 de diciembre de 2026.** La [aplicación autocontenida](../../logaritmosMYP5.html) ofrece seis huellas, seis sellos de espacio y el sello global. Cada logro tiene un único código para Pokemáticos. La rama `chatgpt/f3b-logros-y-taller` parte de [F3, 1e38863](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/commit/1e38863b537749955b7f512df330a41e6e2e2b46). El identificador Git del HTML es `44a0375888296ea7c89fd127eea7b124f6ff431f`.

## Guía para el alumnado

En **Mi progreso**, cada tarjeta indica el objetivo, el avance y el siguiente paso. Cuando lo consigas, pulsa **Ver código**. Solo necesitas el ID público de Pokemáticos si quieres generar un código. En el perfil de Pokemáticos, abre **Redeem Code** para canjearlo si el profesor ha activado la actividad en tu clase.

Una respuesta independiente se obtiene al resolver correctamente un ejercicio nuevo sin errores, pistas específicas ni solución. Puedes leer la teoría, consultar la orientación general y usar las herramientas permitidas.

### Huellas de esfuerzo

| Huella | Cómo conseguirla | ID |
|---|---|---|
| Primera huella | Completa tu primera actividad, incluso con ayuda. | H01 |
| Explorador | Completa al menos una actividad en cada uno de los seis espacios. | H02 |
| Reparador de errores | Tras un error, resuelve sin apoyo otro ejercicio del mismo tipo con datos diferentes. Si llegas al final sin esta huella, puedes obtenerla en el espacio adicional. | H03 |
| Superación personal | Suma 12 destrezas fundamentales entre consolidadas y autónomas tras superar un error. Cada destreza cuenta una sola vez. | H04 |
| Mente curiosa | Completa un expediente de 6.4 con reflexión y autorrevisión. | H05 |
| Más allá del reto | Completa al menos tres actividades diferentes de ampliación, de dos o más destrezas. Resuelve una de ellas sin apoyo. | H06 |

**Ejemplo de Superación personal.** Si tienes siete destrezas consolidadas y otras cinco autónomas en las que superaste errores antes de alcanzar la autonomía o al conseguirla, ya tienes doce. Si consolidas una de esas cinco, pasarás a ocho más cuatro. También puedes obtener la huella con doce consolidadas sin haber fallado nunca. Las ampliaciones no cuentan para este objetivo.

### Sellos de dominio

Para cada sello, alcanza el nivel Autónomo o Consolidado en las destrezas fundamentales indicadas. El repaso y el simulacro también pueden aportar evidencias. No necesitas ampliaciones ni las seis huellas.

| Sello | Destrezas necesarias | ID |
|---|---|---|
| Descubridor de logaritmos | Las cuatro del espacio 1 | S06 |
| Maestro del exponente | Las cuatro del espacio 2 | S01 |
| Arquitecto de logaritmos | Las cuatro del espacio 3 | S02 |
| Infinitos caminos | Las tres fundamentales del espacio 4, sin 4.3 | S03 |
| Domador de escalas | Las cuatro del espacio 5 | S07 |
| Más allá de los números | Las cuatro del espacio 6 | S04 |
| Visión global | Las 23 fundamentales | S05 |

### Espacio adicional

Al llegar a **23 de 23** se abre **Detectives de errores** desde el inicio y Mi progreso. Está disponible también para quien ya tenga los trece logros. No altera el porcentaje de dominio ni concede un sello.

Hay 24 casos sobre propiedades, conversión entre logaritmos y potencias, exponentes negativos y condiciones de existencia. En cada uno hay que localizar el primer paso incorrecto, explicar el fallo, resolver el ejercicio y comprobar el resultado. Puedes cambiar de caso, continuar más tarde y repetir uno terminado.

El primer caso completo concede **Reparador de errores** si no lo tenías. Es el mismo H03 que se consigue al superar un error propio. Los fallos en este taller no generan dificultades pendientes en los seis espacios.

## Guía docente y compatibilidad

- El [catálogo de 13 actividades](../../catalogo-pokematicos-logaritmos.json) mantiene el origen `LOGM5`. **Los puntos los elige el docente.** Los 10 puntos de cada fila son los valores provisionales de la plantilla. No se asignan desde el HTML.
- En **Activity Catalogue → Bulk Upload / Presets → Paste JSON** pega el contenido y pulsa **Parse JSON into Preview**. Elige los puntos y revisa la clase, las filas seleccionadas y los indicadores de activación antes de cargar.
- Si ya importaste F3, las filas nuevas son H06, S06 y S07. Para mantener los valores personalizados, revisa las entradas existentes antes de volver a cargarlas. Actualiza en particular las descripciones de H03, H04, S01 y S04. Los diez identificadores anteriores siguen generando exactamente los mismos códigos para un mismo ID público.
- H04 se calcula de nuevo a partir de las evidencias. Puede volver a aparecer pendiente si antes se obtuvo con una sola destreza. Los canjes anteriores en Pokemáticos permanecen intactos. Se mantienen los criterios matemáticos, las respuestas y la clave `levelup.logarithms`.
- El guardado sigue en v9 hasta abrir el espacio nuevo por primera vez. A partir de entonces se usa **v10** para conservar respuestas parciales y casos resueltos. Conviene guardar una copia anterior si se quiere volver a utilizar una versión antigua del HTML. La importación comprueba el desbloqueo y valida las respuestas de cada caso. El ID público permanece fuera del guardado.

## Verificación

[Registro de ejecución](resultados.txt) · [Pruebas de progreso y casos](../../tests/f3b.cjs) · [Comprobaciones de estructura y navegador](../../tests/f3b.py) · [Compatibilidad con Pokemáticos](../../tests/f3.cjs)

Se utilizaron perfiles sintéticos y los cálculos de referencia de las pruebas anteriores. Las comprobaciones específicas cubrieron lo siguiente.

- Sello por espacio, ausencia de requisito extra, espacio adicional oculto con 22 destrezas y disponible con 23, permanencia con los 13 logros y un único H03 por ambos recorridos.
- Umbral de 11 y 12 consolidadas, suma mixta de 11 y 1, paso de una destreza recuperada a consolidada sin doble cómputo. En ampliación se probaron por separado el número de actividades, la variedad de destrezas y la independencia.
- Cuatro fases de los 24 casos, respuestas incorrectas y correctas, borradores, repetición, recarga v10 e importaciones inválidas. Se analizaron 240 fragmentos HTML, cinco vistas por caso en dos idiomas.
- Se contrastaron los 13 códigos con las funciones de Pokemáticos de [la revisión usada en F3](https://github.com/MatesConOliver/Pokematicos/commit/c5bb70782f685809feb4ecea91b2e14f267863f6). El servicio con almacenamiento simulado aceptó los 13 primeros canjes y rechazó las 13 repeticiones. No se cambiaron cuentas ni clases reales.
- Se repitieron las pruebas matemáticas sobre 3.835 actividades y las regresiones de I6 y F2. La ejecución de F2 incluye JavaScriptCore con interfaz simulada.

**Pendiente de navegador.** Playwright no pudo arrancar Chromium ni WebKit porque faltan los ejecutables. El análisis del marcado no comprueba el aspecto en pantalla, el foco, la lectura de las fórmulas, el portapapeles ni el tráfico real. No se han generado capturas.

Para repetir la prueba específica desde la raíz de la rama con historial completo, Node 20 o superior, Python y lxml, ejecutar los siguientes comandos. Los dos últimos requieren Playwright con sus navegadores instalados. Las pruebas previas de cálculo y canje se reproducen con los comandos de [F2](../F2/README.md) y [F3](../F3/README.md).

```sh
git show 1e38863b537749955b7f512df330a41e6e2e2b46:logaritmosMYP5.html > /tmp/logaritmos-f3.html
node tests/f3b.cjs /tmp/logaritmos-f3.html /tmp/clean3b.json
python tests/f3b.py /tmp/clean3b.json
python tests/f3b.py /tmp/clean3b.json --engine chromium
python tests/f3b.py /tmp/clean3b.json --engine webkit
```
