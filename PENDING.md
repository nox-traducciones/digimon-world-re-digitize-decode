# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Por decidir

- [ ] Parche en inglés: identificar a sus autores para darles crédito en el README y ver si ponen condiciones de uso.
- [ ] Créditos (`camp/EndrollPack.pack` y `map/fie14.res`): propuesta, dejarlos sin traducir. El adaptador no los exporta.
- [ ] Trato con el Dr. Petrov de Akiho, Yuuya y Jijimon: no hay líneas que lo muestren; se decide si aparece una.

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

Dos sirven para todo el juego:

- [ ] Muletilla «bake» (delicadas, muletilla), en unos 940 textos (200 distintos: `map/Apartment` y sus copias, `map/are01`, `map/gro41`, el correo 82...) → queda **«bake»**. Se lee igual que en japonés (バケ) y sale del nombre, *Bakemon*, que se ve en pantalla. Además sirve para las líneas que son solo eso («¡Bake, bake!») y ocupa poco. Cómo se usa: donde la pone el original, en minúscula, después de una coma y dentro de los signos («¿Quieres cambiar, bake?»); sola, «¡Bake!»; repetida, «¡Bake, bake!»; la risa, «¡Bakekeke!»; el estornudo (バッケショイ), «¡Bakechís!». Alternativa: «bu», que suena más a fantasma, pero pierde el nombre y no sirve para las líneas que son solo «bake». La traducción oficial de *Time Stranger* le pone «glup» en Latinoamérica y «bu» en España, en líneas donde el japonés no tiene muletilla; G-1 toma de ahí solo los términos.
- [ ] «Nume nume» (delicadas, muletilla), `keep/messages#214` y `map/are_npc348#0.4` → **«¡Nume, nume!»**. También sale del nombre, *Numemon*, y el ataque oficial ya se llama «Nume lodos». Alternativa: un ruido viscoso, «¡Chof, chof!», que se entiende solo pero no recuerda al nombre.

Línea por línea:

- [ ] `keep/messages#200` (delicadas, referencia): «I AM THE KING! I'M THE KING OF BEETLES! I'M HERCULESKABUTERIMON!» → «¡YO SOY EL REY! ¡EL REY DE LOS ESCARABAJOS! ¡SOY HERCULESKABUTERIMON!». *The King of Beetles* es como se conoce *MushiKing* fuera de Japón, y HerculesKabuterimon es un escarabajo; el parche no contradice al japonés («rey de los bichos»). Alternativa, con el inglés japonizado que el parche no trae: «¡AI AM DE KING! ¡EL REY DE LOS ESCARABAJOS! ¡AI AM HERCULESKABUTERIMON!».
- [ ] `keep/messages#204` (delicadas, onomatopeya): «It stinks! It stinks so bad my nose is squeaking!» → «¡Apesta, apesta! ¡Apesta tanto que me chilla la nariz!». El japonés hace «chuu chuu», la voz del ratón, y en español los ratones chillan. Alternativa: «¡Apesta tanto que la nariz me hace chu, chu!», más cerca de *Chuumon*.
- [ ] `keep/messages#208` (delicadas, juego de palabras): «BAKE BAKE! BAKEEE BAKE BAKE!» → «¡Vengo a espantarte, bakeee! ¡Soooy uuun fantaaasmaaa!». El japonés sí dice algo («¡me aparecí!, ¡soy un fantasma!», con las vocales estiradas) y juega con *bake*, que está en las dos palabras: va el sentido del japonés y se queda la muletilla. `keep/messages#120` tiene la misma frase: «¡Buuu! ¡Soooy uuun fantaaasmaaa!». Alternativa: «¡Bake, bake! ¡Bakeee, bake, bake!», como el parche.
- [ ] `keep/messages#213` (delicadas, juego de palabras): «It stinks, but I'm getting slowly used to it!» → «¡Apesta, pero le voy tomando el gusto a este olor!». El japonés juega con *kusai* (apestar) y *kuse ni naru* (volverse vicio); aquí el juego es tomarle el gusto a un olor. Alternativa: «¡Apesta, pero este olor como que envicia!».
- [ ] `keep/messages#214` (delicadas, muletilla): «*Nume nume!* I'm gonna cover you in poop!» → «¡Nume, nume! ¡Te voy a embarrar de popó!». Ver arriba. Alternativa: «¡Nume, nume! ¡Te voy a ensuciar!», como el japonés, que no nombra el popó.
- [ ] `keep/messages#217` (delicadas, muletilla): «It doesn't matter whenever it's day or night here, this is a nice play to live, bake!» → «Aquí da igual que sea de día o de noche, ¡es un gran lugar para vivir, bake!». Ver arriba. Alternativa: la misma con «bu».
- [ ] `keep/messages#221` (delicadas, muletillas): «Let's have a match, you and me! *Ook ook*» → «¡Un duelo! ¡Tú contra míii! ¡Uki, uki!». En japonés se dice «mí» en inglés (ミー) y estira las palabras; «tú contra míii» suena parecido, es correcto en español y no imita un acento. «Uki» es el grito de mono que el parche ya usa en `map/fie01`. Alternativa: «¡Un duelo, tú y yo! ¡Uh, uh, ah, ah!».
- [ ] `keep/messages#224` (delicadas, juego de palabras): «I'm a filth and I will introduce you to death!» → «¡Yo, inmundo! ¡Tú, al otro mundo!». En japonés, *obutsu* (inmundicia) está dentro de *odabutsu* (morirse); en español, «mundo» está en las dos. «Inmundo» es quien habla, que usa el *yo* masculino (おれ); al jugador no se le marca género. Alternativa: «¡Yo, excremento! ¡Tú, sin aliento!».
- [ ] `keep/messages#225` (delicadas, mala pronunciación): «ME HEYT U! HUH? IS IT SPELLED HATE?» → «¡YO OTIAR TÚ! ¿EH? ¿O SE DICE ODIAR?». La palabra sale mal y duda, como en los dos originales. Alternativa: «¡YO OLIAR TÚ! ¿EH? ¿O SE DICE ODIAR?», mezclada con *oler*, porque ahí todo apesta.
- [ ] `keep/messages#226` (delicadas, fórmula de fantasma): «I'm spookin' around in this place, from mornin' till night! Boo!» → «¡Ando espantando por aquí, de la mañana a la noche! ¡Buuu!». *Urameshiya* es lo que dicen los fantasmas japoneses; en español dicen «buuu». Alternativa: «¡Aquí, de la mañana a la noche: buuu, buuu!».
- [ ] `keep/messages#230` (delicadas, modismo): «It's been 100 years since we last met! I want to see you!» → «¡Cien años esperando este momento! ¡Ai guant yuuu!». El parche tradujo literal un modismo de duelo («por fin te encuentro, hasta aquí llegaste»); la frase es la típica de quien espera su revancha y conserva los cien años. Lo segundo es «I want you» escrito como suena, igual que en japonés. Alternativa: «¡Por fin nos vemos las caras! ¡Ai guant yuuu!».
- [ ] `keep/messages#233` (delicadas, muletilla): «I'm enjoying this metal body to the fullest!» → «¡Este cuerpazo de metal! ¡Saboréalo con kiaaalma!». Manda el japonés: le dice al jugador que lo pruebe bien, no que lo disfruta quien habla. Ahí el chillido de mono reemplaza una sílaba (*ajiwainasai* → *ajiwainakyai*), y aquí igual: «calma» → «kialma», con el «kia» de `keep/messages#212`. Alternativa: «¡Saboréalo bien, kiaaa!».
- [ ] `keep/messages#234` (delicadas, referencia): «I'm from the future and I was sent... to eliminate you!» → «Vengo del futuro y me enviaron... ¡para exterminarte!». Parece un guiño a *Terminator*, que en parte de Latinoamérica se llamó *El exterminador*; «exterminar» también es lo que dice el japonés (抹殺). Alternativa: «¡para eliminarte!».
- [ ] `keep/messages#253` (delicadas, referencia): «Flap your wings like a Birdramon! Soar like a Birdramon!» → «¡Flota como Birdramon! ¡Y además, flota como Birdramon!». Es «flota como mariposa, pica como abeja», y el chiste del japonés es que la segunda mitad repite la primera. Sin artículo, como la frase conocida. Su pareja es `keep/messages#312`: «¡Pica como Togemon! ¡Y además, pica como Togemon!». Alternativa: «¡Aletea como Birdramon! ¡Vuela como Birdramon!», como el parche.
- [ ] `keep/messages#254` (delicadas, juego de palabras): «A Kabuterimon wearing a Kabuto Helmet. How ridiculous!» → «¡Un Kabuterimon con un kabuto en la kabeza! ¡Qué ridiculez!». El japonés encadena *Kabuterimon*, *kabuto* y *kabuttoru* (llevar puesto en la cabeza); la «k» de «kabeza» es a propósito. Alternativa: «Un Kabuterimon con casco kabuto. ¡Qué ridiculez!», sin la falta de ortografía.
- [ ] `keep/messages#255` (delicadas, referencia): «Keep still! Don't move...just like a Guardromon!» → «Inmóvil... ¡como un Guardromon!». Es el lema de Sun Tzu «inmóvil como la montaña», con un Guardromon en vez de la montaña. Alternativa: «Firme... ¡como un Guardromon!».

### Lote interfaz-001 (2026-12-30)

- [ ] `keep/personalities#7` (reviewer, sin regla): «Estratégico» → «Estratega». El aviso de caja es cierto (83 px; máximo en inglés, 72): «Estratega» ocupa 70, es sustantivo como せんりゃくか y no marca género, pero el glosario fija «Estratégico» y cambiarlo pide decisión del usuario.
