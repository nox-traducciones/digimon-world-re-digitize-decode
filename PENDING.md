# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Por decidir

- [ ] Acentos y formas de hablar de los Digimon (usuario, 2026-12-29: «darle una vuelta después»). El inglés les da acentos marcados: «That's not exactly me cup o' tea», «geko», «Alert mode: ON!». Propuesta: voz propia con vocabulario, ritmo y muletillas, sin imitar acentos de ningún país. Hay que decidirlo antes de las fichas (fase 3) y del set de oro (fase 4).
- [ ] Fichas de criaturas: 269 de 589 (`keep/library_texts`) tienen en *Time Stranger* casi el mismo texto japonés. Propuesta: partir del español oficial, ajustado a esta versión y a STYLE.md, y revisarlo como cualquier lote. La alternativa es traducirlas todas de cero y tomar solo los términos (G-1).
- [ ] Nombres de Digimon que el parche escribe distinto del nombre oficial en inglés (`Goburimon` / `Goblimon`, `Omegamon` / `Omnimon`, `Daemon` / `Creepymon`, `BlackAgumon` / `Agumon (Negro)`). Propuesta: dejar los del parche, que son los que ya se decidieron «en inglés» y varios vienen del japonés.
- [ ] Texto dibujado en imágenes, que el adaptador no exporta: botones del combate y del Digivice (`YOUR CALL`, `ITEMS`, `RUN`, `PRAISE`, `SCOLD`, `SLEEP`, `VIEW`), títulos de pantalla (`DIGIVICE`, `SKILL`, `MAP`, `LIBRARY`, `SYSTEM`) y siglas (`HP`, `MP`, `ATK`, `DEF`, `AGI`). Propuesta: traducirlos después de los textos, si las imágenes se pueden volver a guardar; hasta entonces van en `untranslated` de `project.json`.
- [ ] Parche en inglés: identificar a sus autores para darles crédito en el README y ver si ponen condiciones de uso.
- [ ] Créditos (`camp/EndrollPack.pack` y `map/fie14.res`): propuesta, dejarlos sin traducir. El adaptador no los exporta.

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] Guardar y volver a cargar una partida con la traducción puesta.
- [ ] Dónde se usa la tercera fuente, la chica (T-5): solo tiene kana, cifras y mayúsculas sin tilde.
- [ ] Textos de menú de un solo renglón que ya en inglés pasan de 500 píxeles (`keep/menus#130`, `keep/menus#10302`, `keep/system#7209` y parecidos): ver si el juego los baja, los desplaza o los corta.

## De los lotes
