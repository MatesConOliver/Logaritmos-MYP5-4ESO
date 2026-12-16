# F3 · Códigos de recompensa de Logaritmos

La rama `chatgpt/f3-codigos-pokematicos` parte de [F2, 0356ab6](https://github.com/MatesConOliver/Logaritmos-MYP5-4ESO/commit/0356ab637d839dbd62390ac0578a73a028a7657f). El [HTML autocontenido](../../logaritmosMYP5.html) genera códigos opcionales para los diez logros existentes. La comprobación de compatibilidad se hizo con el código de Pokemáticos y una clase simulada. **Falta cargar el catálogo en cada clase que vaya a utilizar el canje.** No se ha modificado ninguna clase ni cuenta real.

## Activación docente

1. Abrir [catalogo-pokematicos-logaritmos.json](../../catalogo-pokematicos-logaritmos.json) y copiar el contenido íntegro del archivo en texto plano.
2. En la clase elegida de Pokemáticos, abrir **Activity Catalogue → Bulk Upload / Presets → Paste JSON**.
3. Pegar el contenido y pulsar **Parse JSON into Preview**. Revisar que aparecen diez actividades del origen `LOGM5`. Si ya hay entradas con esos identificadores, revisar sus valores antes de actualizar la clase.
4. Ajustar los puntos y las casillas de activación en la vista previa. El archivo propone **10 puntos base por logro**, el valor inicial del formulario de Pokemáticos. Las diez actividades vienen marcadas como activas en el archivo. Los puntos no forman parte del código y se pueden ajustar sin editar el HTML. Los multiplicadores de cada alumno dependen de Pokemáticos.
5. Con la clase y las actividades correctas seleccionadas, pulsar **Upload 10 Activities to Class**. Comprobar el resultado primero con un perfil de prueba. Un canje real modifica el saldo y el historial de ese perfil.

| Huella | ID | Sello | ID |
|---|---|---|---|
| Primera huella | H01 | Maestro del exponente | S01 |
| Explorador | H02 | Arquitecto de logaritmos | S02 |
| Reparador de errores | H03 | Infinitos caminos | S03 |
| Superación personal | H04 | Más allá de los números | S04 |
| Mente curiosa | H05 | Visión global | S05 |

Conservar exactamente los identificadores al importar. Un logro corresponde a una actividad del catálogo. Volver a practicar, cambiar de idioma o copiar varias veces el mismo código no genera actividades nuevas.

## Uso por el alumnado

1. Copia tu **Public ID** en tu perfil de Pokemáticos, en **Settings & PIN**. No escribas tu PIN, nombre o correo.
2. Abre **Mi progreso** en Logaritmos. Elige un logro conseguido y pulsa **Ver código**. También puedes introducir tu ID antes de elegir el logro.
3. Pulsa **Copiar código** y pégalo en **Perfil → Redeem Code** de Pokemáticos. Si el navegador no permite la copia automática, el código queda seleccionado para copiarlo con Ctrl+C o ⌘C.
4. Si compartes el equipo, pulsa **Olvidar ID** al terminar. Esta acción borra el identificador de la sesión. El progreso de la aplicación permanece en ese perfil del navegador.

Se puede estudiar sin ID. Si ya tenías logros en F2, puedes recuperar sus códigos directamente. El identificador se mantiene en memoria mientras la página está abierta y se elimina al recargar o importar un progreso. No se guarda en el JSON ni en el almacenamiento local. La aplicación conserva el esquema v9 y la clave `levelup.logarithms`.

## Qué se ha probado

[Resultados de ejecución](resultados.txt) · [Prueba de integración](../../tests/f3.cjs) · [Prueba de navegador](../../tests/f3.py)

- El perfil de prueba se construyó con el HTML anterior de F2, respuestas de referencia, un error recuperado, las 23 destrezas autónomas y los diez logros. Al cargarlo en F3 el estado coincidió íntegramente. También se ensayó un perfil vacío y el primer logro recién conseguido.
- Los diez códigos generados coincidieron exactamente con el [generador y decodificador de Pokemáticos](https://github.com/MatesConOliver/Pokematicos/blob/c5bb70782f685809feb4ecea91b2e14f267863f6/src/utils/rewardCodeUtils.js). Se verificaron los identificadores de origen, actividad y alumno. El mismo logro mantiene su código en español e inglés para el mismo ID.
- Se ejecutaron las funciones de importación y canje del [servicio de Pokemáticos](https://github.com/MatesConOliver/Pokematicos/blob/c5bb70782f685809feb4ecea91b2e14f267863f6/src/services/rewardCodeService.js) con almacenamiento en memoria, IDs de prueba y multiplicador 1. Se registraron diez primeras entregas y 100 puntos simulados. Se rechazaron las diez repeticiones consecutivas, un ID ajeno, un código alterado, una actividad ausente y una inactiva. No se probaron canjes simultáneos, cartas, permisos de Firestore ni saldos reales.
- Se comprobaron los controles de ID, copia y alternativa manual mediante una interfaz simulada. Se repitieron los cálculos de F1 sobre 3.835 actividades, la suite I6 y las doce pruebas de F2 en Node y JavaScriptCore.
- **Pendiente en pantalla.** Playwright no pudo arrancar Chromium ni WebKit por falta de sus ejecutables. Quedan por comprobar el foco, el tamaño del código, la copia al portapapeles, la presentación y la navegación sin conexión en navegadores reales.

Los códigos se calculan localmente con el formato v1 de Pokemáticos. El canje se decide en la clase. El código no certifica que una persona haya realizado el trabajo y debe utilizarse únicamente como reconocimiento formativo. La app no consulta el saldo ni sabe si un código ya ha sido canjeado.

## Reproducción técnica

Desde la raíz del proyecto con Node 20 o posterior, Python y lxml, obtener el HTML de F2 y los dos archivos originales de la revisión indicada de Pokemáticos. Sustituir la ruta de ejemplo por la de la copia local de ese repositorio. La prueba usa exclusivamente los archivos indicados y datos sintéticos.

```sh
git show 0356ab637d839dbd62390ac0578a73a028a7657f:logaritmosMYP5.html > /tmp/logaritmos-f2.html
PKM=/ruta/a/Pokematicos
REF=c5bb70782f685809feb4ecea91b2e14f267863f6
git -C "$PKM" show "$REF:src/utils/rewardCodeUtils.js" > /tmp/rewardCodeUtils.js
git -C "$PKM" show "$REF:src/services/rewardCodeService.js" > /tmp/rewardCodeService.js
node tests/f3.cjs /tmp/logaritmos-f2.html /tmp/rewardCodeUtils.js /tmp/rewardCodeService.js
```

Con los navegadores instalados, completar también la [regresión de F2](../F2/README.md) y ejecutar las comprobaciones de interfaz.

```sh
python tests/f3.py --engine chromium
python tests/f3.py --engine webkit
```
