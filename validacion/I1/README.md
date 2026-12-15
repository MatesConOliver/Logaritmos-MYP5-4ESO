# I1 · Validación de la revisión visual

La revisión parte de `c1669f4`. Se recuperaron la marca y el encabezado de Radicales, su paleta y sus controles. Se conservan las seis tarjetas de Logaritmos con los iconos de DESTREZAS.md. El SVG de Nova coincide literalmente con el de Radicales. Mónica comparte el mismo SVG y Racionales usa otra expresión para traducir la etiqueta accesible.

El HTML sigue siendo autónomo. Los cambios de presentación incluyen el color del trazo de las gráficas. Se mantienen los cálculos, las reglas de dominio, los identificadores, el guardado y la batería original de pruebas.

## Capturas

| Ventana | Menú | Destreza 2.1 | Práctica con orientación y pista específica |
|---|---|---|---|
| 1280 × 800 | [Menú](menu-1280.png) | [Destreza](destreza-1280.png) | [Nova](ayuda-1280.png) |
| 1366 × 768 | [Menú](menu-1366.png) | [Destreza](destreza-1366.png) | [Nova](ayuda-1366.png) |

Las capturas incluyen toda la página. En ambas ventanas el encabezado ocupa una fila, las seis tarjetas caben en la primera pantalla y se verificó la ausencia de desplazamiento horizontal en estas tres vistas.

## Regresión

Chromium 156.0.8078.79 con Playwright sin red. Se sirvió el HTML en memoria. Desde la raíz se ejecutó `python3 tests/i1.py`. Las 20 comprobaciones informadas pasaron, incluida la prueba final de ausencia de peticiones externas.

| Comprobaciones | Resultado |
|---|---|
| Catálogo, navegación, escritorio, SVG y teclado | PASS |
| Oráculo de las demos, precisión, equivalencia, entradas inválidas y respuesta estructurada | PASS |
| Ayudas, errores, corrección y revisión | PASS |
| Deduplicación, consolidación posterior, ampliaciones y excepción 6.4 en estados aislados | PASS |
| Borradores, idioma, recarga, exportación, confirmación y rechazo de importaciones | PASS |
| Conflictos entre pestañas, datos dañados y cuota agotada | PASS |
| Funcionamiento sin red | PASS |

Dos comprobaciones adicionales quedaron bloqueadas antes de ejecutar la batería. En Chromium la política local impidió abrir el archivo directamente (ERR_BLOCKED_BY_ADMINISTRATOR). El ejecutable de WebKit no estaba instalado. Para repetirlas en un equipo con Playwright y acceso a los navegadores, ejecutar desde la raíz en un entorno de pruebas:

```sh
python3 -m playwright install chromium webkit
python3 tests/i1.py --file
python3 tests/i1.py --webkit
```

El alcance se limita a I1. El contenido completo de los espacios, las integraciones externas y los códigos de canje siguen pendientes.
