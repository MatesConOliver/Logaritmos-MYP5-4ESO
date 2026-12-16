# I6 · Prepara el examen y Mi progreso

La rama `chatgpt/i6-repaso-simulacros-logros` parte de I5, commit `a8a38affbd0b9be9d04e7810a764da889eb43cb8`. La aplicación completa sigue en `logaritmosMYP5.html`. La prueba con alumnado queda para el final del proyecto.

## Qué puede hacer el alumnado

- **Repaso inteligente.** Elegir de 5 a 10 actividades de examen, fundamentales o fundamentales con ampliación. Se priorizan errores pendientes, variantes por demostrar, destrezas en desarrollo y mantenimiento. Se aprovechan los ejercicios, ayudas y correcciones de cada espacio. Terminar antes conserva los borradores.
- **Simulacro fiel.** Resolver 15 preguntas, navegar y editar libremente, pausar, cambiar de idioma y entregar incluso en blanco. La pantalla de trabajo oculta las ayudas y las herramientas. La entrega requiere confirmación. El informe muestra el desglose, las respuestas originales, un procedimiento y enlaces a práctica nueva. La autorrevisión queda aparte. Es práctica formativa sin límite temporal y no controla herramientas externas.
- **Reto global.** Practicar existencia, propiedades, cambio de base, ecuaciones exponenciales, gráficas y aplicaciones. Se puede añadir una séptima actividad de ampliación.
- **Mi progreso.** Consultar por separado cinco huellas y cinco sellos. El dominio fundamental exige las 23 destrezas, con la regla especial de 6.4 y sin exigir extras.

## Criterios de corrección

| Bloque | Regla por pregunta | Máximo |
| --- | --- | ---: |
| 6 cálculos | 0,25 por equivalencia y 0,25 por resultado | 3 |
| 4 operaciones | 0,25 por estrategia con sus valores y 0,25 por resultado | 2 |
| 3 conversiones | 0,50 por equivalencia completa, con dominio si x es la base | 1,5 |
| 3 parejas en una ecuación | 0,50 por pareja positiva válida y distinta | 1,5 |
| Sonido | 0,50 por aumento, nivel, factor e interpretación. Texto libre sin puntuación | 2 |

Se usa el examen formativo para la estructura y el nivel. Los datos se generan localmente. En sonido se da la referencia de 10⁻¹² W/m² y una aproximación de log₁₀(2). La intensidad, el nivel y la percepción se distinguen en la corrección.

Los cálculos acreditan únicamente las variantes ejercitadas en 2.1 y 2.3. Las operaciones se asignan a 3.4 según la estrategia demostrada. Las conversiones aportan evidencia en 1.3, las parejas en 4.4 con bases diferentes y el razonamiento sobre duplicaciones en 6.1. La puntuación parcial no acredita la pregunta completa. Se buscan datos aún no usados. Cuando se agota una familia finita puede reaparecer como práctica sin nueva evidencia. Las ocho primeras series con perfil vacío contienen 120 preguntas diferentes.

## Guardado

Se mantiene la clave `levelup.logarithms`. El esquema v8 añade el borrador, las entregas, las anotaciones, la sesión activa y la posición cronológica de los nuevos errores. Se migran los datos de v7 y se mantienen las migraciones anteriores. Los totales y logros se recalculan a partir de las evidencias. La versión anterior de la app no abre exportaciones v8. Conviene conservar la copia v7 si se quiere volver atrás.

## Validación reproducible

Desde la raíz del repositorio con Node 20 o posterior, en una copia que incluya el historial de I5.

```sh
git show a8a38affbd0b9be9d04e7810a764da889eb43cb8:logaritmosMYP5.html > /tmp/logaritmos-i5.html
node tests/i6.cjs /tmp/logaritmos-i5.html
```

**Ejecutado.** 12 bloques superados con Node 24.24.0. El banco de pruebas ejecuta el JavaScript del propio HTML con elementos de interfaz y almacenamiento simulados. Se contrastaron 350 variantes en cada idioma con cálculos independientes, puntuaciones parciales, estrategias, duplicados, dominio, entrega en blanco, totales de 10 y 8,25, navegación, cambio de idioma, recarga, revisión separada, filtros, ayudas, recuperación de errores y rechazo de copias malformadas. Para los sellos se usaron evidencias sintéticas de las 23 destrezas. El perfil de migración se generó con el HTML de I5 y conservó 49 resultados y 23 borradores. No se usaron datos de alumnos. Se verificaron también la sintaxis de las pruebas Python y la estructura de 36 fragmentos HTML en ES y EN con un analizador HTML.

**Pendiente en navegador.** Playwright no pudo iniciar Chromium ni WebKit porque faltan los ejecutables y el entorno impidió la descarga. El análisis del HTML y la simulación de eventos no comprueban presentación, foco, descargas ni tráfico en un navegador real. No se generaron capturas. Con Playwright y los navegadores instalados, los comandos son los siguientes.

```sh
python tests/i6.py --engine chromium --screens validacion/I6/capturas
python tests/i6.py --engine webkit --screens validacion/I6/capturas
```

Se actualizaron las expectativas de migración de las pruebas I2a, I3a, I3b, I4 e I5. Sus recorridos de navegador quedan pendientes junto con la auditoría transversal F1. No se han modificado los documentos de diseño ni los materiales de referencia.
