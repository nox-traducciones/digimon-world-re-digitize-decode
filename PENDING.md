# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Por decidir

- [ ] Parche en inglés: identificar a sus autores para darles crédito en el README y ver si ponen condiciones de uso.
- [ ] Créditos (`camp/EndrollPack.pack` y `map/fie14.res`): propuesta, dejarlos sin traducir. El adaptador no los exporta.
- [ ] Trato con el Dr. Petrov de Akiho, Yuuya y Jijimon: no hay líneas que lo muestren; se decide si aparece una.

### De los lotes 002 a 007

- [ ] «popó» o «maldición» (`keep/system#31` y `#48`, `keep/glossary_names#55`, `keep/glossary_texts#55`, `keep/menus#480`): el parche dice *Poop*, pero el japonés llama のろい, «maldición», a lo que sube cuando el Digimon no usa el baño. Hoy las etiquetas dicen «popó», y los textos, «maldición». Propuesta: «Maldición» en todos; en la ficha, «Mald.», que se pasa por 4 píxeles.
- [ ] *Host* y *Guest* de las salas: «SEDE» y «VISITA» (`keep/system#62`, `#65`), para no marcar el género del jugador. Suenan a deporte. Propuesta: «CREA» y «ENTRA», si se ven como etiquetas junto a cada jugador.
- [ ] Voz de máquina: el japonés la escribe en katakana (`keep/messages#103`, `#291`, `#321`, `#332`, `#452`, `#461`, `#478`). Hoy unas van en mayúsculas y otras no. Propuesta: mayúsculas en todas.
- [ ] «Maestro» (マスター), como llama Sashenka a Niko, en unas 40 líneas de `map/`. Falta también la ficha de Sashenka.
- [ ] Clases del jugador (`keep/system#7500` a `#7530`): van como conceptos, para no marcar género («Ruptura», «Guardia», «Hechicería»). La más dudosa, `#7518`: «Servicio».

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] Guardar y volver a cargar una partida con la traducción puesta.
- [ ] Dónde se usa la tercera fuente, la chica (T-5): solo tiene kana, cifras y mayúsculas sin tilde.
- [ ] Textos de menú de un solo renglón que ya en inglés pasan de 500 píxeles (`keep/menus#130`, `keep/menus#10302`, `keep/system#7209` y parecidos): ver si el juego los baja, los desplaza o los corta.
- [ ] `keep/npc_names#3052` y parecidos (T-3): nombres de zona con paréntesis más anchos que el mayor en inglés → completos; se abrevian solo si se cortan.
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

- [ ] `keep/npc_names#4214` (delicadas, juego de palabras): «Kachin Gochujang» → «Gochuhielo». El japonés funde *kachinkochin* (duro de tan congelado) con *kochujan* (gochujang, la pasta de chile coreana); aquí se funden gochujang y hielo. Alternativa, más clara y sin el juego: «Gochujang congelado».
- [ ] `keep/npc_names#4233` (delicadas, refrán): «Digiflower Dumpling» → «Menos flores y más digidango». Es el refrán japonés «mejor dango que flores» (lo práctico antes que lo bonito) con un «digi»; aquí se entiende igual, y «flores» también son los halagos. Alternativa, con un refrán nuestro que cambia el sentido: «A falta de pan, digidango».
- [ ] `keep/npc_names#4240` (delicadas, juego de palabras): «Thunder Kinpira» → «Kinpirita reluciente». El japonés no habla de truenos: mezcla *kinpika* (dorado y reluciente) con *kinpira*, un salteado de raíces; aquí se mezcla con pirita, el mineral que brilla como el oro. Alternativa: «Kinpira reluciente».
- [ ] `keep/npc_names#4243` (delicadas, referencia): «Cookie Mousse» → «Ratón Galletito». El japonés dice *mouse*, no *mousse*, y suena a *Mickey Mouse*; aquí suena al ratón Miguelito. El aviso `regional` por «ratón» no aplica: es el animal. Alternativa, como el parche: «Mousse de galleta».
- [ ] `keep/npc_names#4249` (delicadas, juego de palabras): «Darkness-infused Bibimbap» → «Bibimbap de oscuridad adictiva». El japonés escribe *yamitsuki* (que envicia) con el signo de *yami* (oscuridad); aquí van las dos ideas juntas. Alternativa: «Bibimbap de oscuro vicio».
- [ ] `keep/npc_names#4252` (delicadas, juego de palabras): «White Croissant» → «Blanquinegruasán». El japonés encadena *shirokuro* (blanco y negro) con *kurowassan* (cruasán), y el parche perdió el negro; aquí se encadenan blanquinegro y cruasán. Alternativa, sin el juego: «Cruasán blanquinegro».

### interfaz-004

Líneas delicadas (E-23): se quedó la solución de quien tradujo, que ya funciona.

- [ ] `keep/menus#170` (delicadas, juego de palabras): «Tyrannotastic» → «Tiranosabroso». Es un sabor que, en japonés, «te hace sentir un tirano»; por el orden de la lista parece el de `keep/npc_names#4220`, que en japonés es de tiranosaurio. La palabra junta tiranosaurio, tirano y sabroso. Alternativa, más cerca del japonés: «Para sentirse tirano».
- [ ] `keep/menus#370` (delicadas, referencia): «Don't mix» → «No mezclar». Es una bebida que se llama como la advertencia de los envases de cloro, y en español esa advertencia dice lo mismo. Alternativa, con el «peligro» que trae el japonés: «Peligro: no mezclar».

### interfaz-006

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#68` (delicadas, juego de palabras): «Little Mame is what they call me... I'll show them who's little!» → «¡No me tomes por un frijolito solo porque soy chiquito!». El japonés dice «no me menosprecies» y le cambia una sílaba para que suene a *mame* (frijol) y a *Mamemon*; aquí queda el frijol, con rima. Alternativa: «¡Chiquito, sí, pero no me confundas con un frijol!».
- [ ] `keep/messages#96` (delicadas, juego de palabras): «THIS... IS... BEETLELAND!» → «¡ESTO... ES... BICHIDO!». El japonés funde *mushi* (bicho) con *bushido*, y las dos versiones suenan a «¡Esto es Esparta!», por eso va sin artículo. Alternativa: «ESTO... ES... ¡EL BICHIDO!».
- [ ] `keep/messages#97` (delicadas, referencia): «Caution: Flammable. Prevent contact with fire. At all times!» → «¡Prohibido encender fuego! ¡Di no a las llamas!». El japonés cita el lema de su campaña contra las drogas; aquí se oye «Di no a las drogas». Alternativa: «¡Prohibido el fuego! ¡Di no! ¡Jamás!».
- [ ] `keep/messages#345` (delicadas, referencia): «They call me the Black Slasher!» → «¡Me llaman Black el Destripador!». El japonés cambia el *Jack* de Jack el Destripador por *Black*, y en español funciona igual. Alternativa: «¡Black el Destripador, ese soy yo!».

### interfaz-007

Líneas delicadas (E-23): la solución ya está puesta y es provisional.

- [ ] `keep/messages#353` (delicadas, juego de palabras): «You are just a blank piece of paper! I'll snip you with my scissors! Victory!» → «¡Tienes la cabeza de papel! ¡Y yo, tijera: chas! ¡Gané!». En japonés *paa* es el papel del juego y también «bobo»; «cabeza de papel» insulta y pierde contra la tijera. Alternativa: «¡Qué papelón haces! ¡Y yo, tijera: chas! ¡Gané!».
- [ ] `keep/messages#400` (delicadas, referencia): «I'll teach you the difference between me and a WarGrowlmon!» → «¡El WarGrowlmon que sabe lo que es bueno, ese soy yo!». Manda el japonés, que parodia un anuncio de café («el hombre que sabe distinguir»); «saber lo que es bueno» también suena a anuncio. Alternativa: «¡Un WarGrowlmon de paladar exigente, ese soy yo!».
- [ ] `keep/messages#477` (delicadas, referencia): «The sea sure is a big place... Hey! What do you think you're looking at?!» → «La maaar estaba sereeena... ¡¿Y tú qué miras, eh?!». El japonés canta una canción infantil sobre el mar y se corta al ver que lo miran; aquí canta una nuestra. Alternativa, con la letra japonesa: «El maaar, qué ancho eees... ¡¿Y tú qué miras, eh?!».
- [ ] `keep/messages#512`, `#513`, `#514` (delicadas, muletilla): «toge» → «toge», igual que «bake»: sale de *Togemon*, va donde la pone el original, en minúscula, después de una coma y dentro de los signos («¡Adelante, toge!»). Se repite en `map/tow46` y en otros textos; si se aprueba, `#299` («Togueee...») pasaría a «Togeee...». Alternativa: «togue», que se lee como en japonés pero se aleja del nombre.
- [ ] `keep/messages#520` (delicadas, término): «Master... Please calm down.» → «Maestro... Por favor, cálmate.». La línea no trae hablante, pero en el resto del juego solo Sashenka llama マスター a alguien, y siempre a Niko: por eso el masculino; *Time Stranger* usa «maestro» para *Master*, aunque allí el japonés es 師匠. Falta decidirlo como término: sale en unas 40 líneas de `map/`. Alternativa: «Jefe...», más de compañero que de alumno.
- [ ] `keep/messages#521`, `#522`, `#523`, `#531`, `#539` (delicadas, referencia): なう («now», la moda de Twitter en Japón; el parche usa etiquetas como «#AkihoIsAboutToFall») → «#Ahora: ...» al comienzo, como en las redes de Latinoamérica: «#Ahora: Akiho se cayó♪», y la respuesta, «¡Nada de “#ahora♪”!». En `#521` manda el japonés: ya se cayó. Serviría igual en `#605` y `#1232`, sin traducir. Alternativa: «en vivo» («Akiho en el suelo, en vivo♪»), que suena más a video.
