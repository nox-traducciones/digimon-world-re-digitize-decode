# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Por decidir

- [ ] Parche en inglés: identificar a sus autores para darles crédito en el README y ver si ponen condiciones de uso.
- [ ] Créditos (`camp/EndrollPack.pack` y `map/fie14.res`): propuesta, dejarlos sin traducir. El adaptador no los exporta.

### De las fichas

- [ ] Errores del parche: cuando el inglés contradice al japonés (`map/fie04#21.1600` dice que no entiende un sentimiento; el japonés, que sí) → seguir al japonés solo en esos casos. E-1 hoy da prioridad al inglés, pero aquí el inglés es de un parche de fans.
- [ ] Groserías: el parche sube el tono (`map/for04#13.200`, `map/tem04#0.1100`, `map/for05#30.300`) → la intensidad del japonés, que es más leve. E-22 pide igualar el original.
- [ ] Género del jugador: puede ser Taiga o Rina, con el mismo texto → nunca se marca, ni en sus respuestas ni en lo que le dicen, aunque el japonés o el inglés lo traten de chico (`map/for05#17.100`, `map/are02#42.100`).
- [ ] Trato (E-30): *tú* en las siete fichas, con una excepción: Mirei trata de *usted* al Dr. Petrov.
- [ ] Ruso de Niko (`characters/niko.md`): recuperarlo donde lo trae el japonés, como «¡Jarashó!», «Spasiba» e «Izviniche»; el parche lo borró casi todo.
- [ ] Francés de Lili (`characters/lili.md`): lo agregó el parche; el japonés no lo trae → conservarlo solo donde está en el inglés, y bien escrito.
- [ ] Nombre completo de Lili: el parche alterna «Emilie» (`map/are02#138.900`) y «Emily» (`map/are_npc354#0.4`) → «Emilie de Rochefort».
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
