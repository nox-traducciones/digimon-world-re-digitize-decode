# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Por decidir

- [ ] Parche en inglés: identificar a sus autores para darles crédito en el README y ver si ponen condiciones de uso.
- [ ] Créditos (`camp/EndrollPack.pack` y `map/fie14.res`): propuesta, dejarlos sin traducir. El adaptador no los exporta.

### Glosario

Propuestas del terminólogo, agrupadas para aprobarlas por bloques. «Oficial» es *Time Stranger*, en español de Latinoamérica. Los anchos están medidos con `width` de `tools/layout.py`; el primer número es lo que ocupa el texto y el segundo, el límite.

#### 1. Choques entre reglas

- [ ] `keep/skill_names`, `keep/card_set_names` (terminólogo, G-1 y E-59): la oficial no es pareja con las mayúsculas («Disparo Aéreo», pero «Cañón de metal») → mayúscula solo en la primera palabra y en los nombres propios: «Disparo aéreo». En el glosario están tal cual; el chequeo no distingue mayúsculas.
- [ ] `keep/glossary_names#86` (terminólogo, G-1 y DECISIONS): «Yggdrasill» → «Yggdrasill». La oficial lo llama «Rey Drasil» (*King Drasil*) y en ella es también el nombre de un Digimon; el usuario ya decidió dejar los nombres del parche. Sale en 51 textos. La alternativa es «Rey Drasil».
- [ ] `keep/library_names_2#308`, `keep/library_names#472`, `keep/library_names#377` (terminólogo, DECISIONS): «ShineGreymon BM», «Cherubimon (Evil)», «Rapidmon (Armor)» → sin cambios, también el paréntesis y la sigla. La oficial los traduce: «ShineGreymon ME», «Cherubimon (Negro)», «Rapidmon (Armadura)».
- [ ] `keep/npc_names#4500` (terminólogo, G-2): «DigiEgg» (デジタマ, el huevo del que nace un Digimon) → «Digihuevo». Es la misma palabra que la oficial da a *Digi-Egg* (デジメンタル, el objeto de la Digievolución blindada). Se distinguen porque el objeto casi siempre lleva apellido («Digihuevo del Valor»). La alternativa es «Digitama».

#### 2. Estadísticas

- [ ] `keep/system#3` (terminólogo, G-2): «MP» → «PM» (23 px, 23). La oficial no tiene MP: usa SP, «PH». «PM» hace juego con «PS», que sí es oficial.
- [ ] `keep/system#9`, `keep/glossary_names#58` (terminólogo, G-2): «BRN», «Brains» → «INT» (26 px, 34), «Inteligencia». La oficial usa «INT» para otra estadística parecida (知力; aquí es 賢さ).
- [ ] `keep/item_texts`, `keep/digivolution_hints` (terminólogo, G-2): «Attack», «Defense», «Speed» con la palabra entera → «Ataque», «Defensa», «Velocidad». La oficial solo tiene fijas las siglas ATQ, DEF y VEL.

#### 3. Crianza

La oficial no tiene este sistema.

- [ ] `keep/system#46`, `#47` (terminólogo, G-2): «Happiness», «Discipline» → «Felicidad», «Disciplina»; en la ficha, «Felic.» (39 px, 42) y «Disc.» (36 px, 36).
- [ ] `keep/system#2701`, `#2702`, `#2703` (terminólogo, G-2): «PRAISE», «SCOLD», «SLEEP» → «ELOGIAR», «REGAÑAR», «DORMIR».
- [ ] `keep/item_texts#38` (terminólogo, G-2): «Fatigue» → «fatiga».
- [ ] `keep/glossary_names#50` (terminólogo, G-2): «Weight» → «Peso».
- [ ] `keep/system#49`, `#28` (terminólogo, G-2): «LIFE», «Life» → «VIDA», «Vida».
- [ ] `keep/system#31`, `#48`, `keep/glossary_names#55` (terminólogo, G-1): «Poop» → «popó» (36 px, 36). La oficial no es pareja: «popó» (6 veces), «excremento» (6) y «caca» (4).
- [ ] `keep/glossary_names#60` (terminólogo, G-2): «Care Mistakes» → «Errores de crianza».
- [ ] `keep/system#5204`, `#5205` (terminólogo, G-2): «Raised» (育成) → «Crianza»; «Training» → «Entrenamiento». La oficial traduce 育成 como «Entrenamiento», pero aquí son dos secciones distintas del mismo menú.
- [ ] `keep/system#6515`, `keep/glossary_texts#45` (terminólogo, G-2): «reincarnation», «reincarnate» → «reencarnación», «reencarnar». La oficial usa «renacer» en una frase suelta.
- [ ] `keep/glossary_names#52` (terminólogo, G-2): «Active Hours» → «Horario de sueño»; en la ficha, «Active» → «Sueño» (46 px, 46). El japonés es 寝起き, dormir y despertar.

#### 4. Elementos y personalidad

- [ ] `keep/system#19`, `keep/glossary_names#46` (terminólogo, G-2): «Special» (性質) → «Elemento». El inglés no lo dice, pero la entrada del glosario del juego lista los nueve elementos. En la ficha, «Elem.» (41 px, 52): entero ocupa 70.
- [ ] `keep/npc_names#4521` a `#4530` (terminólogo, G-2): «Fire», «Ice», «Air», «Nature», «Combat», «Machine», «Filth» → «Fuego», «Hielo», «Aire», «Naturaleza», «Lucha», «Máquina», «Suciedad»; «Nothingness» → «Nulo». «Luz» y «Oscuridad» ya son oficiales. La oficial tiene otra lista de elementos, aunque coinciden «Fuego», «Hielo» y «Nulo», y usa «Máquina» como clase. «Lucha» y no «Combate», porque *Battle* es «Combate». `#4525` dice «Battle» por *Combat*: también «Lucha».
- [ ] `keep/system#5611`, `#5612` (terminólogo, E-1): el parche cruzó los nombres: «Air Skills» es 自然技 (naturaleza) y «Nature Skills» es 大気技 (aire) → seguir al japonés: «Habilidades de Naturaleza» y «Habilidades de Aire».
- [ ] `keep/system#27`, `keep/glossary_names#48` (terminólogo, G-1): «Nature» (性格) → «Personalidad», que es la palabra oficial. En la ficha ocupa 94 px y entran 50: «Person.» (54) o «Pers.» (36). No lleva fila, porque *Nature* es también el elemento.
- [ ] `keep/personalities` (terminólogo, G-2): «Lively», «Brave», «Hardy», «Relaxed», «Clever», «Quiet», «Calm», «Strategist», «Timid» → «Animado», «Valiente», «Tenaz», «Relajado», «Listo», «Sereno», «Paciente», «Estratégico», «Tímido»; «Combi A», «Combi B», «Schemer», «Burst», «Build», «Crafty» → «Dúo A», «Dúo B», «Astuto», «Explosivo», «Build», «Taimado». «Valiente» y «Estratégico» son oficiales; el segundo ocupa 83 px y entran 72. «Calm» sigue al japonés, がまんづよい.

#### 5. Combate y estados

- [ ] `map/are02#79.100`, `keep/item_effects#9` (terminólogo, G-1): «Dot» (液晶化) → «Pixelación». La oficial lo llama «Cristalización», con el mismo efecto, pero aquí se explica que el Digimon toma aspecto de juego antiguo, de píxeles, y no tendría sentido.
- [ ] `map/are02#84.100`, `#80.100` (terminólogo, G-2): «Slow», «Noise» → «Lentitud», «Ruido».
- [ ] `map/are02#88.100` (terminólogo, G-2): «Summoning Skill» → «Habilidad de invocación»; «Summon» → «Invocar», que es oficial como verbo.
- [ ] `map/are02#73.100` (terminólogo, G-2): «Team Battle», «Target Link», «Combo», «Special Assist», «Success Zone» → «Combate en equipo», «Enlace de objetivo», «Combo», «Asistencia especial», «Zona de éxito».
- [ ] `keep/menus#116`, `keep/system#4400` (terminólogo, G-2): «Free Battle», «Ranking Battle» → «Combate libre», «Combate de clasificación».
- [ ] `keep/tournament_rules` (terminólogo, G-2): «Rookie Only», «Fire-type Only» → «Solo Novato», «Solo tipo Fuego», y así con todas.
- [ ] `keep/npc_names#4001` a `#4006` (terminólogo, G-2): «Log Splitting», «Giant Roulette», «Punch Blocking», «Bomb Evasion», «3D Ghost Leg», «Dice Matching» → «Rompetroncos», «Ruleta gigante», «Bloqueo de golpes», «Esquivabombas», «Escalera 3D», «Dados iguales». *Ghost Leg* es あみだくじ, el sorteo de líneas que se cruzan. Los mismos ejercicios tienen otros nombres en `keep/menus#210` a `#215`: usar siempre estos.

#### 6. El mundo y la historia

- [ ] `keep/npc_names#4103` (terminólogo, G-2): «Real World» → «Mundo Real», a juego con «Mundo Digital». La oficial habla de «mundo humano».
- [ ] `map/`, `keep/library_texts` (terminólogo, G-1): «Demon Lord» suelto → «Señor Demonio», como en «Siete Grandes Señores Demonio». Para el tipo 魔王型 la oficial dice «rey maligno»; propuesta, «Digimon Señor Demonio», porque el parche usa la misma palabra para el tipo y para el grupo.
- [ ] `keep/glossary_names#31` (terminólogo, G-2): «Memorial Stela», también escrito «Memorial Stella» → «Estela Conmemorativa».
- [ ] `keep/glossary_names#36`, `keep/key_item_names#31` (terminólogo, G-2): «Garbage Data», «Dummy Garbage» → «Datos Basura», «Datos Basura falsos».
- [ ] `keep/npc_names#4310`, `keep/glossary_names#91` (terminólogo, G-2): «Decode Level», «Decode Ability» → «Nivel de decodificación», «Capacidad de decodificación»; «aptitude» → «aptitud».
- [ ] `keep/glossary_names#32`, `#33` (terminólogo, G-2): «Digitize», «Re:Digitize» → «Digitalizar», «Re:Digitalizar»; «Digitization» → «Digitalización». El título del juego y la medalla `keep/medal_names#99` quedan en inglés.
- [ ] `keep/glossary_names#29` (terminólogo, G-1): «Digital Monsters» → sin traducir: es el título de un juego. La oficial dice «Monstruos Digitales», pero allí explica de dónde sale la palabra «Digimon».
- [ ] `keep/glossary_names#90` (terminólogo, G-2): «Digitter» → sin cambios, para conservar el juego con *Twitter*.
- [ ] `keep/glossary_names#40`, `#43`, `keep/npc_names#4104` (terminólogo, G-2): «GIGO», «Vitium», «Gospel» → sin cambios: «Compañía GIGO», «sede de GIGO», «Estructura Gospel».
- [ ] `keep/glossary_names#30`, `#35`, `#38`, `#41`, `#73` (terminólogo, G-2): «Blackening Incident», «Digital Life Form», «Digital Divide», «Dimensional Distortion», «Dimensional Collapse» → «Fenómeno de ennegrecimiento», «Forma de vida digital», «Brecha Digital», «Distorsión dimensional», «Colapso dimensional».
- [ ] `keep/item_names#391`, `#364` (terminólogo, G-2): «Larva Decoder», «X-Reduction Field» → «Decodificador Larva», «Campo reductor de X».
- [ ] `keep/medal_names#62`, `keep/card_set_names#53` (terminólogo, G-2): «X-Evolution», «Death-X-Evolution» → «Digievolución X», «Digievolución Death-X».
- [ ] `keep/card_set_names#8`, `#9` (terminólogo, G-2): «D-Brigade», «Big Death Stars» (en las fichas, «Big Death-Stars») → «Brigada D», «Big Death-Stars».
- [ ] `keep/card_set_names#14` y parecidos (terminólogo, G-2): «Agumon Line» → «Línea de Agumon». El japonés dice 進化, pero «Digievolución de Armadillomon» ocupa 227 px y entran 196.

#### 7. Lugares

- [ ] `keep/npc_names#3001`, `#3006` (terminólogo, G-2): «File City», «Jijimon's House» → «Ciudad File», a juego con «isla File», y «Casa de Jijimon».
- [ ] `keep/glossary_names#0` a `#9`, `#42` (terminólogo, G-2): «Railroad Plains», «Signpost Forest», «Fluorescent Cave», «Sunken Capital», «Gravel Wasteland», «Night Canyon», «Sewer Maze», «Bonkeno Volcano», «Powdery Cliff», «Binary Castle», «Ancient Bone Swamp» → «Llanura del Ferrocarril», «Bosque de las Señales», «Cueva Fluorescente», «Capital Sumergida», «Páramo de Grava», «Cañón Nocturno», «Laberinto de Alcantarillas», «Volcán Bonkeno», «Acantilado Nevado», «Castillo Binario», «Pantano de Huesos Antiguos». «Powdery» es nieve en polvo.
- [ ] `keep/npc_names#3052` y parecidos (terminólogo, T-3): los nombres de zona con paréntesis pasan del más largo en inglés (245 px): «Llanura del Ferrocarril (Gran Llanura)» ocupa 264 y «Pantano de Huesos Antiguos (Guarida)», 278 → completos, y abreviar solo si en el juego se cortan.
- [ ] `keep/npc_names#3180`, `#3036`, `#3193`, `#3194`, `#4101` (terminólogo, G-2): «Digitower», «Dimension Breach», «Heavenly Hall», «Sky Arena», «Digimon Arena» → «Digitorre», «Brecha Dimensional», «Salón Celestial», «Arena Celeste», «Arena Digimon». «Arena» es la palabra oficial para 闘技場.
- [ ] `keep/system#7810` a `#7814`, `keep/npc_names#3078`, `#3119` (terminólogo, G-2): «Train Garage», «Cherry's Observatory», «Big Cauldron Hall», «Drill Tunnel», «Frozen Sea Tanker», «Whamon's Wharf», «Clock Tower» → «Depósito de Trenes», «Mirador de Cherry», «Sala del Gran Caldero», «Túnel del Taladro», «Buque del Mar Helado», «Muelle de Whamon», «Torre del Reloj».
- [ ] `keep/glossary_names#62` a `#71`, `#93` a `#95` (terminólogo, G-2): «Warehouse», «Restaurant», «Training Gym», «Angel Clinic», «Treasure Hunting Shop», «Secret Item Shop», «Card Collector», «Birdra Transport», «Accessory Shop», «Parrot Carrier», «DoReMiFa Mansion», «Master Bar» → «Almacén», «Restaurante», «Gimnasio», «Clínica Ángel», «Tienda del Buscatesoros», «Tienda secreta», «Coleccionista de cartas», «Transportes Birdra», «Tienda de accesorios», «Viajes Parrot», «Mansión DoReMiFa», «Bar de Master».
- [ ] `keep/npc_names#3164`, `keep/system#7000`, `#5901` (terminólogo, G-2): «Fortune-telling shop», «Digi-Trade», «Meat Field» → «Casa del Adivino», «Digicomercio», «Campo de carne». «Adivino» es la palabra oficial.
- [ ] `keep/system#4803`, `keep/glossary_names#56` (terminólogo, G-2): «Digi-Storage», «Digital Storage» → «Digialmacén» para los dos, que en japonés son el mismo. No es el «Almacén» de objetos.

#### 8. Personas y apodos

- [ ] `keep/character_names`, `keep/glossary_names` (terminólogo, G-2): Taiga, Rina, Niko, Akiho, Yuuya, Lili, Sebastian, Petrov, Kenzou, Black, Digitorin, Sashenka, VeeVee → como los escribe el parche. «Dr. Petrov» → «Dr. Petrov»; «Young Lady» (お嬢様) → «señorita» (E-31).
- [ ] `keep/glossary_names#10` (terminólogo, G-3): el parche escribe «Akiho Rindo» una vez y «Akiho Rindou», seis → «Akiho Rindou».
- [ ] `keep/character_names#1035`, `keep/accessory_names#110` (terminólogo, G-3): «Takeru Takaishi» y «T.K.'s Cap» son la misma persona → «T.K. Takaishi» y «Gorra de T.K.», porque los demás van con el nombre occidental (Tai, Matt, Izzy, Kari).
- [ ] `keep/messages#522`, `keep/item_names#317` (terminólogo, G-2): «Nyanko Tamer», «V-Tamer» → «Nyanko Tamer», «V-Tamer», sin traducir: son un apodo de jugador y un título. En el resto, *Tamer* es «entrenador». El apodo sin traducir tampoco marca el género.

#### 9. Dinero, objetos y comida

- [ ] `keep/npc_names#4301`, `#4302`, `keep/system#67` (terminólogo, G-2): «Bit», «MB», «RP» → «Bit» (plural, «Bits»), «MB» y «PC» (puntos de clasificación).
- [ ] `keep/npc_names#4320`, `keep/system#1800` (terminólogo, G-2): «Medal», «Accessory» → «Medalla», «Accesorio». «Accesorios» sale en la oficial, en una frase.
- [ ] `keep/item_names` (terminólogo, G-2), por familias: «Disc», «Floppy», «Plugin», «Chip», «Memory», «Code», «Piece», «Lure» → «Disco», «Disquete», «Complemento», «Chip», «Memoria», «Código», «Fragmento», «Señuelo». Delante de lo que hace: «Chip de ataque», «Disco de PS». «Disco» y «Chip» son oficiales en otros objetos.
- [ ] `keep/item_names` (terminólogo, G-2): los tamaños «Small», «Medium», «Large», «Super» → «pequeño», «mediano», «grande», «súper»; la serie «Infinity» (ムゲン) → «infinito» o «infinita».
- [ ] `keep/item_names#45` a `#78` (terminólogo, G-2): los alimentos con «Digi-» → «Digi» pegado a la palabra en español, como en «Digihuevo»: «Digihongo», «Digianchoa», «Digicarpa».
- [ ] `keep/item_names#39` a `#41` (terminólogo, G-2): «Meat», «Giant Meat», «Sirloin» → «Carne», «Carne gigante», «Carne suprema». El japonés es 極上肉, carne de primera, y «solomillo» no se usa en toda América.
- [ ] `keep/key_item_names#26` (terminólogo, G-2): «Storage Card α» → «Tarjeta de almacenamiento α». No es una carta de juego.
- [ ] `keep/system#5509` (terminólogo, G-2): «Crown Digimon» → «Digimon con corona».
- [ ] `keep/system#4703` (terminólogo, G-2): «StreetPass» → sin traducir: es un nombre de Nintendo.

#### 10. Ataques sin nombre oficial

- [ ] `keep/skill_names` (terminólogo, G-2), los especiales: «Flame Bomber» → «Bombardero de llamas»; «Bad Message» → «Mensaje maligno»; «Rolling Upper» → «Gancho giratorio»; «Bada Boom» → «Noche de fuego»; «Fireball» → «Bola de fuego»; «Colorful Spark» → «Chispa colorida»; «Frozen Wind» → «Viento helado»; «Chaos Fire» → «Fuego del caos»; «Rising Destroyer» → «Destructor ascendente»; «Ice Phantom» → «Fantasma de hielo»; «Excrement» → «Excremento»; «Poseidon Force» → «Fuerza de Poseidón»; «Full Metal Breath» → «Aliento de metal»; «Trident Gaia» → «Gaia Tridente»; «Garbage Collection» → «Recolección de basura»; «Reduction» → «Reducción»; «Refactoring» → «Refactorización»; «Hades Force» → «Fuerza de Hades»; «Rosen Blood» → «Sangre de rosas»; «Baby Burner» → «Quemador bebé»; «Ice Spear» → «Lanza de hielo»; «Goma Milk Death» → «Muerte de leche y sésamo»; «Giant Crystal» → «Cristal gigante»; «Process F» → «Proceso F»; «Heartbreak Attack» → «Ataque rompecorazones»; «Dragon Wheel» → «Rueda de dragón»; «Cyclone Turbine» → «Turbina ciclónica»; «Master Fire» → «Fuego maestro»; «Metal Storm» → «Tormenta de metal». «Muerte de leche y sésamo» ocupa 191 px; el más largo en inglés, 183.
- [ ] `keep/finisher_names#2` a `#28` (terminólogo, G-2), los básicos: «Fire Tower» → «Torre de fuego»; «Fire Wall» → «Muro de fuego»; «Mine» → «Mina»; «Spread Bomb» → «Bomba dispersa»; «Magma Bomb» → «Bomba de magma»; «Flame Storm» → «Tormenta de llamas»; «Bubble Breath» → «Aliento de burbujas»; «Hailstone» → «Granizo»; «Splash» → «Salpicadura»; «Waterfall» → «Cascada»; «Heavy Rain» → «Lluvia intensa»; «Ice Statue» → «Estatua de hielo»; «Aurora Freeze» → «Aurora gélida»; «Electric Shoot» → «Disparo eléctrico»; «Wind Shoes» → «Zapatos de viento»; «Air Cutter» → «Tajo de aire»; «Electric Cloud» → «Nube eléctrica»; «Thunderstorm» → «Tormenta eléctrica»; «Confuse Storm» → «Tormenta confusa»; «Hurricane» → «Huracán»; «Poison Powder» → «Polvo venenoso»; «Earth Coat» → «Manto de tierra»; «Poison Circle» → «Círculo venenoso»; «Roots Bind» → «Atadura de raíces»; «Rock Fall» → «Caída de rocas»; «Land Slide» → «Derrumbe»; «Poison Storm» → «Tormenta venenosa».
- [ ] `keep/finisher_names#29` a `#61` (terminólogo, G-2): «Sonic Jab» → «Golpe sónico»; «Muscle Charge» → «Carga muscular»; «Spin Attack» → «Ataque giratorio»; «Heavy Impact» → «Impacto pesado»; «War Cry» → «Grito de guerra»; «Charge Attack» → «Ataque cargado»; «Fighting Aura» → «Aura de lucha»; «Dark Spirit» → «Espíritu oscuro»; «Light Soul» → «Alma de luz»; «Loose Cloud» → «Nube cegadora»; «Flash» → «Destello»; «Evil Squall» → «Chubasco maligno»; «Holy Sunshine» → «Sol sagrado»; «Judgment» → «Juicio»; «Mechanical Claw» → «Garra mecánica»; «Upgrade» → «Mejora»; «Energy Ball» → «Bola de energía»; «Anti-Attack Field» → «Campo antiataques»; «Heavy Laser» → «Láser pesado»; «Machine Fall» → «Caída de chatarra»; «DG Dimension V2» → «Dimensión DG V2»; «Dirty Kick» → «Patada sucia»; «Poop Trap» → «Trampa de popó»; «Poop Barrier» → «Barrera de popó»; «Random Poop Toss» → «Popó al azar»; «Poop Fall» → «Lluvia de popó»; «Ultimate Poop Hell» → «Infierno de popó»; «Bubbles» → «Burbujas»; «Deadly Counter» → «Contraataque letal»; «Data Wave» → «Onda de datos»; «Access Block» → «Bloqueo de acceso»; «Lossy Compression» → «Compresión con pérdida». El más largo en inglés ocupa 142 px y se pasan «Compresión con pérdida» (178) y «Tormenta de llamas» y «Tormenta venenosa» (144).

#### 11. Etiquetas donde no cabe el español

El límite es el ancho de la palabra inglesa (T-3).

- [ ] `keep/system#6`, `#11`, `#14`, `#22`, `#28`, `#42`, `#49`, `#50`, `#53` (terminólogo, T-3), se pasan por 9 píxeles o menos → completas, y se revisan en el juego: «ATQ» (34, 31), «Etapa» (41, 39), «Novato» (52, 50), «Edad» (38, 29), «Vida» (33, 28), «Mov. especial» (98, 96), «VIDA» (38, 33), «Datos» (43, 34), «Libre» (37, 34).
- [ ] `keep/system#12`, `#16`, `#18`, `#40`, `#41`, `#45`, `#54`, `#66` (terminólogo, T-3), abreviadas → «Apr. I» (38, 42) por *Aprendiz I* (74); «Definit.» (54, 63) por *Definitivo* (71); «Arm.» (35, 46) por *Armadura* (72); «Nom.» (39, 43) por *Nombre* (59); «Hab. norm.» (79, 95) por *Habilidades normales* (157); «Nada» (38, 39) por *Ninguno* (61); «Descon.» (59, 69) por *Desconocido* (95); «Pto.» (28, 38) por *Puesto* (50).
- [ ] `keep/system#2800`, `#2801`, `#2803`, `#2810`, `#2817`, `#2820`, `#2822`, `#2829`, `#2830`, `#2831` (terminólogo, T-3), botones → «Elegir» (42, 46) por el oficial *Confirmar* (73); «Atrás» (39, 35); «Orden» (47, 31) por *Ordenar* (61); «Reinic.» (49, 43); «Cerrar» (46, 41); «Anular» (47, 49) por *Cancelar* (63); «Regla» (41, 33); «Rango» (46, 36); «Mapa» (39, 31); «Borrar» (46, 49), que aquí es más claro que el oficial *Remover* (66).
- [ ] `keep/item_names`, `keep/key_item_names`, `keep/card_set_names`, `keep/skill_names` (terminólogo, T-3), nombres oficiales más largos que el mayor en inglés → completos, y se revisan en el juego: «Emblema de la Confiabilidad» (207, 186), «Emblema del Conocimiento» (200, 186), «Emblema de la Sinceridad» (189, 186), «Digihuevo de la Confiabilidad» (212, 196), «Digihuevo del Conocimiento» (205, 196), «Digihuevo de la Amabilidad» (198, 196), «Siete Grandes Señores Demonio» (238, 196), «Detonador de Desfile Mortal» (208, 183), «Aguijón de Hacha de Guerra» (204, 183), «Ataque de Núcleo del Alma» (199, 183), «Engranajes de erradicación» (196, 183), «Encantamiento de muerte» (189, 183), «Tenazas cortantes dobles» (186, 183) y «Chorro Superapestoso» (163, 142).

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] Guardar y volver a cargar una partida con la traducción puesta.
- [ ] Dónde se usa la tercera fuente, la chica (T-5): solo tiene kana, cifras y mayúsculas sin tilde.
- [ ] Textos de menú de un solo renglón que ya en inglés pasan de 500 píxeles (`keep/menus#130`, `keep/menus#10302`, `keep/system#7209` y parecidos): ver si el juego los baja, los desplaza o los corta.

## De los lotes
