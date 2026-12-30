# Reglas técnicas

Lo que el juego necesita para que el texto no se rompa. Cada regla tiene un número para citarla, y la mayoría la controla `loc.py check` (el chequeo va entre paréntesis). Salen de cómo está hecho el juego, del adaptador y de la sección 8 del encargo: una traducción nunca puede romper el archivo.

Plantilla del kit: los números quedan; lo de cada regla se completa con lo que muestre la prueba técnica de este juego (PLAN, fase 1). Lo que no aplique se borra.

## Códigos y saltos

- **T-1** Los códigos (variables, etiquetas, colores, nombres insertados) quedan intactos y en el mismo orden que en el original. Los reconoce la lista `codes` de `loc.json`. (`codigos`)
  - `<p>`: pausa dentro del mismo diálogo.
  - `<x0>`, `<x1>`...: dato que inserta el juego (un nombre, un objeto).
  - `<n1001>`, `<n2001>`, `<n3051>`...: nombre tomado de una tabla (personajes desde 1000, otros desde 2000, lugares desde 3000; los números bajos, Digimon). `<n1001>` es el jugador.
  - `<w300>`: espera. `%s`, `%d`: texto o número insertado.
  - `<a…>`, `<y…>`, `<s…>`, `<W…>`: sin comprobar qué hacen; se copian igual.
  - El japonés trae además la lectura de los kanji (`<r2_…>`); el adaptador la quita del apoyo.
- **T-2** Saltos de línea: los fijos (`fixed_break` en `loc.json`) van exactamente donde están en el original, ni más ni menos. Los demás, si el adaptador parte los renglones, los pone el adaptador. (`saltos`)
  - Los saltos de quien traduce se respetan si el renglón entra. Si uno se pasa, el adaptador une esa parte y la vuelve a partir al ancho de la caja (`tools/layout.py`). La pausa `<p>` no es un salto: es un código (T-1).

## Espacio

- **T-3** La caja: ningún renglón puede pasar del ancho que permite el juego. Si el límite medido es el del original y no el de la pantalla, el aviso no obliga a recortar: se permiten abreviaturas reconocibles, pero nunca se quitan palabras ni se acorta de forma que se pierda el sentido. Si la forma completa no cabe, va completa y con su aviso, y se revisa en el juego. [IVA] (`caja`)
  - Diálogos (`map/`, `battle/`): 2 renglones de 344 píxeles en cada parte entre pausas. Los demás tipos, en `BOXES` y `NAMES` de `tools/layout.py`: son los máximos del inglés, no los de la pantalla. En el juego, los 344 píxeles llenan el globo.
  - Avisos y opciones de menú (`keep/menus`, `keep/system`): 500 píxeles; el recuadro central deja unos 515.
  - Etiquetas de la ficha, del mapa y de la barra de botones (`LABELS` en `tools/layout.py`): no tienen lugar libre al lado, así que el límite de cada una es el ancho de la inglesa. Se busca una palabra más corta o una abreviatura reconocible.
  - Un nombre que inserta el juego se cuenta como 60 píxeles.
- **T-4** Los textos con largo máximo en bytes (`max` en el lote) no pueden pasarlo: es un límite duro. En este juego no hay largo máximo conocido: los textos van en UTF-16 (2 bytes por letra) y el adaptador rearma las tablas con el tamaño nuevo. Con todos los textos alargados, el juego carga y funciona. (`bytes`)

## Caracteres

- **T-5** Solo se usan caracteres que tiene la fuente del juego. El adaptador agrega á é í ó ú ü ñ, sus mayúsculas, ¿ y ¡ a la fuente de los diálogos y a la de los títulos (`tools/font.py`), en la zona libre de sus páginas y con la entrada de kanji o símbolos que el juego no usa. No hay « »: se usan las comillas “ ”. Tampoco están ä, ū, ™ ni los números romanos de un solo carácter (Ⅱ): se escriben con letras. La tercera fuente, chica, solo trae kana, cifras y mayúsculas; falta ver dónde se usa. (`caracteres`)

## Qué se traduce

- **T-6** Lo que no se traduce ni cuenta (restos sin localizar, textos de prueba) va en `excluded` de `loc.json`. En este juego: las contraseñas (`keep/passwords`), las dos listas de letras permitidas al escribir un nombre (`keep/menus#10` y `#11`; el adaptador agrega a la primera las letras españolas, o el juego rechaza «Iñaki») y los rellenos «Special Move 54», «Comment 58», «Dummy» o «n» (`tools/hooks.py`). *Garbage Data* no es relleno: es del juego.
- **T-7** Solo se traducen los textos que ve el jugador. Los nombres internos (archivos, etiquetas) no se exportan y no se tocan.
- **T-8** Toda línea del lote se traduce completa: ninguna queda vacía, igual al original ni con frases del original (o de la versión de apoyo) mezcladas. (`vacia`, `sin_traducir`, `ingles_mezclado`, `japones_mezclado`)
- **T-9** Copias: el parche usa a veces el mismo inglés para textos distintos en japonés, y `loc.py save` copia la traducción a todos. Al cerrar un lote, `tools/copies.py list` da las copias por revisar; se revisan con `loc.py prepare --review --keys` y se aplican con `tools/copies.py apply`, no con `loc.py edits`, que cambiaría también la línea original.
