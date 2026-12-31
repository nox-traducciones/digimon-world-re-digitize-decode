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

- **T-3** La caja: ningún texto puede salirse de su cuadro. [DECISIONS 2026-12-30] Si la forma completa no cabe, se usa una palabra más corta o una abreviatura reconocible, sin perder el sentido. (`caja`)
  - Diálogos (`map/`, `battle/`): 2 renglones de 344 píxeles en cada parte entre pausas. Los demás tipos, en `BOXES` y `NAMES` de `tools/layout.py`: donde no se midió en la pantalla, el máximo es el del inglés.
  - Lo visto en el juego está en `MEASURED` y `SMALL` de `tools/layout.py`. Nombres de zona: 242 píxeles. Registros del jugador: 200, alineados a la derecha. Medallas: 180.
  - Avisos y preguntas: 500 píxeles; el recuadro central deja unos 515. La barra de ayuda de abajo desplaza sola los textos largos.
  - Las demás etiquetas cortas: el ancho de la inglesa más un 35 %; las de la ficha, el mapa y la barra de botones (`LABELS`), el de la inglesa.
  - Estas medidas salieron del juego con el parche en inglés; en la japonesa se confirmaron las de la ficha, los registros del jugador y los nombres de zona (T-10).
  - Un nombre que inserta el juego se cuenta como 60 píxeles.
- **T-4** Los textos con largo máximo en bytes (`max` en el lote) no pueden pasarlo: es un límite duro. En este juego no hay largo máximo conocido: los textos van en UTF-16 (2 bytes por letra) y el adaptador rearma las tablas con el tamaño nuevo. Con todos los textos alargados, el juego carga y funciona. (`bytes`)

## Caracteres

- **T-5** Solo se usan caracteres que tiene la fuente del juego. Son tres (`tools/font.py`): la de los diálogos; la de los títulos, y la chica, que es la de las opciones, el combate («CÁMARA») y la leyenda del mapa. La versión japonesa solo trae letras latinas normales en la primera, así que el adaptador las agrega en las otras dos, y en las tres las españolas. No hay « »: se usan las comillas “ ”. Tampoco están ♥, ä, ū, ™ ni los números romanos de un solo carácter (Ⅱ). La chica solo tiene mayúsculas, cifras y dos puntos: el juego borra sin avisar lo que falta, y no dibuja el punto. (`caracteres`, `caja`)

## Qué se traduce

- **T-6** Lo que no se traduce ni cuenta (restos sin localizar, textos de prueba) va en `excluded` de `loc.json`. En este juego: las contraseñas (`keep/passwords`), las dos listas de letras permitidas al escribir un nombre (`keep/menus#10` y `#11`; el adaptador agrega a la primera las letras españolas, o el juego rechaza «Iñaki») y los rellenos «Special Move 54», «Comment 58», «Card 589», «Dummy» o «n» (`tools/hooks.py`). *Garbage Data* no es relleno: es del juego.
- **T-7** Solo se traducen los textos que ve el jugador. Los nombres internos (archivos, etiquetas) no se exportan y no se tocan.
- **T-8** Toda línea del lote se traduce completa: ninguna queda vacía, igual al original ni con frases del original (o de la versión de apoyo) mezcladas. (`vacia`, `sin_traducir`, `ingles_mezclado`, `japones_mezclado`)
- **T-9** Copias: el parche usa a veces el mismo inglés para textos distintos en japonés, y `loc.py save` copia la traducción a todos. Al cerrar un lote, `tools/copies.py list` da las copias por revisar; se revisan con `loc.py prepare --review --keys` y se aplican con `tools/copies.py apply`, no con `loc.py edits`, que cambiaría también la línea original.

## Base de la entrega

- **T-10** El juego se arma sobre la versión japonesa sin parche (`CTR-P-ADJJ`), no sobre la del parche en inglés, que solo sirve de original para traducir. [DECISIONS 2026-12-30] Lo que falta traducir se ve en japonés.
  - Programa (`tools/program.py`): se entrega como `exefs/code.ips`, con valores propios. El arreglo principal es general: el juego junta las letras hasta 5 píxeles, porque las japonesas son anchas, y ahora esa separación nunca es negativa. Lo demás son posiciones de una pantalla: la ficha del Digimon, la fecha («Año 1  Día 1»), «FALTA», «Rotar», «CÁMARA» y «Ganancia».
  - Visto en Azahar: título, cargar, menú del Digivice y sus nueve secciones, mapa de zona, primer combate y sus resultados. El parche en inglés toca además pantallas a las que no se llegó: tiendas, cambio de cartas, entrenamiento, pesca, coliseo, salas en línea y las otras tres copias de la ficha, que llevan el mismo ajuste sin haberse visto.
- **T-11** Texto dibujado (`tools/images.py`, necesita Pillow): se dibuja al armar el juego, con las letras del propio juego, sobre las imágenes japonesas de `Keep/GlobalKeepRes.res`. En el repo no va ninguna imagen. Hechos: menú del Digivice, barra lateral, cartel de apertura, órdenes del combate, nombres del mapa y los carteles «ATAQUE ↑», «DEFENSA ↑» y «¡BUEN APOYO!». Faltan las cinco pantallas del tutorial (`BattleEvent/*.img`), `tx/TexAreaMapDar01.img` y el aviso legal del inicio.
