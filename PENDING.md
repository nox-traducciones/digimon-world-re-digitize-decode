# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Por decidir

- [ ] Aviso legal del inicio (`tx/TexLogoWarning.img`): es una imagen. Propuesta: traducir el aviso y poner ahí el crédito de la traducción.
- [ ] Textos nuevos dibujados, provisionales (T-11): «DIGIVICE ACTIVO» (デジヴァイス起動中), «¡BUEN APOYO!» (ナイスアシスト！) y, en el mapa, formas cortas como «Llanura Ferrocarril», «Transp. Birdra» o «Tiempo rápido».
- [ ] Parche en inglés: identificar a sus autores para darles crédito en el README y ver si ponen condiciones de uso.
- [ ] Créditos (`camp/EndrollPack.pack` y `map/fie14.res`): propuesta, dejarlos sin traducir. El adaptador no los exporta.
- [ ] Trato con el Dr. Petrov de Akiho, Yuuya y Jijimon: no hay líneas que lo muestren; se decide si aparece una.

### De los lotes 002 a 007

- [ ] Ficha de Sashenka: falta; se hace antes de Historia.
- [ ] Clases del jugador (`keep/system#7500` a `#7530`): van como conceptos, para no marcar género («Ruptura», «Guardia», «Hechicería»). La más dudosa, `#7518`: «Servicio».

### De los lotes 008 a 011

- [ ] Nombres de Objetos y equipo: están en `translation/keep/*_names.jsonl`, pero no tienen fila en el glosario, así que `loc.py` no los pone en los lotes de correos y diálogos. Propuesta: agregar los que se repiten en otros textos, antes de Secundarias e Historia.
- [ ] Estadísticas a media frase: las descripciones de objetos escriben «Ataque» y «Defensa», como el glosario; los emblemas (`keep/key_item_texts#57` a `#63`) y los ataques, en minúscula (E-59). Propuesta: mayúscula solo cuando se nombra el valor de la ficha («sube 10 la Defensa»).
- [ ] `GranKuwagamon` (`keep/library_names#279`) y `GrandKuwagamon` (`keep/digimon_names#231`): el parche usa los dos. Se fija al traducir Criaturas.
- [ ] Datos que solo trae el japonés y que se quitaron por E-1: que un objeto se usa solo en combate o que sube «mucho» (`keep/item_texts#11`, `#16` a `#22`, `#94`, `#163`, `#165`, `#166`, `#243` a `#249`, `#263` a `#265`, `#418`, `#419`). Propuesta: volver a ponerlos, porque ayudan a jugar.
- [ ] `keep/messages#1032`: «¡Ya puedes pagar la cuenta de la mercancía que compraste!»; no está claro a qué función del juego se refiere 精算.
- [ ] `keep/messages#1042`: ハヤブサ → «salto doble cruzado», de cuerda; el parche dice «somersault» (voltereta).

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] La etiqueta «Ganancia» (resultados del combate), los nombres dibujados en el mapa, los carteles «ATAQUE ↑», «DEFENSA ↑» y «¡BUEN APOYO!», y las cartas «INVOCAR» y «ESTRUCTURA GOSPEL»: hechos, sin ver en el juego.
- [ ] Lo que no se alcanzó a ver: tiendas, almacén, restaurante, entrenamiento, pesca, coliseo, salas en línea, correo con tareas, medallas ganadas, y si las etiquetas de abajo que se pasan por pocos píxeles se salen o no.
- [ ] Etiquetas que siguen sin caber según `loc.py check` y no se vieron: las clases (`keep/system#7501` a `#7530`), «Siete Grandes Señores Demonio» y `keep/glossary_names#76`.
- [ ] Textos de menú de un solo renglón que ya en inglés pasan de 500 píxeles (`keep/menus#130`, `keep/menus#10302`, `keep/system#7209` y parecidos): ver si el juego los baja, los desplaza o los corta.
- [ ] `keep/system#6`, `#11`, `#14`, `#22`, `#28`, `#42`, `#49`, `#50`, `#53` (terminólogo, T-3), se pasan por 9 píxeles o menos → completas, y se revisan en el juego: «ATQ» (34, 31), «Etapa» (41, 39), «Novato» (52, 50), «Edad» (38, 29), «Vida» (33, 28), «Mov. especial» (98, 96), «VIDA» (38, 33), «Datos» (43, 34), «Libre» (37, 34).
- [ ] `keep/system#12`, `#16`, `#18`, `#40`, `#41`, `#45`, `#54`, `#66` (terminólogo, T-3), abreviadas → «Apr. I» (38, 42) por *Aprendiz I* (74); «Definit.» (54, 63) por *Definitivo* (71); «Arm.» (35, 46) por *Armadura* (72); «Nom.» (39, 43) por *Nombre* (59); «Hab. norm.» (79, 95) por *Habilidades normales* (157); «Nada» (38, 39) por *Ninguno* (61); «Descon.» (59, 69) por *Desconocido* (95); «Pto.» (28, 38) por *Puesto* (50).
- [ ] `keep/system#2800`, `#2801`, `#2803`, `#2810`, `#2817`, `#2820`, `#2822`, `#2829`, `#2830`, `#2831` (terminólogo, T-3), botones → «Elegir» (42, 46) por el oficial *Confirmar* (73); «Atrás» (39, 35); «Orden» (47, 31) por *Ordenar* (61); «Reinic.» (49, 43); «Cerrar» (46, 41); «Anular» (47, 49) por *Cancelar* (63); «Regla» (41, 33); «Rango» (46, 36); «Mapa» (39, 31); «Borrar» (46, 49), que aquí es más claro que el oficial *Remover* (66).
- [ ] `keep/item_names`, `keep/key_item_names`, `keep/card_set_names`, `keep/skill_names` (terminólogo, T-3), nombres oficiales más largos que el mayor en inglés → completos, y se revisan en el juego: «Emblema de la Confiabilidad» (207, 186), «Emblema del Conocimiento» (200, 186), «Emblema de la Sinceridad» (189, 186), «Digihuevo de la Confiabilidad» (212, 196), «Digihuevo del Conocimiento» (205, 196), «Digihuevo de la Amabilidad» (198, 196), «Siete Grandes Señores Demonio» (238, 196), «Detonador de Desfile Mortal» (208, 183), «Aguijón de Hacha de Guerra» (204, 183), «Ataque de Núcleo del Alma» (199, 183), «Engranajes de erradicación» (196, 183), «Encantamiento de muerte» (189, 183), «Tenazas cortantes dobles» (186, 183) y «Chorro Superapestoso» (163, 142).

## De los lotes

### `interfaz-001`

Líneas delicadas (E-23): la solución ya está puesta y es provisional. Si una no gusta, se cambia por su alternativa o por otra.

- [ ] `keep/messages#200` (delicadas, referencia): «I AM THE KING! I'M THE KING OF BEETLES! I'M HERCULESKABUTERIMON!» → «¡YO SOY EL REY! ¡EL REY DE LOS ESCARABAJOS! ¡SOY HERCULESKABUTERIMON!». *The King of Beetles* es como se conoce *MushiKing* fuera de Japón, y HerculesKabuterimon es un escarabajo; el parche no contradice al japonés («rey de los bichos»). Alternativa, con el inglés japonizado que el parche no trae: «¡AI AM DE KING! ¡EL REY DE LOS ESCARABAJOS! ¡AI AM HERCULESKABUTERIMON!».
- [ ] `keep/messages#204` (delicadas, onomatopeya): «It stinks! It stinks so bad my nose is squeaking!» → «¡Apesta, apesta! ¡Apesta tanto que me chilla la nariz!». El japonés hace «chuu chuu», la voz del ratón, y en español los ratones chillan. Alternativa: «¡Apesta tanto que la nariz me hace chu, chu!», más cerca de *Chuumon*.
- [ ] `keep/messages#208` (delicadas, juego de palabras): «BAKE BAKE! BAKEEE BAKE BAKE!» → «¡Vengo a espantarte, bakeee! ¡Soooy uuun fantaaasmaaa!». El japonés sí dice algo («¡me aparecí!, ¡soy un fantasma!», con las vocales estiradas) y juega con *bake*, que está en las dos palabras: va el sentido del japonés y se queda la muletilla. `keep/messages#120` tiene la misma frase: «¡Buuu! ¡Soooy uuun fantaaasmaaa!». Alternativa: «¡Bake, bake! ¡Bakeee, bake, bake!», como el parche.
- [ ] `keep/messages#213` (delicadas, juego de palabras): «It stinks, but I'm getting slowly used to it!» → «¡Apesta, pero le voy tomando el gusto a este olor!». El japonés juega con *kusai* (apestar) y *kuse ni naru* (volverse vicio); aquí el juego es tomarle el gusto a un olor. Alternativa: «¡Apesta, pero este olor como que envicia!».
- [ ] `keep/messages#221` (delicadas, muletillas): «Let's have a match, you and me! *Ook ook*» → «¡Un duelo! ¡Tú contra míii! ¡Uki, uki!». En japonés se dice «mí» en inglés (ミー) y estira las palabras; «tú contra míii» suena parecido, es correcto en español y no imita un acento. «Uki» es el grito de mono que el parche ya usa en `map/fie01`. Alternativa: «¡Un duelo, tú y yo! ¡Uh, uh, ah, ah!».
- [ ] `keep/messages#225` (delicadas, mala pronunciación): «ME HEYT U! HUH? IS IT SPELLED HATE?» → «¡YO OTIAR TÚ! ¿EH? ¿O SE DICE ODIAR?». La palabra sale mal y duda, como en los dos originales. Alternativa: «¡YO OLIAR TÚ! ¿EH? ¿O SE DICE ODIAR?», mezclada con *oler*, porque ahí todo apesta.
- [ ] `keep/messages#226` (delicadas, fórmula de fantasma): «I'm spookin' around in this place, from mornin' till night! Boo!» → «¡Ando espantando por aquí, de la mañana a la noche! ¡Buuu!». *Urameshiya* es lo que dicen los fantasmas japoneses; en español dicen «buuu». Alternativa: «¡Aquí, de la mañana a la noche: buuu, buuu!».
- [ ] `keep/messages#233` (delicadas, muletilla): «I'm enjoying this metal body to the fullest!» → «¡Este cuerpazo de metal! ¡Saboréalo con kiaaalma!». Manda el japonés: le dice al jugador que lo pruebe bien, no que lo disfruta quien habla. Ahí el chillido de mono reemplaza una sílaba (*ajiwainasai* → *ajiwainakyai*), y aquí igual: «calma» → «kialma», con el «kia» de `keep/messages#212`. Alternativa: «¡Saboréalo bien, kiaaa!».
- [ ] `keep/messages#234` (delicadas, referencia): «I'm from the future and I was sent... to eliminate you!» → «Vengo del futuro y me enviaron... ¡para exterminarte!». Parece un guiño a *Terminator*, que en parte de Latinoamérica se llamó *El exterminador*; «exterminar» también es lo que dice el japonés (抹殺). Alternativa: «¡para eliminarte!».
- [ ] `keep/messages#255` (delicadas, referencia): «Keep still! Don't move...just like a Guardromon!» → «Inmóvil... ¡como un Guardromon!». Es el lema de Sun Tzu «inmóvil como la montaña», con un Guardromon en vez de la montaña. Alternativa: «Firme... ¡como un Guardromon!».

### Lote interfaz-002 (2026-12-30)

- [ ] `keep/system#3520` (proofreader, sin regla): «Alegría» → «Alegrarse». La serie de animaciones mezcla sustantivos (Alegría, Negación) con infinitivos (Atacar, Defender).
- [ ] `keep/system#3521` (proofreader, sin regla): «Negación» → «Negar». Misma serie que #3520: queda pareja con Atacar y Defender.

### interfaz-003

Líneas delicadas (E-23): nombres de platos del restaurante; ningún otro texto los menciona. La solución ya está puesta y es provisional.

- [ ] `keep/npc_names#4233` (delicadas, refrán): «Digiflower Dumpling» → «Menos flores y más digidango». Es el refrán japonés «mejor dango que flores» (lo práctico antes que lo bonito) con un «digi»; aquí se entiende igual, y «flores» también son los halagos. Alternativa, con un refrán nuestro que cambia el sentido: «A falta de pan, digidango».
- [ ] `keep/npc_names#4240` (delicadas, juego de palabras): «Thunder Kinpira» → «Kinpirita reluciente». El japonés no habla de truenos: mezcla *kinpika* (dorado y reluciente) con *kinpira*, un salteado de raíces; aquí se mezcla con pirita, el mineral que brilla como el oro. Alternativa: «Kinpira reluciente».
- [ ] `keep/npc_names#4249` (delicadas, juego de palabras): «Darkness-infused Bibimbap» → «Bibimbap de oscuridad adictiva». El japonés escribe *yamitsuki* (que envicia) con el signo de *yami* (oscuridad); aquí van las dos ideas juntas. Alternativa: «Bibimbap de oscuro vicio».

### interfaz-004

Líneas delicadas (E-23): se quedó la solución de quien tradujo, que ya funciona.

- [ ] `keep/menus#170` (delicadas, juego de palabras): «Tyrannotastic» → «Tiranosabroso». Es un sabor que, en japonés, «te hace sentir un tirano»; por el orden de la lista parece el de `keep/npc_names#4220`, que en japonés es de tiranosaurio. La palabra junta tiranosaurio, tirano y sabroso. Alternativa, más cerca del japonés: «Para sentirse tirano».
- [ ] `keep/menus#370` (delicadas, referencia): «Don't mix» → «No mezclar». Es una bebida que se llama como la advertencia de los envases de cloro, y en español esa advertencia dice lo mismo. Alternativa, con el «peligro» que trae el japonés: «Peligro: no mezclar».

### interfaz-006

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#68` (delicadas, juego de palabras): «Little Mame is what they call me... I'll show them who's little!» → «¡No me tomes por un frijolito solo porque soy chiquito!». El japonés dice «no me menosprecies» y le cambia una sílaba para que suene a *mame* (frijol) y a *Mamemon*; aquí queda el frijol, con rima. Alternativa: «¡Chiquito, sí, pero no me confundas con un frijol!».
- [ ] `keep/messages#97` (delicadas, referencia): «Caution: Flammable. Prevent contact with fire. At all times!» → «¡Prohibido encender fuego! ¡Di no a las llamas!». El japonés cita el lema de su campaña contra las drogas; aquí se oye «Di no a las drogas». Alternativa: «¡Prohibido el fuego! ¡Di no! ¡Jamás!».
- [ ] `keep/messages#345` (delicadas, referencia): «They call me the Black Slasher!» → «¡Me llaman Black el Destripador!». El japonés cambia el *Jack* de Jack el Destripador por *Black*, y en español funciona igual. Alternativa: «¡Black el Destripador, ese soy yo!».

### interfaz-007

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#353` (delicadas, juego de palabras): «You are just a blank piece of paper! I'll snip you with my scissors! Victory!» → «¡Tienes la cabeza de papel! ¡Y yo, tijera: chas! ¡Gané!». En japonés *paa* es el papel del juego y también «bobo»; «cabeza de papel» insulta y pierde contra la tijera. Alternativa: «¡Qué papelón haces! ¡Y yo, tijera: chas! ¡Gané!».
- [ ] `keep/messages#400` (delicadas, referencia): «I'll teach you the difference between me and a WarGrowlmon!» → «¡El WarGrowlmon que sabe lo que es bueno, ese soy yo!». Manda el japonés, que parodia un anuncio de café («el hombre que sabe distinguir»); «saber lo que es bueno» también suena a anuncio. Alternativa: «¡Un WarGrowlmon de paladar exigente, ese soy yo!».
- [ ] `keep/messages#477` (delicadas, referencia): «The sea sure is a big place... Hey! What do you think you're looking at?!» → «La maaar estaba sereeena... ¡¿Y tú qué miras, eh?!». El japonés canta una canción infantil sobre el mar y se corta al ver que lo miran; aquí canta una nuestra. Alternativa, con la letra japonesa: «El maaar, qué ancho eees... ¡¿Y tú qué miras, eh?!».
- [ ] `keep/messages#512`, `#513`, `#514` (delicadas, muletilla): «toge» → «toge», igual que «bake»: sale de *Togemon*, va donde la pone el original, en minúscula, después de una coma y dentro de los signos («¡Adelante, toge!»). Se repite en `map/tow46` y en otros textos; si se aprueba, `#299` («Togueee...») pasaría a «Togeee...». Alternativa: «togue», que se lee como en japonés pero se aleja del nombre.
- [ ] `keep/messages#521`, `#522`, `#523`, `#531`, `#539` (delicadas, referencia): なう («now», la moda de Twitter en Japón; el parche usa etiquetas como «#AkihoIsAboutToFall») → «#Ahora: ...» al comienzo, como en las redes de Latinoamérica: «#Ahora: Akiho se cayó♪», y la respuesta, «¡Nada de “#ahora♪”!». En `#521` manda el japonés: ya se cayó. Serviría igual en `#605` y `#1232`, sin traducir. Alternativa: «en vivo» («Akiho en el suelo, en vivo♪»), que suena más a video.

### interfaz-008

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#685` (delicadas, referencia): «The sea is such a vast and huge place... Such a scenery!» → «La maaar estaba sereeena, serena estaba la maaar... ¡lalalá!». Es la misma canción infantil japonesa de `keep/messages#477` y va la misma canción nuestra; si cambia una, cambia la otra. Alternativa, con la letra japonesa: «El maaar, qué ancho eees, qué graaande... ¡lalalá!».
- [ ] `keep/messages#694` (delicadas, juego de palabras): «I don't just like it, I really love it! L-O-V-E! Get it?» → «Ni me canta ni me espanta... ¡Me encanta! ¡¿Entiendes?!». El japonés descarta dos palabras que suenan igual que «me gusta» (*suki*: hueco y arado); aquí se descartan dos que suenan parecido a «me encanta», que es lo que dice `#693`. Alternativa: «Ni encanto, ni en canto... ¡Me encanta! ¡¿Entiendes?!».
- [ ] `keep/messages#719` (delicadas, juego de palabras): «Green as far as the eye can see! It's a grasshopper-like green though...» → «¡Verde hasta donde alcanza la vista! Aunque, más que verde, es verdín...». El japonés no habla de saltamontes: pasa de *midori* (verde) a *midorimushi*, un microbio de agua estancada; el verdín es la capa verde de esas aguas y también sale de «verde». Alternativa: «Aunque es un verde microbio...».
- [ ] `keep/messages#762` (delicadas, referencia): «I suddenly started sweating. I need to drink something!» → «¡Me dieron ganas de beber un Patorade!». El japonés le cambia el comienzo a *Pocari Sweat*, una bebida deportiva de allá; aquí se hace lo mismo con una que se conoce en Latinoamérica. Alternativa, con la marca japonesa: «un Dokkari Sweat».

### interfaz-009

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#809` (delicadas, muletilla): «H...U...N...G...R..Y... Geko...» → «Ten... go... ham... ...bre... geko...». «Geko» sale de *Gekomon* y queda igual, como «bake»; así está también en `#1025`, `#1026` y `#1031`, y se repite mucho en `map/fie02`. Alternativa: «glup», la muletilla oficial de *Time Stranger*, que habría que poner en todas.
- [ ] `keep/messages#882` (delicadas, juego de palabras): «Oho...it's rare for me to receive guests... Welcome...» → «UGO... A VISITA RARA... BUENA CARA...». El japonés deforma un dicho de los comercios (que lleguen clientes por miles) para hablar de una visita poco común; aquí se deforma «a mal tiempo, buena cara». Alternativa: «UGO... RARA VISITA... BIENVENIDA...».
- [ ] `keep/messages#901` (delicadas, referencia): «It's no use hiding in that huge train! I'll find you!» → «¡Esconderte en ese trenzote es inútil, inútil, inútiiil! ¡Ora, oraaa!». El japonés junta los dos gritos de *JoJo's Bizarre Adventure*, «muda, muda» (inútil) y «ora, ora»: el primero se traduce porque es parte de la frase, y el segundo queda como grito. Alternativa, sin la segunda referencia: «¡Toma, toma!».

### interfaz-010

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#1057`, `#1063` (delicadas, término): «lost phenomenon», «get lost» (ロスト) → «el fenómeno de los perdidos» y «perderse»: «¿han oído hablar del fenómeno de los perdidos?», «¡Yo sí que quisiera perderme!». Según una noticia del juego (`keep/news_texts#9`), la palabra viene de «perder» la conexión con el mundo real; «perderse» sirve para eso, para meterse demasiado en un juego, para desaparecer y para el chiste de querer escaparse. Vale también para `#1087`, `#1164`, `#1169`, `#1174`, `#1179`, `#1184` y `#1196`, que ya lo llevan; si se aprueba, falta su fila en el glosario. Alternativa: «el fenómeno de la desconexión» y «desconectarse», que se confunde con cerrar sesión.

### interfaz-011

- [ ] `keep/messages#1169` (delicadas, término): «Hey, I want to try getting lost. I'm curious about the "lost phenomenon".» → «Uy, quiero probar eso de “perderse”. El fenómeno de los perdidos me da curiosidad~». Mismo término que en `interfaz-010`: se decide junto con `#1057`. Alternativa: «Uy, quiero probar eso de “desconectarse”. El fenómeno de la desconexión me da curiosidad~».

### objetos-001

Líneas delicadas (E-23): la solución ya está puesta y es provisional. Las parejas cambian juntas, y los diálogos y recetas que mencionan estos objetos se igualan al traducirlos.

- [ ] `keep/item_names#43` (delicadas, juego de palabras): «Cherry Radish» → «Rábano canario». El japonés es el rábano de la isla Sakurajima, con el signo de isla (島) cambiado por el de pájaro (鳥), que se le parece; «canario» es a la vez un pájaro y lo que viene de unas islas. No tiene que ver con cerezas, como puso el parche. Alternativa: «Rábano Sakuradori».
- [ ] `keep/item_names#44`, `#266` (delicadas, juego de palabras): «Scratchy Grass», «Juicy Grass» → «Hierbabuenabuena» y «Hierbabuenísima». El japonés toma una hierba común (*penpen-gusa*) y le repite una sílaba de más; en la segunda, más potente, cambia el sonido (*ponponpon*). Aquí se hace lo mismo con la hierbabuena. Alternativa, solo con el sonido: «Hierba tintintín» y «Hierba tantantán».
- [ ] `keep/item_names#49` (delicadas, juego de palabras): «Smiling Apple» → «Manzanrisa». Junta manzana y risa, como el japonés, y termina igual que «sonrisa». Alternativa: «Manzana risueña», como `#409` («Bebida risueña»).
- [ ] `keep/item_names#54` (delicadas, juego de palabras): «Super Veggie» → «Mondrágora». El japonés es «mandrágora» con *mon* de Digimon al comienzo, y en español basta cambiar la misma letra. Alternativa: «Digimandrágora».
- [ ] `keep/item_names#81`, `#417` (delicadas, juego de palabras): «Chain Melon», «Chain Marron» → «Melón encadenado» y «Castaña encadenada». En japonés, «con cadenas» suena igual que «medio podrido»; en el nombre va lo claro, y el juego puede ir en la descripción (`keep/item_texts#81`): «No está caducado, sino encadenado». El parecido entre *melon* y *marron* se pierde, porque «marrón» se lee como color. Alternativa, que mezcla decadente y cadena: «Melón decadenado» y «Castaña decadenada».
- [ ] `keep/item_names#414` (delicadas, juego de palabras): «Alrau Mandrake» → «Mandragondulante». El japonés encima *Alraune* (mandrágora, en alemán) con «ondular»; aquí se enciman mandrágora y ondulante. Alternativa, más corta, pero parece una errata de «Mondrágora»: «Ondrágora».
- [ ] `keep/item_names#350` (delicadas, referencia): «CHO Alloy» → «Superaleación». *Chogokin* (超合金, «superaleación») es el metal de *Mazinger Z* y la línea de juguetes que salió de ahí; «CHO» solo no dice nada en español. Alternativa: «Aleación Chogokin».
- [ ] `keep/item_names#416`, `#420` (delicadas, referencia): «Super Dengeki Lemon», «Dengeki Digicatfish» → «Superlimón Dengeki» y «Digibagre Dengeki». Son regalos de la revista *Dengeki Nintendo*, y la marca queda, como en los de *Famitsu* (`#400` a `#403`). *Dengeki* también es «descarga eléctrica»: ese chiste ya está en la descripción. Alternativa para el limón: «Limón electrizante Dengeki».
- [ ] `keep/key_item_names#108`, `#101` (delicadas, juego de palabras): «High-High Potion», «High-High Recipe» → «Poción Arriba-Arriba» y «Receta: Arriba-Arriba». Es una bebida que levanta el ánimo, y quien la pide está triste y quiere algo *hai-hai*; «¡arriba, arriba!» anima igual y sirve en ese diálogo. La receta va sin «poción» para que quepa. Alternativa: «Poción Yupi-Yupi» y «Receta: poción Yupi-Yupi».
- [ ] `keep/accessory_names#173` (delicadas, referencia): «Pegasus Mix Mori» → «Peinado Pegascenso». El nombre completo es el de un peinado altísimo que fue meme en Japón y está en la descripción; el del objeto es una versión revuelta de ese, con «Pegaso» y «ascenso» en una palabra. Alternativa: «Copete Pegaso Mix».
- [ ] `keep/skill_names#26`, `#25` (corrector, E-50): los nombres oficiales «Espiral mágico» y «Súper trueno» tienen un error; propuesta: «Espiral mágica» y «Supertrueno», y su fila del glosario.
- [ ] `keep/accessory_names#54` a `#59` (*Goggles*): «Lentes de Tai» y parecidos, porque «gogles» es regional. Se confunden un poco con los anteojos; alternativa: «Visor de Tai».
- [ ] `keep/skill_names#134`: parece un hueco de los programadores («Hueco de jefe aprendiz»), no un texto que se vea; propuesta: pasarlo a los rellenos (T-6).
- [ ] Nombres que no caben con la forma del glosario y van abreviados (T-3): «Tarjeta de almac. α» y las demás tarjetas, «Tormenta ígnea» (`keep/finisher_names#7`), «Tormenta tóxica» (`#28`), «Comp. con pérdida» (`#61`) y «Muerte leche-sésamo» (`keep/skill_names#155`).

### objetos-002

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/item_texts#81` (delicadas, juego de palabras): «Just before rotting away, this melon absorbed and took on chains instead...» → «Un melón legendario: no está caducado, sino encadenado...». El japonés juega con *kusarikake* (medio podrido) y *kusari* (cadena); aquí riman «caducado» y «encadenado», y encaja con «Melón encadenado» (`keep/item_names#81`): si cambia el nombre, cambia la descripción. Alternativa: «no está pasado, sino encadenado».

### objetos-003

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/item_texts#379` (delicadas, juego de palabras): «The author of this Manual seems to be named "Mr. Handy".» → «Parece que su autor se llama “Manuel Práctico”.». El autor se llama como su manual, y en español «Manual práctico» da un nombre de persona con cambiar una letra. Alternativa, más cerca del original: «“Don Práctico”».
- [ ] `keep/item_texts#384` (delicadas, juego de palabras): «Semi-finished Parts.» → «Piezas perfectas a medias.». El japonés se contradice a propósito («perfectas de un modo incompleto»); se quedó la solución de quien tradujo, que hace lo mismo y explica el nombre «Piezas semiperfectas». Alternativa: «Piezas perfectamente incompletas.».

### objetos-004

- [ ] `keep/key_item_texts#46` (delicadas, juego de palabras): «Power is POWER!» → «¡La fuerza hace la fuerza!». El japonés repite la misma palabra, la segunda vez en inglés, como si fuera un gran lema; aquí se le hace lo mismo a «la unión hace la fuerza». Alternativa, como el parche: «¡El poder es PODER!».

### objetos-005

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/accessory_texts#16` (delicadas, referencia): «Blue cat! No, Wanyamon is a Digimon, not a cat. Or is it...?» → «¡Un gato azul! No, Wanyamon es un Digimon, no un gato... De verdad que no.». Parece un guiño a *Doraemon*, y «gato azul» basta para pensar en él. En el remate manda el japonés: insiste en que no lo es, sin mucha convicción. Alternativa: «... Que no, que no lo es.».
- [ ] `keep/accessory_texts#59` (delicadas, referencia): «Will you become someone who saves the weak?» → «¿Quizá ya no puedas quedarte de brazos cruzados ante nada?». Manda el japonés: es lo que dice siempre Mikey (*hottokenai*, «no puedo dejarlo así»). Falta comprobar cómo lo dice en el doblaje latino. Alternativa: «¿Quizá ya no puedas dejar a nadie a su suerte?».
- [ ] `keep/accessory_texts#102` (delicadas, juego de palabras): «The so-called "beaglepuss", also known as "Groucho glasses"...» → «Los llamados “lentes con bigote”. Por cierto, los “lentes de nariz” son otros...». El japonés aclara dos nombres que se confunden, uno con «bigote» y otro con «nariz»; con los de broma, que traen las dos cosas, la confusión también funciona aquí. Alternativa, con el nombre exacto de los segundos, pero sin el parecido: «los “quevedos” son otros».
- [ ] `keep/accessory_texts#118` (delicadas, referencia): «T-This knit hat... Could it be that legendary...?» → «¡E-Este gorro de lana...! ¿No será... aquel legendario...?». Por el nombre («Gorro World»), apunta al primer *Digimon World*; como en el original, no se dice. Alternativa, sin «legendario», que solo está en el parche: «¿No será... aquel...?».
- [ ] `keep/accessory_texts#173` (delicadas, referencia): «The formal name is actually "Ascension Pegasus Mix Mori". Indeed an ascending experience is awaiting you.» → «Su nombre oficial es “Peinado Pegaso en Ascenso Mix”. Te espera una experiencia como para tocar el cielo con las manos.». Es el nombre completo del peinado que fue meme en Japón, y de ahí sale «Pegascenso»; el dicho japonés de subir al cielo de felicidad tiene su igual en español, y sirve para un peinado tan alto. Alternativa: «Te espera una experiencia celestial.».

### objetos-006

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/skill_texts#102` (delicadas, nombre): «its katana "Dan Kon"» → «su puñal, “Otokodama”». Es la lectura oficial de *Time Stranger* (G-1); la del parche es otra lectura de los mismos signos. Significa «alma de hombre» y se repite en `keep/library_texts#103`, sin traducir: si se aprueba, falta su fila en el glosario. Alternativa, con el sentido: «“Alma de Hombre”».
- [ ] `keep/skill_texts#104` (delicadas, término): «Throw a single piece of poop which underwent the "Platina" refinement process...» → «Lanza un solo trozo del residuo (popó) que deja el refinado de la “platina”.». *Platina* es la forma oficial de *Time Stranger* («Mina Platina», «refinamiento de "platina"»), y el paréntesis del japonés es el chiste. Se repite en `keep/library_texts#102`, sin traducir. Alternativa: «Lanza un popó que sobró de refinar la “platina”.».
- [ ] `keep/finisher_texts#44` (delicadas, referencia): «Improve. Adapt. Overcome. Raise all of the user's stats.» → «Mejorar. Adaptarse. Vencer. Aumenta todas sus estadísticas.». El parche cambia una palabra del lema de los marines («Improvise. Adapt. Overcome.») para que calce con el ataque, «Mejora»; en infinitivo suena a lema y no se confunde con lo que hace el ataque. Alternativa, como el japonés, que no trae el lema: «Aumenta todas sus estadísticas.».

### Lotes criaturas-027 a 030 (2026-12-31)

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/library_texts#385` (delicadas, nombres): «"Kakikaki-kun"», «"Kochikochi-kun"» → “Raspadín” y “Heladín”. En japonés son dos sonidos (raspar el hielo, estar tieso de frío) con *-kun*, como el nombre de una paleta; aquí *-ín* da el mismo cariño sin el honorífico (E-31), y se entiende que son bloques para hacer raspados. Alternativa: “Kakikaki-kun” y “Kochikochi-kun”, como el parche.
- [ ] `keep/library_texts#385` (delicadas, juego de palabras): «"Song of Thunder"», «"Purple Plague"» → “Muerte Hawái azul” y “Muerte fresa”. Van por el japonés: dos sabores de raspado con *desu*, que es a la vez «es» y *death* («es de fresa» / «muerte de fresa»). Ese doble sentido no pasa al español; queda el choque entre la muerte y un sabor, con el mismo molde de “Muerte leche-sésamo”, otro ataque de *Daipenmon* ya decidido (`keep/skill_names#155`). En México, «fresa» también es «presumido»; el jarabe rojo lo aclara. Alternativa: “Muerte sabor Hawái azul” y “Muerte sabor fresa”, más claras, pero habría que cambiar también la de sésamo.
- [ ] `keep/library_texts#386` (delicadas, juego de palabras): «"Frozen Tundra"» → “Carámbanooo”. El japonés es un grito que estira el final de *tsurara* (carámbano); aquí se estira la última vocal, así que se lee de corrido. Alternativa: “¡Carámbanos!”, que suena a «¡caramba!», pero pierde el grito alargado.
- [ ] `keep/library_texts#446`, `#508` (delicadas, juego de palabras): «"Professor's Rod"», «"Fake Professor Rod"» → “Birrote” y “Falso birrote”, «un garrote con el que intenta convencer al oponente». En japonés, el gorro y la vara del profesor suenan igual; “Birrete” (ya fijado) y “Birrote” se distinguen en una letra, y el segundo junta birrete y garrote. Por eso la vara pasa a «garrote» en la explicación. Alternativa, con una palabra que existe, pero que se parece menos: “Barrote” y “Falso barrote”.
- [ ] `keep/library_texts#446` (delicadas, muletilla): «"Gya"» → “gya”. Queda igual y en minúscula, como «bake» y «toge». Alternativa: “guia”, más cerca de cómo suena, pero se confunde con «guía».
- [ ] `keep/library_texts#538` (delicadas, referencia): «"F-14"», «"Cat Gun"» → “F-14” y “Cat Gun”, sin traducir. El F-14 Tomcat es el avión de *Top Gun*, la escuela para el 1% de los mejores pilotos, y la película se conoce en español con ese nombre. El japonés lee la F como *fighter*; por eso va «un Digimon de combate», como «avión de combate». Alternativa, con el gato en español: “Top Miau”.

Por decidir:

- [ ] *Sniper Phantom* y *Strike Phantom* (`keep/library_texts#403`): quedaron en inglés, como las armas con nombre propio de otras fichas. Alternativa: «Fantasma francotirador» y «Fantasma de asalto».
- [ ] «Schwarz Koenig» (`#405`): la grafía alemana es «König», pero la fuente del juego no tiene la «ö».
- [ ] «Garra malvada» y «Gigamanos» (`#490`): solo están en el parche; la ficha japonesa no los trae. Del origen de este Digimon manda el japonés (E-1): es un Megadramon remodelado, no uno creado a la vez.
- [ ] «Mina Goldina» (`#521`, *Goldine Mine*), en serie con «Mina Platina» (`#102`).
- [ ] Nombres sin versión oficial encontrada, traducidos por el japonés, con la duda más clara primero:
  - «Bofetada a reacción» (`#388`), «Mezcla caótica número (1-10)» (`#398`), «Ruptura de ojo de serpiente» (`#397`), «Peine de garras» (`#543`) y «Pluma negra» (`#463`, del parche): el japonés es ambiguo o la forma en español es una elección.
  - Diez Guerreros, en alemán o italiano como en el original: «Gletscher Torpedo» (`#387`), «Tornado Gamba» y «Roseo Temporale» (`#390`), «Licht Nagel» (`#404`), «Schwarz Donner» y «Schwarz Koenig» (`#405`), «Geist Abend» y «Blut Evolution» (`#406`), «Schwarz Lehrsatz» y «Rot Kreuz» (`#408`), «Ewig Schlaf» y «Endlich Meteor» (`#409`).
  - Diez Guerreros, en español (`#382` a `#410`): «Bebé salamandra», «Bombardero de nieve», «Paso de avalancha», «Ultraturbulencia», «Rebanadora de Gilgamesh», «Viento de dolor», «Trueno definitivo», «Destructor de campo», «Tormenta condensadora», «Láser de trueno», «Danza de ametralladora», «Semilla de bloqueo», «Ciclón de hojas», «Mil púas», «Terremoto», «Bombardero huracán», «Caja sorpresa», «Escudo de la ironía», «Espejo generoso», «Reflector compensador», «Eliminador de zonas», «Amo de la oscuridad», «Devorador de muertos», «Emperador guardián de la oscuridad», «León azabache», «Valiente guerrero azabache», «Digizoide de obsidiana», «especie de fusión», «Anillo del Nibelungo», «Lanza de la condena», «Escudo de la expiación», «Fragmento de cristal» y «Autorreparación».
  - `#371` a `#377`: «Búmeran espiritual», «Ametralladora de granizo», «Lanza de orejas» y «Cortador giratorio».
  - `#435` a `#469`: «Puño de corona», «Miniprominencia», «Garra Fira», «Bomba Fira», «Danza del león carmesí», «Rugido purificador», «Garra lunar», «Ondas de orejas caídas», «Guantes lunares», «Flecha lagrimosa», «Patada de noche lunar», «Arquería de hielo», «Arquería oscura», «Bruma de la emperatriz», «Puñetazo Gawappa», «Rapero Gawappa», «Kouyoujou: remolino», «Tajo de luna creciente», «Principios de la celeridad», «Onda de redención», «Golpe arañazo», «Embestida Falco», «Garra espiral», «Mil picotazos», «Mordisco fracturador» y «Fuego abrasador».
  - `#485` a `#543`: «Hoja alada V», «Flecha a chorro», «Destructor del tiempo», «Cristal de muerte», «Espléndidos cerezos», «Revés de abanico», «Bola de trueno», «Fénix volador», «Pelea giratoria», «Colmillo terrestre», «Colmillo de las alturas», «Cuchilla 3D», «Torno a máxima potencia», «Hoja atómica» y «Tajo partidor».
