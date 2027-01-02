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

### Lote criaturas-036 (2027-01-01)

- [ ] Aclaraciones entre paréntesis de los nombres: quedan como en el parche, igual que `Cherubimon (Evil)` y `Rapidmon (Armor)`. Son `(Orange)`, `(Virus)`, `(Green)`, `(White)`, `(Black)`, `(Boss)`, `(Alternate Color)`, `(Blitz Arm)` y `Fake ProfessorAgumon`. Alternativa: pasarlas al español, «Growlmon (naranja)».
- [ ] `keep/digimon_names#160`, `Monzaemon (Alternate Color)`: ocupa 216 píxeles y el máximo medido es 212. Parece un nombre interno; se mira en el juego.

### Lotes criaturas-033 a 035 (2027-01-01)

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/digivolution_hints#68` (delicadas, juego de palabras): «Also make sure to fill the fields with poop.» → «Y luego, ¡que sea lo que el popó quiera!». Manda el japonés, que cambia una palabra de un dicho («lo demás, que sea campo o que sea monte»: pase lo que pase) por «caca»; el parche lo tomó al pie de la letra. «Que sea lo que Dios quiera» significa lo mismo y admite el mismo cambio; «popó», como en el resto del juego. Alternativa: «Y después, ¡el diluvio... de popó!».
- [ ] `keep/card_set_names#69` (delicadas, juego de palabras): «Mamemon's» → «Un Mamemontón». El japonés esconde el nombre en una palabra común (*mame*, «aplicado»: «unos tipos muy *mame*»); aquí se esconde en «montón», y la descripción dice que hay muchas clases de Mamemon. Alternativa, sin el chiste: «Los Mamemon».
- [ ] `keep/card_set_names#85` (delicadas, referencia): «Monkey Pack» → «Parque de monos». Es lo que dice el japonés (*Monkey Park*); puede ser un guiño al parque de diversiones japonés Monkey Park, sin comprobar. Aunque no se reconozca, se entiende: son los Etemon y arman alboroto. Alternativa: «Isla de los monos».
- [ ] `keep/card_set_names#94` (delicadas, juego de palabras): «Jiji-Baba Set» → «Abuelitos Jiji y Baba». En japonés, *jijibaba* es «los viejos», dicho con confianza, y de ahí salen los nombres Jijimon y Babamon; «Jiji y Baba» solo no dice nada en español, y «abuelitos» le devuelve el sentido. Alternativa, más cerca del parche: «Set Jiji y Baba».

Por decidir:

- [ ] Datos útiles que solo trae el japonés y que no se agregaron por E-1. El más práctico, `keep/digivolution_hints#153`: «Digievoluciona más fácilmente desde Gomamon». También `keep/card_set_texts#4` (una frase sobre los tres cuernos y los nombres de los Devas). Propuesta: agregar el de `#153`, porque ayuda a jugar.
- [ ] `keep/card_set_names#55` y `#56`: «Dios del Sol del Olimpo» y «Dios de la Luna del Olimpo». Ningún texto del juego marca el género del segundo, Dianamon, que parece una diosa. Alternativa neutra para los dos: «Deidad solar del Olimpo» y «Deidad lunar del Olimpo».
- [ ] Nombres de set acortados para que quepan (T-3): «Diez Guerreros» (`#6`), «Digihuevo (Conocimiento)» (`#29`), «Digihuevo (Confiabilidad)» (`#31`), «Digihuevo (Amabilidad)» (`#34`), «Caballeros Reales: origen» (`#0`) y «Séquito de Ebonwumon» y parecidos (`#10` a `#13`, por *Seguidores*).
- [ ] `keep/card_set_names#48`: «Cuatro modos explosivos», por el «Modo Explosivo» oficial; sin forma oficial del grupo.
- [ ] `keep/card_set_texts#30`: atributo “Planta”, como en las fichas; el japonés dice «naturaleza» (自然).
- [ ] `keep/card_set_texts#87`: el japonés dice que llevan «(negro)» detrás del nombre, pero en el parche es «Black» delante, y así quedó; `#88` dice lo mismo.

### Lotes torneos-001 a 004 (2027-01-01)

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/battle_openings#26` (delicadas, muletilla): «Nyaho... Huh? <n1001>?» → «Miaujuuu... ¿Eh? ¿<n1001>?». El japonés mezcla un maullido con un saludo del tipo «yujú»; aquí se juntan «miau» y «yujú». El mismo saludo está en `keep/mail_texts#215`. Alternativa: «Ñaholaaa...».
- [ ] `keep/battle_defeats#108` (delicadas, referencia): «What the...?» → «¿Qué... dijiste...?». Manda el japonés: es la frase entrecortada que se hizo famosa en el manga *Bleach*, y va con los mismos dos cortes. La copia `#415` dice lo mismo. Alternativa: «¿Qué... has dicho...?».
- [ ] `keep/battle_openings#115`, `keep/battle_victories#115`, `keep/battle_defeats#115` (delicadas, muletilla): «toge» → «toge» («Perdí, toge.»), como en `keep/messages#512`: si cambia allá, cambia aquí. Alternativa: «togue».
- [ ] `keep/battle_openings#116` (delicadas, juego de palabras): «My dishes are burning... But I'll have you burning in battle, too!» → «Mi cocina está que arde... ¡y vas a ver cómo hago arder el combate!». El japonés usa «burning» para la cocina y para el combate; «arder» también sirve para los dos. Alternativa: «Mi cocina es puro fuego... ¡y el combate también lo será!».
- [ ] `keep/battle_defeats#207` (delicadas, onomatopeya): «Beep beep beep...» → «Pío, pío, pío...». El japonés es el piar de los pajaritos que giran sobre la cabeza de quien queda aturdido, y el dibujo animado es el mismo en español. Alternativa: «Veo pajaritos...».
- [ ] `keep/battle_victories#219` (delicadas, juego de palabras): «Oh, I turned that into a hunt myself... So, is this what beginner hunting is all about?» → «Ah, al final cacé yo... ¿Esto será cazar cazaprincipiantes?». El japonés repite la palabra, «cazar a los que cazan principiantes», y aquí se repite «caza» igual. Alternativa, más clara y sin el trabalenguas: «¿Esto será cazar a quien caza principiantes?».
- [ ] `keep/battle_defeats#225` (delicadas, referencia): «Burned...out...» → «Me... consumí... por com... pleto...». Recuerda al final del manga de boxeo *Ashita no Joe*, y «consumirse» sirve para el fuego y para el agotamiento. Alternativa: «Quedé... hecho... cenizas...».
- [ ] `keep/battle_openings#264`, `#664` (delicadas, referencia): «Hello, hello.» / «Our team's name is "DIGIMONS".» → «¡Buenas, buenas!» / «Somos el dúo “Digimons”.». Es la presentación de un dúo cómico japonés (*manzai*), y aquí se presentan como en un escenario. Alternativa para la segunda: «¡Y somos... “Los Digimons”!».
- [ ] `keep/battle_victories#264`, `#664` (delicadas, referencia): «I will not partner with you anymore!» / «Sorry about that!» → «¡Ya no puedo seguir haciendo dúo contigo!» / «¡Con su permiso, nos vamos!». Son las dos frases con que se cierra una rutina de *manzai*: uno se harta y se despiden del público. Alternativa para la segunda: «¡Muchas gracias, buenas noches!».
- [ ] `keep/battle_defeats#664` (delicadas, referencia): «Why?!» → «¡¿Pero qué dices?!». Responde a `#264`; en japonés es *nandeyanen*, la réplica clásica del dúo ante un disparate, no una pregunta. Alternativa: «¡¿Y eso por qué?!».
- [ ] `keep/battle_openings#310` (delicadas, muletilla): «I wonder, do you want to become my disciple? Then come at me!» → «¿Tantas ganitas tienes de aprender de mí? ¡Ven akíii!». El japonés habla como a un bebé y mete un chillido de mono («kii») dentro de «ven»; «aquí» ya trae ese chillido, y la «k» lo deja a la vista. Alternativa, sin la falta de ortografía: «¡Ven aquíii!».
- [ ] `keep/battle_defeats#310` (delicadas, muletilla): «*Grr* So, so f-frustrating!» → «¡Mukiii! ¡Q-Qué rabia!». Es un grito de rabia que también suena a mono, y no se confunde con el «Ukiii» de alegría. Alternativa: «¡Grrr!».
- [ ] `keep/battle_openings#319`, `keep/battle_victories#319` (delicadas, muletilla): «*Ook ook*», «*Ook*» → «Uki, ki, ki...», «¡Ukiii!». Es el grito de mono de `keep/messages#221`, primero como risa y después como festejo: si cambia allá, cambia aquí. Alternativa: «Uh, uh, ah, ah...».
- [ ] `keep/battle_openings#330`, `keep/battle_victories#330`, `keep/battle_defeats#330` (delicadas, referencia): «It's all a waste!», «It's a waste of time!», «You're still young...» → «¡¡Y todo en vano!!», «¡¡En vanooo!!», «¡¡Tú también eres juventud...!!». Parodia los discursos sobre la juventud y el «¡muda, muda!» del manga (*JoJo*); «en vano» sirve en las tres frases. En la última manda el japonés, que lo repite en la despedida. Alternativa: «inútil» en las tres («¡¡Inútiiil!!»).
- [ ] `keep/battle_openings#380`, `keep/battle_victories#380`, `keep/battle_defeats#380` (delicadas, juego de palabras): «Let's have a DF!», «Ezwin! [...] It stands for easy win!», «I'm gonna get my REV next time!» → «¡Bueno, vamos al comba!», «¡Vicfa! ¡Ah, es por “victoria fácil”!», «¡Perdí el comba! ¡La próxima me tomo la revan!». Quien habla lo abrevia todo, y aquí recorta las palabras como en «porfa» o «profe». Alternativa, con siglas: «CD» (combate de Digimon), «VF» (victoria fácil) y «REV» (revancha).
- [ ] `keep/battle_openings#382`, `keep/battle_defeats#382` (delicadas, juego de palabras): «I'm so jelly!», «Maybe I should take some Vitamin C instead of Jelly...» → «Qué envidia... ¡Envidia C!», «En vez de envidia C, debería tomar vitamina C...». El japonés termina «qué envidia» con la letra C y después la cambia por la vitamina; «envidia C» suena parecido a «vitamina C». Alternativa: «¡Qué envi-C!».
- [ ] `keep/battle_defeats#388`, `#688` (delicadas, juego de palabras): «Mega is worth a 1000!» / «Giga is worth 1000s of 1000s... 1000000...10000000!?» → «Un mega son 1000, y...» / «Un giga son 1000 veces 1000... 1,000,000... ¡¿Un millón?!». Entre los dos sacan mal la cuenta con los nombres de sus compañeros; la cifra es la del japonés, porque el parche pone un cero de más. Alternativa para la primera, como el parche: «¡Un mega son 1000!».
- [ ] `keep/battle_openings#393`, `#693` (delicadas, referencia): «Hey loser!» / «Come on, you bastard!» → «¡Shaaa! ¡Infeliz!» / «¡Ven por mí, infeliz!». Imitan los gritos del luchador Antonio Inoki; «infeliz» tiene la fuerza del japonés y no marca género. Alternativa: «¡Aaah! ¡Miserable!» / «¡Ven por mí, miserable!».
- [ ] `keep/battle_victories#393`, `#693` (delicadas, referencia): «You win by drawing strength from your opponent...» / «This is how you win by drawing power from your opponent! I call it the windmill theory!» → «Haces que tu rival llegue a fuerza 9...» / «¡Y le ganas con fuerza 10! ¡Esa es la teoría del molino de viento!». Es la teoría de Inoki: sacar 9 de fuerza del rival y ganarle con 10; además, «fuerza 9» es como se mide el viento. Alternativa: «Haces que tu rival saque un 9...» / «¡Y le ganas con un 10!».
- [ ] `keep/battle_defeats#393`, `#693` (delicadas, referencia): «If you fall, you just have to get back up again...» / «Life is full of challenges...» → «Si caes, solo tienes que volver a trepar...» / «La vida es una sucesión de desafíos...». Parecen frases célebres de Inoki, sin comprobar; suenan a lema sin conocerlas. Alternativa para la primera: «Si caes, basta con volver a levantarte...».
- [ ] `keep/battle_openings#402`, `keep/battle_victories#402`, `keep/battle_defeats#402` (delicadas, muletilla): «Ta-da! I'm PrinceMamemon!» → «¡Yo soy PrinceMamemon, he dicho!», y «he dicho» al final de cada frase que lleva la muletilla. El japonés termina todo con un *de aaaru* pomposo, de noble de cuento; «he dicho» es el cierre solemne equivalente. Alternativa: «así es».
- [ ] `keep/battle_victories#427` (delicadas, referencia): «I've destroyed another boring weakling.» → «OTRA VEZ HE DESTRUIDO ALGO SIN VALOR...». Manda el japonés: es la frase de Goemon, de *Lupin III* («otra vez he cortado algo sin valor»), con «destruir». Alternativa: «HE VUELTO A DESTRUIR ALGO INSIGNIFICANTE...».

Por decidir:

- [ ] `keep/battle_openings#347` (término): *Biomerge Digivolution* (マトリックスエヴォリューション) → «digievolución Biomerge», provisional: no está en el glosario, y `map/are_npc454#0.600` la llama *Matrix Digivolution*. Alternativa, como en japonés: «Matrix Evolution».
- [ ] `keep/battle_openings#286`, `#679` y las líneas de recepción del Coliseo (`#217`, `#257`, `#279`, `#300`), trato: en japonés le hablan al jugador con mucha formalidad; van de tú (E-30) porque no tienen ficha. Propuesta: usted para el mayordomo, y se decide con su ficha.
- [ ] `keep/battle_openings#314`, `keep/battle_victories#314`, `keep/battle_defeats#314`: 小僧 (*kid*) → «criatura», para no marcar el género del jugador.
- [ ] `keep/battle_openings#426`: *Berenjena* es el nombre de un arma y en español se lee como la verdura; quedó igual.

### Lotes torneos-005 a 008 (2027-01-01)

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/tournament_victories#14`, `keep/tournament_defeats#14` (delicadas, juego de palabras): «Your Digimon has digivolved, but by the looks of it, you did not.» / «Stunning! You're the Champion!» → «Tu Digimon habrá madurado, pero parece que tú todavía no.» / «¡Bravo! ¡El torneo Campeón es tuyo!». En japonés, el nombre de la etapa quiere decir «maduro», y la primera opone madurez e inmadurez; la segunda junta la etapa Campeón y el título, sin marcar el género de quien juega. Alternativa para la segunda: «¡Bravo! ¡El título de los Campeón es tuyo!».
- [ ] `keep/tournament_defeats#45` (delicadas, juego de palabras): «An irritating strategy... No, a restless strategy might've been better after all...» → «Debí usar el plan “muerde que muerde”... No, mejor habría sido el plan “mueve que mueve”...». El japonés pone a los planes nombres de onomatopeya repetida, uno de roer y otro de no estarse quieto; aquí se repite el verbo y los dos nombres suenan parecido. No se encontró ninguna referencia. Alternativa: «el plan roedor» y «el plan inquieto».
- [ ] `keep/tournament_defeats#47` (delicadas, referencia): «Master... I want to fight more...» → «Maestro... quiero pelear más...». Es la súplica de Mitsui a su entrenador en el manga de baloncesto *Slam Dunk*, con «pelear» en vez de jugar; «maestro», como en `keep/battle_victories#247`. Falta comprobar cómo lo dice el doblaje latino. Alternativa: «Maestro... quiero seguir peleando...».
- [ ] `keep/tournament_victories#56`, `keep/tournament_defeats#56` (delicadas, juego de palabras): «Your Digimon unfortunately seems to be quite flawed, hahaha.» / «Your Digimon is the perfect Ultimate...» → «Por desgracia, tu Digimon parece estar incompleto, ja, ja, ja.» / «Tu Digimon es un Definitivo de lo más completo...». En japonés, el nombre de la etapa quiere decir «completo»; el torneo entero juega con «completo» e «incompleto», desde el título. Alternativa para la segunda: «Tu Digimon es el Definitivo definitivo...», como en `#175`.
- [ ] `keep/tournament_intros#64` (delicadas, referencia): «"I've been up all night practicing." "That's great!" "But I always fall asleep during the matches..." "You gotta be kidding..."» → «“Me desvelo cada noche practicando.” “¡Qué bien!” “Pero en los combates siempre me duermo...” “¡Así no sirve de nada!”». Es el dúo cómico de `keep/battle_openings#264`: uno cuenta el disparate y el otro remata. El dialecto de Kansai no se imita, igual que en los combates. Alternativa para el remate: «“¡Pues vamos mal!”».
- [ ] `keep/tournament_victories#64` (delicadas, referencia): «That didn't go well for you... Well, it was still entertaining...» → «Casi no hubo risas... Y claro, si no tenemos gracia...». Manda el japonés: hablan de su propia rutina, que no hizo reír. Alternativa: «No hizo mucha gracia... Bueno, es que no es graciosa...».
- [ ] `keep/tournament_titles#74`, `keep/tournament_intros#74`, `keep/tournament_victories#74`, `keep/tournament_defeats#74` (delicadas, juego de palabras): «Ultimate Combination», «[...] are we the ultimate Tamers?», «Looks like your team wasn't the ultimate team!», «Your teamwork and your Digimon are both perfect.» → «Combinación definitiva», «¡Ahora solo falta ver si quien los entrena también es definitivo!», «¡Parece que su equipo no era el definitivo!», «¡Su equipo y sus Digimon son los definitivos!». El japonés repite en las cuatro la palabra que da nombre a la etapa; «definitivo» hace lo mismo con Definitivo. Alternativa, más natural y sin el juego: «perfecto» en las cuatro.
- [ ] `keep/tournament_intros#77` (delicadas, jerga): «I'm hoping for a chemical reaction from mixing things up!» → «¡A mezclarse! ¡Reacción química, porfis!». El japonés pide la reacción con una palabra de broma de los foros de internet; «porfis» pide en el mismo tono. Alternativa: «¡Se ruega mezcla y reacción química!».
- [ ] `keep/tournament_defeats#77` (delicadas, juego de palabras): «It appears that the combination of you two as a team has resulted in a positive reaction!» → «¡Aun con la mezcla, parece que su dupla dio positivo!». Es el resultado de un análisis, y «dar positivo» se dice igual en español. Alternativa: «¡parece que la reacción de su dupla fue positiva!».
- [ ] `keep/tournament_intros#159` (delicadas, referencia): «A real man fights with a Tyrannomon!» → «¡Un hombre elige Tyrannomon y punto!». Tiene la forma de un anuncio japonés de cerveza, «los hombres, callados y a beber Sapporo»; «y punto» conserva que no se discute. Alternativa: «¡Los hombres, sin chistar, Tyrannomon!».
- [ ] `keep/tournament_intros#160` (delicadas, juego de palabras): «Clear your mind, and you won't smell Sukamon!» → «Mente que no piensa, ¡Sukamon que no apesta!». El japonés cambia el final de un proverbio (con la mente en calma, hasta el fuego es fresco); aquí tiene la forma de «ojos que no ven, corazón que no siente», y rima. Alternativa: «Con la mente en blanco, ¡ni Sukamon apesta!».
- [ ] `keep/tournament_titles#163` (delicadas, referencia): «Light up the fire in your heart» → «Enciende mi fuego». Es el título japonés de «Light My Fire», de The Doors, y la presentación empieza con el «Come on, baby» de la canción; aquí va la traducción del título. Alternativa, más cerca del japonés: «Enciéndeme el corazón».
- [ ] `keep/tournament_titles#172`, `keep/tournament_intros#172` (delicadas, juego de palabras): «The Body of a Champion Digimon» / «I'm very proud of my Champion Digimon... Wanna take a peek?♪» → «Un cuerpo bien maduro♪» / «Mi cuerpo bien maduro es mi or-gu-llo... Te lo voy a en-se-ñar♪». La etapa quiere decir «maduro», y el coqueteo juega con eso, como «tan maduro» en `keep/battle_openings#372`; las sílabas separadas son las del japonés. Se pierde el nombre de la etapa. Alternativa para el título: «Un cuerpo de Campeón♪».
- [ ] `keep/tournament_titles#175`, `keep/tournament_victories#175`, `keep/tournament_defeats#175` (delicadas, juego de palabras): «The Ultimate Cup», «[...] a long way from being the Ultimate Digimon!», «Your Digimon is the ultimate Ultimate! [...]» → «Copa Definitiva», «¡Parece que todavía te falta mucho para tener al Digimon definitivo!», «¡Tu Digimon es el Definitivo definitivo! ¡Perfecto, perfecto!». El mismo juego de `#74`, con «definitivo» en las tres. Alternativa para la segunda, sin el juego: «¡Parece que todavía estás muy lejos de la perfección!».
- [ ] `keep/tournament_intros#193`, `keep/tournament_victories#193`, `keep/tournament_defeats#193` (delicadas, referencia): «If you have the energy, you can do anything! Oh yeaaaaah!», «It's important to have a winner's attitude! One day we'll show them all!», «Go for it, don't hesitate! You'll see...» → «¡Con energía, todo se puede! ¡Allá vamooos!», «¡Lo importante es no dejarse vencer y decir “ya verán algún día”!», «Avanza sin dudar... ¡Avanza y lo sabrás!». Es el luchador Antonio Inoki, como en `keep/battle_openings#393`: la primera es su saludo y la tercera, el final del poema de su despedida. De la segunda no se encontró la fuente. Suenan a lema sin conocerlas. Alternativa para la tercera: «No dudes y avanza... ¡Al avanzar lo entenderás!».
- [ ] `keep/tournament_intros#203`, `keep/tournament_defeats#203` (delicadas, muletilla): «*Chant chant*» → «¡Fúmbara, jámbara!» y «Fúmbara, jámbara... Jóñara, jáñara...». Son palabras mágicas sin sentido; quedan escritas como se leen en español, para que suenen igual. Las copias `#311` dicen lo mismo. Alternativa: «¡Abracadabra!».
- [ ] `keep/tournament_titles#205` (delicadas, referencia): «Fierce One-Man Army» → «Un ogro de lo más violento». Manda el japonés: cambia «hombre» por «ogro» en el título original de *Violent Cop*, la película de Takeshi Kitano. Aquí la película no se conoce por ese título, así que solo queda el sentido. Alternativa: «Cuidado: ogro violento».
- [ ] `keep/tournament_victories#259` (delicadas, referencia): «If you lie I'll know and make you swallow a thousand Togemon thorns!» → «¡Si mientes, te tragas mil Togemon!». Es el juramento de los niños japoneses, «si miento, me trago mil agujas», con Togemon, que está lleno de espinas; se entiende como amenaza exagerada sin conocerlo. Alternativa, más clara: «¡Si mientes, te tragas mil espinas de Togemon!».
- [ ] `keep/tournament_intros#262` (delicadas, juego de palabras): «Clash clash! Bam! [...] Come on, let's have a fight!» → «¡Pum, pum! ¡Un pumbate... un combate, anda!». En japonés, el grito de pelea se mete en la palabra siguiente y Rina se corrige; «pum» se mete igual en «combate». Alternativa: «¡Zas, zas! ¡Un zasbate... un combate, anda!».
- [ ] `keep/tournament_defeats#262` (delicadas, referencia): «Daymn! Just ya wait! You're no big deal!» → «¡Maldiciooón, ya verás! Uy, parezco personaje de relleno...». Manda el japonés: Rina se burla de sí misma, porque acaba de decir la frase típica del enemigo sin importancia. Alternativa: «Uy, eso es de enemigo de relleno...».
- [ ] `keep/tournament_intros#263` (delicadas, juego de palabras): «I'm gonna kick yer butt!» → «¡Vas a volar, vas a volar, vas a volaaaar!». El japonés repite dos veces el verbo cortado, «mandar a volar de un golpe», y a la tercera lo suelta en un grito. Alternativa: «¡A volar, a volar, a volaaaar!».
- [ ] `keep/tournament_victories#263` (delicadas, juego de palabras): «Come here, I'll give you some chocolate. Haha!» → «¡te doy un pochoco de chocolate! ¡Es broma♪!». El japonés junta «chocolate» y «un poquito», que empiezan igual; «pochoco» mete «choco» en «poco». Alternativa: «¡te doy un chocopoquito!».
- [ ] `keep/tournament_titles#264` (delicadas, juego de palabras): «No longer a Veemon» → «¡Que no es Veemon, que no-mon!». El japonés termina con un *mon* de berrinche infantil que repite el final de Veemon; aquí es la insistencia de «que no, que no» con la misma terminación. Alternativa, sin el juego: «¡Que no es Veemon, que no!».
- [ ] `keep/tournament_titles#326` (delicadas, referencia): «A God turned Child» → «Dios Hijo». Manda el japonés: es el término de la Trinidad, y en español existe el mismo. Alternativa, como el parche: «Un dios hecho niño».
- [ ] `keep/tournament_titles#333`, `keep/tournament_intros#333` (delicadas, doble sentido): «I'll make you mine» / «I'm gonna have you down on your knees with my technique!» → «Te haré ver las estrellas» / «Con mi técnica, a ti te voy a ha-cer ver las es-tre-llas...». El japonés insinúa sin decirlo; la frase hecha habla de un golpe y deja la insinuación en el tono y en las sílabas separadas, sin hacerla más explícita. Alternativa: «Te llevaré al cielo».
- [ ] `keep/tournament_defeats#333` (delicadas, insulto): «You little brat! For me to lose to some human trash...» → «¡Qué insolencia la de esta basura humana!». El japonés inventa un insulto, «trapo de basura»; es la misma palabra de `keep/battle_victories#533` y `keep/battle_defeats#533`, que ya dicen «basura humana»: si cambia allá, cambia aquí. Alternativa, para los tres: «trapo mugriento».
- [ ] `keep/comments#46` (delicadas, referencia): «Not an ounce of regret in my life!» → «¡No hay en mi vida ni un solo arrepentimiento!». Son las últimas palabras de Raoh en el manga *El puño de la Estrella del Norte*, y por eso van solemnes. Falta comprobar cómo lo dice el doblaje latino. Alternativa: «¡No me arrepiento de nada en mi vida!».

Por decidir:

- [ ] `keep/tournament_intros#130`, `keep/tournament_victories#130`, `keep/tournament_defeats#130`: ya seguían el eco de `keep/battle_openings#330` («juventud», «en vano») y quedaron igual; si cambia allá, cambia aquí.
- [ ] `keep/tournament_titles#193`: el japonés (燃える闘コンビ) mete «dúo» en el apodo de Inoki, «espíritu de lucha ardiente»; «Dúo de lucha ardiente» conserva el sentido, no el juego. No estaba marcada como delicada y no se tocó.
- [ ] `keep/tournament_intros#329`: «Chica Samurái» podría referirse a quien juega, y entonces marcaría su género; no queda claro a quién le habla.
- [ ] `keep/tournament_victories#154`: no queda claro qué es lo que debe detenerse; conviene verlo en el juego.
- [ ] `keep/tournament_intros#243`: «mi compañero» para Palmon, como en el resto del juego (G-3), aunque su voz suele ser femenina.
