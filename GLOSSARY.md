# Glosario

Términos fijos de la traducción. La guía de estilo está en [STYLE.md](STYLE.md).

## Reglas

- **G-1** Si la serie tiene una traducción oficial al español (otro juego, el anime, un manual), los términos que comparte con este juego llevan el nombre oficial. Se toma solo el término; el registro es siempre el de esta traducción. La fuente es *Digimon Story: Time Stranger*, en su español de Latinoamérica [DECISIONS 2026-12-29]. [IVA]
- **G-2** Lo propio de este juego se decide aquí. Hasta que esté decidido, el término va a [PENDING.md](PENDING.md) con una propuesta. [IVA]
- **G-3** Un término de esta tabla se usa igual en todo el juego. `loc.py check` avisa cuando el original lo tiene y la traducción no (`glosario`). [Encargo §6]

## Cómo se arma

1. El terminólogo revisa los candidatos (los de la fuente oficial, si hay, y los términos de sistema del juego) y propone las filas: *oficial* si es el mismo término, o *por decidir* si significa otra cosa en este juego.
2. Las filas *oficial* entran a la tabla. Las *por decidir* van a [PENDING.md](PENDING.md) para que las decida el usuario.

## Términos

Por sección. *Oficial* (G-1) o *decidido* por el usuario (G-2), con fecha. La primera columna es el original en inglés; `loc.py` lee toda tabla cuya cabecera empiece por `| Inglés |`.

Fuente de todas: *Digimon Story: Time Stranger*, español de Latinoamérica (G-1). Los nombres de Digimon no llevan fila: quedan como los escribe el parche [DECISIONS 2026-12-29].

Las minúsculas van como en la oficial: los términos comunes, en minúscula a media frase (E-59); en una etiqueta o al empezar, con mayúscula.

### Sistema y mundo

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Digital World | Mundo Digital | oficial (G-1), 2026-12-29 | lugar |
| Dark Area | Zona Oscura | oficial (G-1), 2026-12-29 | lugar |
| Net Ocean | Océano Net | oficial (G-1), 2026-12-29 | lugar |
| File Island | isla File | oficial (G-1), 2026-12-29 | lugar |
| Mt. Infinity | Montaña Infinita | oficial (G-1), 2026-12-29 | lugar. El parche también escribe *Infinity Mountain* y *Mt. Inf.* |
| Infinity Mountain | Montaña Infinita | oficial (G-1), 2026-12-29 | lugar, el mismo que *Mt. Infinity* |
| Mt. Inf. | Montaña Infinita | oficial (G-1), 2026-12-29 | abreviatura del parche en dos nombres de zona |
| Kernel | Núcleo | oficial (G-1), 2026-12-29 | lugar. En la oficial, «el Núcleo (o el "Dominio de los Dioses")» |
| Digivice | Digivice | oficial (G-1), 2026-12-29 | aparato |
| Tamer | entrenador | oficial (G-1), 2026-12-29 | femenino, *entrenadora*. El género se decide por quién es (E-40, E-41) |
| Tamers | entrenadores | oficial (G-1), 2026-12-29 | plural |
| Partner | compañero | oficial (G-1), 2026-12-29 | el Digimon que acompaña al jugador. *Partner Digimon*: «Digimon compañero» |
| Partners | compañeros | oficial (G-1), 2026-12-29 | plural |
| Digivolution | Digievolución | oficial (G-1), 2026-12-29 |  |
| Digivolutions | Digievoluciones | oficial (G-1), 2026-12-29 | plural |
| digivolve | digievolucionar | oficial (G-1), 2026-12-29 | verbo; vale para todas sus formas |
| digivolves | digievolucionar | oficial (G-1), 2026-12-29 | verbo |
| digivolved | digievolucionar | oficial (G-1), 2026-12-29 | verbo |
| Digivolves | digievolucionar | oficial (G-1), 2026-12-29 | verbo |
| Digivolved | digievolucionar | oficial (G-1), 2026-12-29 | verbo |
| DNA Digivolution | Digievolución de ADN | oficial (G-1), 2026-12-29 |  |
| DNA Digivolutions | Digievolución de ADN | oficial (G-1), 2026-12-29 | en plural, *Digievoluciones de ADN* |
| Armor Digivolution | Digievolución blindada | oficial (G-1), 2026-12-29 | la etapa se llama *Armadura* |
| Digi-Egg | Digihuevo | oficial (G-1), 2026-12-29 | objeto de la Digievolución blindada. No es *DigiEgg* (デジタマ), que está por decidir |
| Digi-Eggs | Digihuevos | oficial (G-1), 2026-12-29 | plural |
| Crest | Emblema | oficial (G-1), 2026-12-29 |  |
| DigiCore | diginúcleo | oficial (G-1), 2026-12-29 |  |
| DigiCores | diginúcleos | oficial (G-1), 2026-12-29 | plural |
| DigiMemory | Digirrecuerdo | oficial (G-1), 2026-12-29 | objeto que guarda una invocación. En la oficial sale una sola vez |
| DigiMemories | Digirrecuerdo | oficial (G-1), 2026-12-29 | en plural, *Digirrecuerdos* |
| X-Antibody | Anticuerpo X | oficial (G-1), 2026-12-29 |  |
| X Antibody | Anticuerpo X | oficial (G-1), 2026-12-29 | otra grafía del parche |
| X-Program | Programa X | oficial (G-1), 2026-12-29 |  |
| Chrome Digizoid | Digizoide cromado | oficial (G-1), 2026-12-29 | metal. La oficial también usa *Cronodigizoide* (10 veces contra 17) |
| Blue Digizoid | Digizoide azul | oficial (G-1), 2026-12-29 | metal |
| Red Digizoid | Digizoide rojo | oficial (G-1), 2026-12-29 | metal |
| Gold Digizoid | Digizoide dorado | oficial (G-1), 2026-12-29 | metal |
| Holy Ring | Anillo sagrado | oficial (G-1), 2026-12-29 |  |
| Digital Hazard | peligro digital | oficial (G-1), 2026-12-29 | símbolo de algunos Digimon |
| Colosseum | Coliseo | oficial (G-1), 2026-12-29 | lugar |
| Item Shop | Tienda de objetos | oficial (G-1), 2026-12-29 | lugar |
| Card Shop | Tienda de cartas | oficial (G-1), 2026-12-29 | lugar |
| Card | Carta | oficial (G-1), 2026-12-29 | carta de juego. *Storage Card* y *QR Code* no lo son |
| Cards | Cartas | oficial (G-1), 2026-12-29 | plural |
| Item | Objeto | oficial (G-1), 2026-12-29 |  |
| Items | Objetos | oficial (G-1), 2026-12-29 | plural |
| Key Items | Objetos clave | oficial (G-1), 2026-12-29 |  |
| Tournament | torneo | oficial (G-1), 2026-12-29 |  |

### Etapas, tipos y estadísticas

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Fresh | Aprendiz | oficial (G-1), 2026-12-29 | etapa (幼年期1). En la ficha, *Aprendiz I*. No es el adjetivo de *Fresh Digifish* |
| In-Training | Aprendiz | oficial (G-1), 2026-12-29 | etapa (幼年期2). En la ficha, *Aprendiz II*; en general, *Aprendiz* |
| Baby 1 | Aprendiz I | oficial (G-1), 2026-12-29 | la misma etapa que *Fresh* |
| Baby 2 | Aprendiz II | oficial (G-1), 2026-12-29 | la misma etapa que *In-Training* |
| Baby Digimon | Digimon aprendiz | oficial (G-1), 2026-12-29 | la misma etapa, en frases |
| Rookie | Novato | oficial (G-1), 2026-12-29 | etapa. En frases, en minúscula: «Digimon novato» |
| Champion | Campeón | oficial (G-1), 2026-12-29 | etapa. También es el campeón de un torneo |
| Ultimate | Definitivo | oficial (G-1), 2026-12-29 | etapa. En nombres sueltos traduce otras palabras (究極, 終局) |
| Mega | Mega | oficial (G-1), 2026-12-29 | etapa |
| Armor | Armadura | oficial (G-1), 2026-12-29 | etapa. En la etiqueta del menú no cabe: ver PENDING.md |
| Armor-level | blindado | oficial (G-1), 2026-12-29 | en las fichas: «Digimon bestia blindado» |
| Attribute | Atributo | oficial (G-1), 2026-12-29 | Vacuna, Datos, Virus y Libre. El cruce por japonés daba *Elemento*, pero aquí 属性 es lo que la oficial llama *Attribute* |
| Vaccine | Vacuna | oficial (G-1), 2026-12-29 | atributo |
| Data | Datos | oficial (G-1), 2026-12-29 | atributo, y la palabra común |
| Virus | Virus | oficial (G-1), 2026-12-29 | atributo |
| Free | Libre | oficial (G-1), 2026-12-29 | atributo |
| Light | Luz | oficial (G-1), 2026-12-29 | elemento |
| Darkness | Oscuridad | oficial (G-1), 2026-12-29 | elemento |
| HP | PS | oficial (G-1), 2026-12-29 | estadística. Con 最大HP, *PS máximos* |
| ATK | ATQ | oficial (G-1), 2026-12-29 | estadística |
| DEF | DEF | oficial (G-1), 2026-12-29 | estadística |
| SPD | VEL | oficial (G-1), 2026-12-29 | estadística |
| Special Move | movimiento especial | oficial (G-1), 2026-12-29 |  |
| Special Moves | movimientos especiales | oficial (G-1), 2026-12-29 | plural |
| Signature Move | movimiento característico | oficial (G-1), 2026-12-29 | en las fichas |
| Skill | Habilidad | oficial (G-1), 2026-12-29 |  |
| Skills | Habilidades | oficial (G-1), 2026-12-29 | plural |
| Poison | Veneno | oficial (G-1), 2026-12-29 | estado |
| Paralysis | Parálisis | oficial (G-1), 2026-12-29 | estado |
| Confusion | Confusión | oficial (G-1), 2026-12-29 | estado |
| abnormal Status | estados anómalos | oficial (G-1), 2026-12-29 |  |
| abnormal status | estados anómalos | oficial (G-1), 2026-12-29 |  |
| Battle | Combate | oficial (G-1), 2026-12-29 |  |
| Battles | Combates | oficial (G-1), 2026-12-29 | plural |
| Gauge | indicador | oficial (G-1), 2026-12-29 | la barra que se llena o se detiene |

### Grupos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Royal Knights | Caballeros Reales | oficial (G-1), 2026-12-29 |  |
| Royal Knight | Caballero Real | oficial (G-1), 2026-12-29 | singular |
| Holy Knight | Caballero sagrado | oficial (G-1), 2026-12-29 |  |
| Seven Great Demon Lords | Siete Grandes Señores Demonio | oficial (G-1), 2026-12-29 |  |
| 7 Great Demon Lords | Siete Grandes Señores Demonio | oficial (G-1), 2026-12-29 | el mismo grupo, escrito con cifra |
| Olympos XII | Doce Olímpicos | oficial (G-1), 2026-12-29 |  |
| Celestial Digimon | Digimon Celestiales | oficial (G-1), 2026-12-29 | la oficial: «los Tres Digimon Celestiales» |
| Digimon Sovereigns | Digimon Soberanos | oficial (G-1), 2026-12-29 | la oficial: «los Cuatro Digimon Soberanos» |
| Digimon Sovereign | Digimon Soberano | oficial (G-1), 2026-12-29 | singular |
| Four Holy Beasts | Cuatro Digimon Soberanos | oficial (G-1), 2026-12-29 | los mismos *Digimon Sovereigns*, con otro nombre en el parche |
| Deva | Deva | oficial (G-1), 2026-12-29 | plural, *Devas* |
| Four Great Dragons | Cuatro Grandes Dragones | oficial (G-1), 2026-12-29 |  |
| Ten Legendary Warriors | Diez Guerreros Legendarios | oficial (G-1), 2026-12-29 |  |
| Crack Team | Equipo Crack | oficial (G-1), 2026-12-29 |  |
| Virus Busters | cazadores de virus | oficial (G-1), 2026-12-29 |  |
| Nightmare Soldiers | Soldados Pesadilla | oficial (G-1), 2026-12-29 | la oficial, en singular: «Soldado Pesadilla» |
| Prototype Digimon | Digimon prototipo | oficial (G-1), 2026-12-29 |  |
| Bancho | bancho | oficial (G-1), 2026-12-29 | título; queda igual |

### Emblemas y Digihuevos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Digi-Egg of Courage | Digihuevo del Valor | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Friendship | Digihuevo de la Amistad | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Love | Digihuevo del Amor | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Knowledge | Digihuevo del Conocimiento | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Purity | Digihuevo de la Sinceridad | oficial (G-1), 2026-12-29 | 純真, el que en los demás textos es *Sincerity* |
| Digi-Egg of Sincerity | Digihuevo de la Sinceridad | oficial (G-1), 2026-12-29 | 純真. Excepción: en `keep/card_set_names#31` y `keep/card_set_texts#31` el parche puso *Sincerity* a 誠実, que es *de la Confiabilidad* |
| Digi-Egg of Reliability | Digihuevo de la Confiabilidad | oficial (G-1), 2026-12-29 | 誠実 |
| Digi-Egg of Hope | Digihuevo de la Esperanza | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Light | Digihuevo de la Luz | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Kindness | Digihuevo de la Amabilidad | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Miracles | Digihuevo de los Milagros | oficial (G-1), 2026-12-29 |  |
| Digi-Egg of Fate | Digihuevo del Destino | oficial (G-1), 2026-12-29 |  |
| Crest of Courage | Emblema del Valor | oficial (G-1), 2026-12-29 |  |
| Crest of Friendship | Emblema de la Amistad | oficial (G-1), 2026-12-29 |  |
| Crest of Love | Emblema del Amor | oficial (G-1), 2026-12-29 |  |
| Crest of Knowledge | Emblema del Conocimiento | oficial (G-1), 2026-12-29 |  |
| Crest of Sincerity | Emblema de la Sinceridad | oficial (G-1), 2026-12-29 | 純真 |
| Crest of Reliability | Emblema de la Confiabilidad | oficial (G-1), 2026-12-29 | 誠実 |
| Crest of Hope | Emblema de la Esperanza | oficial (G-1), 2026-12-29 |  |
| Crest of Light | Emblema de la Luz | oficial (G-1), 2026-12-29 |  |

### Tipos de Digimon (en las fichas)

La nota es el tipo en japonés. En la oficial, el tipo va detrás y en minúscula: «Digimon bestia humanoide».

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Cyborg Digimon | Digimon androide | oficial (G-1), 2026-12-29 | サイボーグ型 |
| Insect Digimon | Digimon insectoide | oficial (G-1), 2026-12-29 | 昆虫型 |
| Beast Digimon | Digimon bestia | oficial (G-1), 2026-12-29 | 獣型 |
| Angel Digimon | Digimon ángel | oficial (G-1), 2026-12-29 | 天使型 |
| Bird Digimon | Digimon ave | oficial (G-1), 2026-12-29 | 鳥型 |
| Mammal Digimon | Digimon mamífero | oficial (G-1), 2026-12-29 | 哺乳類型 |
| Mutant Digimon | Digimon mutante | oficial (G-1), 2026-12-29 | 突然変異型 |
| Beast Man Digimon | Digimon bestia humanoide | oficial (G-1), 2026-12-29 | 獣人型 |
| Dragon Digimon | Digimon dragón | oficial (G-1), 2026-12-29 | 竜型 |
| Dinosaur Digimon | Digimon dinosaurio | oficial (G-1), 2026-12-29 | 恐竜型 |
| Aquatic Digimon | Digimon acuático | oficial (G-1), 2026-12-29 | 水棲型 |
| Holy Knight Digimon | Digimon caballero sagrado | oficial (G-1), 2026-12-29 | 聖騎士型 |
| Demon Man Digimon | Digimon hechicero | oficial (G-1), 2026-12-29 | 魔人型 |
| Plant Digimon | Digimon planta | oficial (G-1), 2026-12-29 | 植物型 |
| Machine Digimon | Digimon máquina | oficial (G-1), 2026-12-29 | マシーン型 |
| Fairy Digimon | Digimon hada | oficial (G-1), 2026-12-29 | 妖精型 |
| Reptile Digimon | Digimon reptil | oficial (G-1), 2026-12-29 | 爬虫類型 |
| Puppet Digimon | Digimon marioneta | oficial (G-1), 2026-12-29 | パペット型 |
| Giant Bird Digimon | Digimon ave gigante | oficial (G-1), 2026-12-29 | 巨鳥型 |
| Mythical Beast Digimon | Digimon bestia mítica | oficial (G-1), 2026-12-29 | 幻獣型 |
| Fallen Angel Digimon | Digimon ángel oscuro | oficial (G-1), 2026-12-29 | 堕天使型 |
| Slime Digimon | Digimon gelatinoso | oficial (G-1), 2026-12-29 | スライム型 |
| Holy Beast Digimon | Digimon bestia sagrada | oficial (G-1), 2026-12-29 | 聖獣型 |
| Demon Beast Digimon | Digimon bestia oscura | oficial (G-1), 2026-12-29 | 魔獣型 |
| God Man Digimon | Digimon deidad | oficial (G-1), 2026-12-29 | 神人型 |
| Beast Dragon Digimon | Digimon bestia dragón | oficial (G-1), 2026-12-29 | 獣竜型 |
| Flame Digimon | Digimon fuego | oficial (G-1), 2026-12-29 | 火炎型 |
| Dragon Man Digimon | Digimon dragón humanoide | oficial (G-1), 2026-12-29 | 竜人型 |
| Archangel Digimon | Digimon arcángel | oficial (G-1), 2026-12-29 | 大天使型 |
| Seraph Digimon | Digimon serafín | oficial (G-1), 2026-12-29 | 熾天使型 |
| Undead Digimon | Digimon no muerto | oficial (G-1), 2026-12-29 | アンデッド型 |
| Amphibian Digimon | Digimon anfibio | oficial (G-1), 2026-12-29 | 両生類型 |
| Mythical Dragon Digimon | Digimon dragón mítico | oficial (G-1), 2026-12-29 | 幻竜型 |
| Mollusk Digimon | Digimon molusco | oficial (G-1), 2026-12-29 | 軟体型 |
| Demon Dragon Digimon | Digimon dragón oscuro | oficial (G-1), 2026-12-29 | 魔竜型 |
| Warrior Digimon | Digimon guerrero | oficial (G-1), 2026-12-29 | 戦士型 |
| Composite Digimon | Digimon composición | oficial (G-1), 2026-12-29 | 合成型 |
| Ancient Beast Digimon | Digimon bestia antigua | oficial (G-1), 2026-12-29 | 古代獣型 |
| Larva Digimon | Digimon larva | oficial (G-1), 2026-12-29 | 幼虫型 |
| Marine Animal Digimon | Digimon bestia marina | oficial (G-1), 2026-12-29 | 海獣型 |

### Ataques

El español sale del nombre japonés, no del inglés del parche: por eso a veces no se parece a él. Las mayúsculas internas están tal como en la oficial (ver PENDING.md, bloque 1).

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Ultra Stink Spray | Chorro Superapestoso | oficial (G-1), 2026-12-29 | en la oficial, *Super Stinky Jet* |
| Cog Crusher | Aplastaengranajes | oficial (G-1), 2026-12-29 |  |
| Cheese Bomb | Bomba de queso | oficial (G-1), 2026-12-29 |  |
| Pepper Breath | Flama bebé | oficial (G-1), 2026-12-29 |  |
| Armored Arrow | Flecha cursor | oficial (G-1), 2026-12-29 | en la oficial, *Pointer Arrow* |
| Horn Blaster | Disparo sagrado | oficial (G-1), 2026-12-29 | en la oficial, *Holy Shot* |
| Seed Blast | Salva de semillas | oficial (G-1), 2026-12-29 |  |
| Boom Bubble | Disparo Aéreo | oficial (G-1), 2026-12-29 | en la oficial, *Air Shot* |
| Demi Darts | Demidardos | oficial (G-1), 2026-12-29 |  |
| Blue Blaster | Fuego Pequeño | oficial (G-1), 2026-12-29 |  |
| Goburi Strike | Golpe de Duende | oficial (G-1), 2026-12-29 | en la oficial, *Goblin Strike* |
| Metal Cannon | Cañón de metal | oficial (G-1), 2026-12-29 |  |
| Vee Headbutt | Cabezazo de Veemon | oficial (G-1), 2026-12-29 | en la oficial, *Veemon Headbutt* |
| Shiny Ring | Anillo Brillante | oficial (G-1), 2026-12-29 |  |
| Super Shocker | Súper trueno | oficial (G-1), 2026-12-29 |  |
| Spiral Twister | Espiral mágico | oficial (G-1), 2026-12-29 |  |
| Burning Fist | Puño ardiente | oficial (G-1), 2026-12-29 |  |
| Spinning Needle | Aguja giratoria | oficial (G-1), 2026-12-29 |  |
| Howling Blaster | Zorro de fuego | oficial (G-1), 2026-12-29 | en la oficial, *Fox Fire* |
| Evil Charm | Encantamiento de muerte | oficial (G-1), 2026-12-29 | en la oficial, *Death Charm* |
| Lightning Paw | Garra eléctrica | oficial (G-1), 2026-12-29 |  |
| Nova Blast | Megallama | oficial (G-1), 2026-12-29 | en la oficial, *Mega Flame* |
| Sunshine Beam | Rayo de sol | oficial (G-1), 2026-12-29 |  |
| Spiral Blow | Soplo Espiral | oficial (G-1), 2026-12-29 |  |
| Nume-Sludge | Nume lodos | oficial (G-1), 2026-12-29 | en la oficial, *Poop Toss*; la oficial, para el mismo nombre japonés de *Party Time* |
| Fist of the Beast King | Golpe del Rey Bestia | oficial (G-1), 2026-12-29 |  |
| Pyro Blaster | Llama extenuante | oficial (G-1), 2026-12-29 | en la oficial, *Exhaust Flame* |
| Hand of Fate | Nudillos celestiales | oficial (G-1), 2026-12-29 | en la oficial, *Heaven's Knuckle* |
| Touch of Evil | Garra Mortal | oficial (G-1), 2026-12-29 | en la oficial, *Death Claw* |
| Frozen Claw | Garra Congelada | oficial (G-1), 2026-12-29 | en la oficial, *Frost Claw* |
| Hyper Smell | Hiperolor | oficial (G-1), 2026-12-29 |  |
| Electro Shocker | Electrochoque | oficial (G-1), 2026-12-29 |  |
| Meteor Wing | Meteoros fugaces | oficial (G-1), 2026-12-29 |  |
| Party Time | Nume lodos | oficial (G-1), 2026-12-29 | en la oficial, *Poop Toss* |
| Ultimate Sacrifice | Vivo o Muerto | oficial (G-1), 2026-12-29 | en la oficial, *Dead or Alive* |
| Hearts Attack | Ataque de corazones | oficial (G-1), 2026-12-29 |  |
| Lila Shower | Ducha de Lila | oficial (G-1), 2026-12-29 |  |
| Winning Knuckle | Puño Vencedor | oficial (G-1), 2026-12-29 |  |
| Grisly Wing | Asalto Nocturno | oficial (G-1), 2026-12-29 | en la oficial, *Night Raid* |
| Spiking Strike | Golpe de Púas | oficial (G-1), 2026-12-29 |  |
| Gate of Destiny | Puerta celestial | oficial (G-1), 2026-12-29 | en la oficial, *Heaven's Gate* |
| Darkness Wave | Oleada de Oscuridad | oficial (G-1), 2026-12-29 |  |
| Lightning Javelin | Jabalina de trueno | oficial (G-1), 2026-12-29 |  |
| Atomic Blaster | Cañones Atómicos | oficial (G-1), 2026-12-29 |  |
| Wolf Claw | Garras de lobo | oficial (G-1), 2026-12-29 |  |
| Celestial Arrow | Flecha Celestial | oficial (G-1), 2026-12-29 |  |
| Dark Side Attack | Ataque de exterminio | oficial (G-1), 2026-12-29 | en la oficial, *Eradication Attack* |
| Giga Blaster | Gigadestructor | oficial (G-1), 2026-12-29 | en la oficial, *Giga Destroyer*; ギガデストロイヤー (`#88` y `#132`) |
| Horn Buster | Cuerno mortal | oficial (G-1), 2026-12-29 |  |
| Wing Blade | Ala sombría | oficial (G-1), 2026-12-29 | en la oficial, *Shadow Wing* |
| Concert Crush | Serenata de amor | oficial (G-1), 2026-12-29 | en la oficial, *Love Serenade* |
| Kahuna Waves | Océano de amor | oficial (G-1), 2026-12-29 | en la oficial, *Ocean Love* |
| Terra Force | Terra Force | oficial (G-1), 2026-12-29 |  |
| Phantom Pain | Dolor Fantasma | oficial (G-1), 2026-12-29 |  |
| Double Impact | Balas de doble impacto | oficial (G-1), 2026-12-29 |  |
| Pandemonium Lost | Pandemonio Perdido | oficial (G-1), 2026-12-29 |  |
| Dark Prominence | Prominencia Oscura | oficial (G-1), 2026-12-29 |  |
| Dark Roar | Gruñido Oscuro | oficial (G-1), 2026-12-29 |  |
| Lion Slash | Cuchillada de león | oficial (G-1), 2026-12-29 |  |
| Thorn Whip | Látigo de Púas | oficial (G-1), 2026-12-29 |  |
| Supreme Cannon | Cañón supremo | oficial (G-1), 2026-12-29 |  |
| Glorious Burst | Estallido glorioso | oficial (G-1), 2026-12-29 |  |
| Full Moon Blaster | Detonador de Luna Llena | oficial (G-1), 2026-12-29 |  |
| Lightning Joust | Justa de Relámpago | oficial (G-1), 2026-12-29 |  |
| Metal Wolf Claw | Aliento gélido | oficial (G-1), 2026-12-29 | en la oficial, *Freezing Breath* |
| Demon's Disaster | Desastre Demoníaco | oficial (G-1), 2026-12-29 | en la oficial, *Demonic Disaster* |
| Terra Destroyer | Terra Force Oscura | oficial (G-1), 2026-12-29 | en la oficial, *Dark Terra Force* |
| Pendragon's Glory | Gloria de Pendragón | oficial (G-1), 2026-12-29 |  |
| Giga Blaster | Gigabláster | oficial (G-1), 2026-12-29 | ギガブラスター (solo `#128`): el parche usa el mismo inglés para dos ataques |
| Starlight Explosion | Explosión de luz estelar | oficial (G-1), 2026-12-29 |  |
| Banana Slip | Cáscara de Plátano | oficial (G-1), 2026-12-29 |  |
| Strike of the Seven Stars | Séptimo cielo | oficial (G-1), 2026-12-29 |  |
| Darkness Zone | Zona de oscuridad | oficial (G-1), 2026-12-29 |  |
| Destruction Grenade | Granada de destrucción | oficial (G-1), 2026-12-29 |  |
| Thunder Blast | Espada espiral | oficial (G-1), 2026-12-29 | en la oficial, *Spiral Sword* |
| Marching Fishes | Pececitos en Marcha | oficial (G-1), 2026-12-29 |  |
| Harpoon Torpedo | Arpón vulcán | oficial (G-1), 2026-12-29 |  |
| Vulcan's Hammer | Martillo vulcán | oficial (G-1), 2026-12-29 |  |
| Arctic Blizzard | Ventisca Ártica | oficial (G-1), 2026-12-29 |  |
| Ice Blast | Flecha de hielo | oficial (G-1), 2026-12-29 |  |
| Poison Ivy | Hiedra venenosa | oficial (G-1), 2026-12-29 |  |
| Needle Spray | Danza de espinas | oficial (G-1), 2026-12-29 |  |
| Mega Burst | Megaexplosión | oficial (G-1), 2026-12-29 |  |
| All Delete | Borrar todo | oficial (G-1), 2026-12-29 |  |
| Sieg Saber | Sable Zeig | oficial (G-1), 2026-12-29 | en la oficial, *Zeig Saber* |
| Flower Cannon | Cañón de flor | oficial (G-1), 2026-12-29 |  |
| Puppy Howling | Aullido de Cachorro | oficial (G-1), 2026-12-29 | en la oficial, *Puppy Howl* |
| Fire Breath | Aliento de Fuego | oficial (G-1), 2026-12-29 | también el ataque básico `keep/finisher_names#1` |
| Nuclear Laser | Láser Nuclear | oficial (G-1), 2026-12-29 |  |
| X-Laser | Láser Vee | oficial (G-1), 2026-12-29 | en la oficial, *Vee Laser* |
| Scissor Arms | Tenazas cortantes | oficial (G-1), 2026-12-29 | en la oficial, *Scissor Claw* |
| Hunting Cannon | Cañón de caza | oficial (G-1), 2026-12-29 |  |
| Nightmare Syndrome | Síndrome de pesadilla | oficial (G-1), 2026-12-29 |  |
| Cherry Bomb | Cerezas bomba | oficial (G-1), 2026-12-29 |  |
| Shining Gold Solar Storm | Tormenta solar dorada | oficial (G-1), 2026-12-29 |  |
| Terror's Cluster | Grupo de Terror | oficial (G-1), 2026-12-29 |  |
| Infinity Cannon | Cañones de infinidad | oficial (G-1), 2026-12-29 | también el accesorio |
| Electric Shock | Choque eléctrico | oficial (G-1), 2026-12-29 |  |
| Grand Cross | Cruz Suprema | oficial (G-1), 2026-12-29 |  |
| Diamond Storm | Tormenta de diamantes | oficial (G-1), 2026-12-29 |  |
| Sticky Net | Red Pegajosa | oficial (G-1), 2026-12-29 |  |
| Branch Drain | Drenado con Ramas | oficial (G-1), 2026-12-29 |  |
| Tyrant Fist | Lluvia de Golpes | oficial (G-1), 2026-12-29 | en la oficial, *Pummel Whack* |
| Power Metal | Metal potente | oficial (G-1), 2026-12-29 |  |
| V-Nova Blast | Megaflama | oficial (G-1), 2026-12-29 |  |
| Chrono Breaker | Rompecrono | oficial (G-1), 2026-12-29 |  |
| Crash Symphony | Sinfonía de choque | oficial (G-1), 2026-12-29 | en la oficial, *Symphony Crusher* |
| Dragon Impulse | Impulso de Dragón | oficial (G-1), 2026-12-29 |  |
| Double Scissor Claw | Tenazas cortantes dobles | oficial (G-1), 2026-12-29 |  |
| Genocide Gear | Engranajes de erradicación | oficial (G-1), 2026-12-29 | en la oficial, *Eradication Gears* |
| Dark Shot | Ave del olvido | oficial (G-1), 2026-12-29 | en la oficial, *Oblivion Bird* |
| Talisman of Light | Talismán de luz | oficial (G-1), 2026-12-29 |  |
| Metal Fireball | Fuego heavy metal | oficial (G-1), 2026-12-29 | en la oficial, *Heavy Metal Fire* |
| Galactic Flare | Meteoro de metal | oficial (G-1), 2026-12-29 | en la oficial, *Metal Meteor* |
| Desperado Blaster | Detonador de Desfile Mortal | oficial (G-1), 2026-12-29 | en la oficial, *Death Parade Blaster* |
| Frozen Fury | Puño de hielo | oficial (G-1), 2026-12-29 | en la oficial, *Fist of Ice* |
| Pit Bomb | Explosión infinita | oficial (G-1), 2026-12-29 |  |
| Smirk Bomb | Bomba risueña | oficial (G-1), 2026-12-29 | en la oficial, *Smiley Bomb* |
| Metal Smirk Bomb | Bomba de Energía | oficial (G-1), 2026-12-29 | en la oficial, *Energy Bomb* |
| Mjoelnir Thunder | Trueno de Mjölnir | oficial (G-1), 2026-12-29 | en la oficial, *Mjölnir Thunder* |
| Ultimate Ouryuken | Ouryuken definitivo | oficial (G-1), 2026-12-29 |  |
| Ray of Victory | El Rayo de la Victoria | oficial (G-1), 2026-12-29 | en la oficial, *The Ray of Victory* |
| Giga Crusher | Gigamuerte | oficial (G-1), 2026-12-29 | en la oficial, *Giga Death* |
| Omega Blade | Espada Omega | oficial (G-1), 2026-12-29 | en la oficial, *Omni Blade*; también el objeto `keep/item_names#345` |
| Eden's Javelin | Jabalina del EDÉN | oficial (G-1), 2026-12-29 |  |
| Hyper Infinity Cannon | Hipercañón infinito | oficial (G-1), 2026-12-29 | también el accesorio |
| Dimension Scissor | Tenazas de Dimensión | oficial (G-1), 2026-12-29 |  |
| Infinity Arrow | Flecha infinita | oficial (G-1), 2026-12-29 |  |
| Amethyst Mandala | Mandala Amatista | oficial (G-1), 2026-12-29 |  |
| Atomic Ray | Rayo atómico | oficial (G-1), 2026-12-29 |  |
| Trump Sword | Cartas del Triunfo | oficial (G-1), 2026-12-29 |  |
| Puppet Pummel | Mazo de marioneta | oficial (G-1), 2026-12-29 |  |
| Smiley Warhead | Cabezazo sonriente | oficial (G-1), 2026-12-29 | en la oficial, *Smile Warhead* |
| Tomahawk Steiner | Aguijón de Hacha de Guerra | oficial (G-1), 2026-12-29 | en la oficial, *Tomahawk Stinger* |
| River of Power | Río poderoso | oficial (G-1), 2026-12-29 |  |
| Divine Atonement | Resarcimiento Divino | oficial (G-1), 2026-12-29 |  |
| Eternal Nightmare | Pesadilla Eterna | oficial (G-1), 2026-12-29 |  |
| Soul Core Attack | Ataque de Núcleo del Alma | oficial (G-1), 2026-12-29 |  |
| Abduction Beam | Rayo de abducción | oficial (G-1), 2026-12-29 | en la oficial sale dentro de una ficha |

### Personajes

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Mirei | Mirei | oficial (G-1), 2026-12-29 |  |
| Mirei Mikagura | Mirei Mikagura | oficial (G-1), 2026-12-29 |  |

### Etiquetas de menú

Textos de menú que coinciden con uno oficial. La tabla empieza por la clave para que `loc.py` no la lea: palabras como *Back* o *No* darían avisos falsos en los diálogos.

| Clave | Inglés | Español | Nota |
|---|---|---|---|
| `keep/system#40` | Name | Nombre | no cabe: ocupa 59 px y entran 43 (ver PENDING.md) |
| `keep/system#54` | Unknown | Sin determinar | no cabe: ocupa 108 px y entran 69 (ver PENDING.md) |
| `keep/system#161` | Location | Ubicación actual |  |
| `keep/system#202` | BGM Volume | Volumen de música |  |
| `keep/system#203` | SE Volume | Volumen de efectos de sonido |  |
| `keep/system#205` | Vertical Camera | Movimiento vertical de la cámara |  |
| `keep/system#206` | Horizontal Camera | Movimiento horizontal de la cámara |  |
| `keep/system#212` | ON | Sí |  |
| `keep/system#213` | OFF | No |  |
| `keep/system#214` | MAX | Máx. |  |
| `keep/system#216` | NORMAL | Normal |  |
| `keep/system#217` | REVERSE | Invertido |  |
| `keep/system#305` | Money | Tu dinero |  |
| `keep/system#306` | Play Time | Tiempo jugado |  |
| `keep/system#501` | PLAYER | Jugador |  |
| `keep/system#502` | LOG | Registro |  |
| `keep/system#503` | SYSTEM | SISTEMA |  |
| `keep/system#801` | Buy | Comprar |  |
| `keep/system#802` | Sell | Vender |  |
| `keep/system#821` | Yes | Sí |  |
| `keep/system#822` | No | No |  |
| `keep/system#1002` | In-Bag: | Tienes |  |
| `keep/system#1210` | Status | Estadísticas |  |
| `keep/system#1212` | Obtained Items | Objetos obtenidos |  |
| `keep/system#1500` | Save | Guardar |  |
| `keep/system#1501` | Load | Cargar |  |
| `keep/system#1502` | Settings | Opciones |  |
| `keep/system#1533` | Return to the Title Screen. | Vuelve a la pantalla del título. |  |
| `keep/system#1602` | POWER | Poder |  |
| `keep/system#1741` | Return | Atrás |  |
| `keep/system#2610` | New Game | Nueva partida |  |
| `keep/system#2611` | Load Game | Continuar |  |
| `keep/system#2800` | Select | Confirmar | no cabe: ocupa 73 px y entran 46 (ver PENDING.md) |
| `keep/system#2801` | Back | Atrás | no cabe: ocupa 39 px y entran 35 (ver PENDING.md) |
| `keep/system#2803` | Sort | Ordenar | no cabe: ocupa 61 px y entran 31 (ver PENDING.md) |
| `keep/system#2808` | Change | Cambio |  |
| `keep/system#2809` | Zoom | Zoom |  |
| `keep/system#2812` | Rotate | Rotar |  |
| `keep/system#2820` | Cancel | Cancelar | no cabe: ocupa 63 px y entran 49 (ver PENDING.md) |
| `keep/system#3011` | Holds | Tienes |  |
| `keep/system#3013` | Sold Number | Cantidad para vender |  |
| `keep/system#3304` | Amount | Tienes |  |
| `keep/system#3311` | ALL | Todo |  |
| `keep/system#3403` | READY | A luchar |  |
| `keep/system#3522` | Attack | Atacar |  |
| `keep/system#3710` | CLEAR | Completado |  |
| `keep/system#3712` | Area | Lugar |  |
| `keep/system#4451` | ＯＫ | Aceptar |  |
| `keep/system#4900` | Sel. | Seleccionar |  |
| `keep/system#5200` | System | Sistema |  |
| `keep/system#7600` | World Map | El mapa del mundo |  |
| `keep/menus#176` | Normal | Normal |  |
| `keep/menus#5011` | Do you want to save your game? | ¿Quieres guardar? |  |
| `keep/menus#5014` | Return to Title Screen | Volver al título |  |
| `keep/menus#10002` | Save? | ¿Quieres guardar? |  |
| `keep/menus#10116` | Hard | Difícil |  |
| `keep/menus#10203` | OK | Aceptar |  |
| `keep/menus#10325` | Disagree. | Rechazar |  |
