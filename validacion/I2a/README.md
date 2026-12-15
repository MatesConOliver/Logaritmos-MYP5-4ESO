# I2a · Descubre los logaritmos

Se partió de la fusión `42734eb` en `main`. El archivo publicable es [logaritmosMYP5.html](../../logaritmosMYP5.html). Los dos programas de pruebas y las capturas se usan para la revisión y no se necesitan para ejecutar la aplicación.

## Recorrido y evidencia

| Destreza | Variantes | Instancias | Evidencia solicitada |
|---|---:|---:|---|
| 1.1 El exponente perdido | 5 | 49 | Exponente exacto. Se aceptan fracciones equivalentes y decimales exactos. |
| 1.2 ¿Qué es un logaritmo? | 3 | 28 | Identificación, valor con verificación y elección de la operación para tres incógnitas. |
| 1.3 Dos formas de decir lo mismo | 6 | 76 | Tres campos por igualdad. La x debe conservar su papel, con restricción explícita si es la base. |
| 1.4 Existencia, signo y tamaño | 5 | 60 | Distinguir condiciones incumplidas, valores especiales e intervalos cualitativos. |

Las 213 instancias se generan con parámetros acotados. La identidad incluye la tarea matemática y sus datos normalizados. Cambiar de etapa o de idioma no crea otra evidencia. Las actividades de 2.1 siguen siendo las cuatro demostraciones anteriores. Los demás contenidos siguen marcados como pendientes.

Se conservaron los criterios de I1 y la clave de almacenamiento. El esquema 2 añade los dos laboratorios. Al leer una partida de la versión 1 se incorporan estados iniciales para los laboratorios y se mantienen las actividades. Los laboratorios permiten experimentar sin bloquear el recorrido ni otorgar dominio.

## Comprobaciones

Pruebas con Chromium 156.0.8078.79 y Playwright, sin conexión. El navegador recibe el HTML desde memoria. Se comprobaron ventanas de 1280 × 800 y 1366 × 768. Las capturas son de página completa y pueden incluir contenido por debajo del primer pliegue.

| Comprobación | Resultado |
|---|---|
| Oráculo en Python con fracciones exactas para las 213 instancias, respuestas correctas y una modificación incorrecta por campo | PASS |
| Diagnósticos E01–E07, error genérico, conservación de x, condiciones de base y equivalencias | PASS |
| Recorridos independientes por las 19 variantes, autonomía, evidencia posterior y consolidación tras recargar en las cuatro destrezas | PASS |
| Teclado, respuestas parciales, cambio de idioma, pista específica, solución y nueva instancia análoga | PASS |
| Predicción y conclusión en ambos laboratorios, modificación de parámetros, signo y posición en la recta | PASS |
| Migración de un borrador de I1 con ayuda y error, validación de datos de laboratorio | PASS |
| Recorrido inicial y selección de variantes, generación de vistas de las tres etapas con ayudas en ambos idiomas | PASS |
| Regresión de I1, 20 comprobaciones, incluidas importación, deduplicación, ampliaciones, conflictos entre pestañas y cuota | PASS |
| Ejecución sin solicitudes externas ni errores de página en las pruebas | PASS |

El oráculo busca exponentes racionales comprobando la igualdad exacta entre potencias enteras. Para las conversiones compara las posiciones requeridas con la entrada, sin resolver la incógnita. Durante la revisión se retiró el caso degenerado de base desconocida con exponente cero. La prueba anterior de I1 se ajustó en dos puntos para reconocer las destrezas ya disponibles y seguir comprobando las ocho instancias originales en el catálogo ampliado.

## Revisión como principiante

Se recorrió la aplicación desde una partida vacía. Se empieza contando factores y se llega al concepto mediante la pregunta por el exponente. Al introducir otra variante desde la secuencia se ofrece su explicación. Se compactaron las tres respuestas de identificación y se revisó el error de signo con base fraccionaria. El alumnado puede consultar otro ejemplo o solicitar una pista graduada. La revisión fue técnica y pedagógica, sin sesión con estudiantes reales.

[Espacio 1](espacio.png) · [Error y ayuda de Nova](exponente.png) · [Concepto](concepto.png) · [Máquina de exponentes](maquina.png) · [Conversión](conversion.png) · [Laboratorio del signo](signo.png)

## Reproducción y límites

Desde la raíz, en un entorno con Python, Playwright y Chromium:

```sh
python3 tests/i1.py
python3 tests/i2a.py --screens /tmp/capturas-i2a
```

La política de Chromium impidió abrir directamente el archivo local con `ERR_BLOCKED_BY_ADMINISTRATOR`. WebKit carecía de ejecutable. En un equipo que permita archivos locales y la descarga de navegadores se pueden repetir estas comprobaciones adicionales de I1:

```sh
python3 -m playwright install chromium webkit
python3 tests/i1.py --file
python3 tests/i1.py --webkit
```

El banco es finito. Si se agotan todas las instancias de una variante con errores o pistas específicas, las revisiones conservan el trabajo y no generan evidencia independiente adicional.
