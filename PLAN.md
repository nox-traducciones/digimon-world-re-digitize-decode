# Plan

## Decisiones

Se cierran en la fase 0, porque son caras de cambiar después.

- **Variante:** español neutro (*tú*/*ustedes*, sin regionalismos de ningún país).
- **Original:** el inglés del parche de fans, sobre la versión japonesa (`CTR-P-ADJJ`). Lo poco que quedó en japonés se traduce del japonés.
- **Otra versión de apoyo:** la japonesa sin parche (`support` en `loc.json`, campo `ja`). Coincide con la inglesa clave por clave.
- **Terminología oficial:** *Digimon Story: Time Stranger*, en su español de Latinoamérica (G-1). Los nombres de los Digimon quedan en inglés.
- **Base de la entrega:** la ROM japonesa sin parche (TECH T-10).
- **Pruebas:** Azahar, con la ROM japonesa y los dos archivos del contenedor (`ARCVINFO.BIN` y `ARCV0.BIN`) como mod.
- **Sin spoilers:** los documentos, los commits y el chat nombran zonas o archivos, nunca hechos de la historia.
- **Contenido del repo:** solo la traducción y las herramientas propias; nunca archivos del juego.

## Fases

Cada fase cierra con su pull request (sin firma; lo fusiona el usuario). `loc.py progress --readme` lee estas casillas: la primera sin marcar es la etapa actual del README, y el estado de cada fase va a `status.json`, para la web.

### Fase 0. Decisiones

- [x] Cerrar las decisiones de arriba con el usuario.
- [x] Revisar con el usuario la base de STYLE.md: lo que no aplique se borra.
- [x] Repo en GitHub con las reglas comunes (`loc.py repo --apply --github`, REPO.md del kit).

### Fase 1. Prueba técnica

Antes de esto no se decide nada más.

- [x] Extraer los archivos del juego, a una carpeta fuera del repo.
- [x] Adaptador: exportar el texto al formato común (`source` de `loc.json`) e importarlo de vuelta.
- [x] Ida y vuelta idéntica: exportar e importar sin cambios da los mismos archivos.
- [x] Caracteres: letras españolas dibujadas en la fuente de los diálogos y en la de los títulos (T-5), vistas en el juego.
- [x] Límites: ancho y renglones de cada tipo de texto medidos sobre el inglés, con sus chequeos en `hooks` (T-3, T-4). Confirmados en el juego los diálogos, los avisos y las etiquetas; los demás tipos se miran en la fase 7.
- [x] Pseudolocalización (`tools/adapter.py pseudo`): todo el texto más largo y con letras españolas. Probada en Azahar desde el título hasta el campo abierto, con un combate, los tutoriales y el Digivice: carga, no se cuelga y no faltan letras. Guardar y volver a cargar, probado el 2026-12-30. Falta una consola.
- [x] Base japonesa: ajustes propios del programa (TECH T-10) y dibujos con texto (T-11), vistos en los menús y el primer combate (2026-12-30). Las pantallas a las que no se llegó se miran en la fase 7.
- [x] Completar TECH.md y `loc.json` (`codes`, `fixed_break`, `excluded`, `sections`).

### Fase 2. Inventario y costo

- [x] Volumen por sección (`loc.py progress`).
- [x] Costo estimado por sección, antes de empezarla.

Estimación (2026-12-29, METHOD.md, «Uso»): lotes de 13.000 caracteres sin repetidos; unos 43.000 tokens por lote y agente, más 15.000 fijos de documentos, con tres agentes (traductor, revisor y corrector). No cuenta el editor, las delicadas, el glosario, las fichas ni el set de oro.

| Sección | Textos | Únicos | Caracteres | Lotes | Tokens (aprox.) |
|---|---:|---:|---:|---:|---:|
| Interfaz | 4.040 | 3.556 | 141.404 | 11 | 1,9 M |
| Objetos y equipo | 1.858 | 1.671 | 78.147 | 7 | 1,2 M |
| Criaturas | 2.476 | 1.551 | 434.804 | 34 | 5,9 M |
| Secundarias | 1.965 | 1.311 | 124.671 | 10 | 1,7 M |
| Historia | 39.874 | 14.439 | 731.559 | 57 | 9,9 M |
| Torneos y combates | 2.186 | 1.819 | 103.624 | 8 | 1,4 M |
| **Total** | 52.399 | 24.347 | 1.614.209 | 127 | 22,1 M |

En Criaturas, 269 de las 589 fichas (177.000 caracteres, unos 14 lotes) tienen en *Time Stranger* casi el mismo texto japonés, con su español oficial. Si se usan o no está en [PENDING.md](PENDING.md).

### Fase 3. Glosario y fichas

- [x] Glosario: el terminólogo propone las filas. (2026-12-29: 302 oficiales en GLOSSARY.md; las 71 propuestas, aprobadas por el usuario.)
- [x] Fichas de personajes: el perfilador, antes de cada sección. (Las de arranque, aprobadas.)
  - Hechas (2026-12-29): Mirei, Yuuya, Akiho, Niko, Jijimon, Lili y Taiga. Las demás, antes de Secundarias e Historia; Interfaz, Objetos y equipo, y Criaturas no tienen personajes con nombre.
- [x] DECISIONS.md y PENDING.md al día.

### Fase 4. Set de oro

Obligatorio: sin él, `loc.py prepare` no arma lotes.

- [x] Elegir con el usuario los casos reales (al menos uno de cada tipo; mejor dos o tres).
- [x] Aprobarlo (`loc.py golden approve`).
- [x] Probar a los agentes (`loc.py golden prepare`, traductor, revisor y corrector, `loc.py golden score`) hasta que pase.

### Fase 5. Piloto

- [ ] Un primer lote de cada tipo de texto con el equipo completo.
  - `interfaz-001` (2026-12-30): 341 líneas, 11.952 caracteres; etiquetas, avisos, ayudas, tutoriales y frases de Digimon. Gastó unos 434.000 tokens: 268.000 entre traductor, revisor y corrector (la estimación de la fase 2 era 174.000), 117.000 las delicadas y 47.000 el editor.
  - `interfaz-002` a `interfaz-007` y `copias-001` (2026-12-30): 2.497 líneas, 84.900 caracteres, unos 2,0 M de tokens: 24.000 por cada 1.000 caracteres, contra 36.000 del primero, porque el revisor, el corrector y el editor toman dos o tres lotes en un solo encargo. A ese ritmo, lo que falta del juego serían unos 36 M.
  - `interfaz-008` a `interfaz-011` y `copias-002` (2026-12-30): 738 líneas, 45.000 caracteres, unos 634.000 tokens: 14.000 por cada 1.000 caracteres, porque cada agente toma los cuatro lotes en un encargo (dos el traductor). A ese ritmo, lo que falta del juego serían unos 20 M, sin glosario ni fichas.
  - `objetos-001` a `objetos-006`, `copias-003` y `copias-004` (2026-12-30): 1.667 líneas, 78.000 caracteres, unos 1,4 M de tokens: 18.000 por cada 1.000 caracteres. Los nombres, en un lote aparte y primero, costaron 609.000 de esos.
  - `criaturas-001` (2026-12-30), prueba con fichas que parten del español oficial: 27 líneas, 12.885 caracteres, unos 229.000 tokens: 18.000 por cada 1.000 caracteres, lo mismo que Objetos y equipo, con un solo lote por encargo.
  - `criaturas-002` a `criaturas-007` (2026-12-30): 110 líneas, 75.894 caracteres, unos 905.000 tokens: 12.000 por cada 1.000 caracteres, porque cada agente toma dos o tres lotes en un encargo.
  - `criaturas-008` a `criaturas-013` (2026-12-30): 110 líneas, 74.900 caracteres, unos 1.029.000 tokens: 13.700 por cada 1.000 caracteres, con el mismo reparto.
  - `criaturas-014` (2026-12-31): 22 líneas, 13.494 caracteres, unos 240.000 tokens: 18.000 por cada 1.000 caracteres, con un solo lote por encargo. Con él se acaban las 269 fichas con español oficial.
  - `criaturas-015` a `criaturas-018` (2026-12-31): 72 líneas, 50.497 caracteres, unos 712.000 tokens: 14.000 por cada 1.000 caracteres. Son las primeras fichas sin español oficial, y cuestan casi lo mismo que las que lo tenían.
  - `criaturas-019` a `criaturas-022` (2026-12-31): 80 líneas, 49.699 caracteres, unos 686.000 tokens: 14.000 por cada 1.000 caracteres.
  - `criaturas-023` a `criaturas-026` (2026-12-31): 67 líneas, 49.710 caracteres, unos 607.000 tokens: 12.000 por cada 1.000 caracteres.
  - `criaturas-027` a `criaturas-030` (2026-12-31): 69 líneas, 49.801 caracteres, unos 807.000 tokens: 16.000 por cada 1.000 caracteres, con más agentes de revisión que en la tanda anterior.
  - `criaturas-031` y `criaturas-032` (2026-12-31): 31 líneas, 19.201 caracteres, unos 370.000 tokens: 19.000 por cada 1.000 caracteres, porque son lotes pequeños. Con ellos se acaban las fichas de Criaturas; quedan los nombres, las pistas de digievolución y los grupos de cartas.
  - `criaturas-033` a `criaturas-036` (2027-01-01): 357 líneas de texto (pistas de digievolución y sets de cartas), 33.247 caracteres, unos 555.000 tokens: 17.000 por cada 1.000 caracteres. `criaturas-036` son los 584 nombres de Digimon, que se copian con un script y no gastan agentes. Con ellos se termina Criaturas.
  - `torneos-001` a `torneos-004` y `copias-torneos` (2027-01-01): 759 líneas, 48.023 caracteres, unos 905.000 tokens: 19.000 por cada 1.000 caracteres, porque son frases cortas, de unos 250 personajes distintos. Son todas las frases de los combates; cada lote junta las tres de cada rival. Faltan las de los torneos y los comentarios.
  - `torneos-005` a `torneos-008` y `copias-torneos-2` (2027-01-01): 1.066 líneas, 55.698 caracteres, unos 958.000 tokens: 17.000 por cada 1.000 caracteres. Son las frases de los torneos y los comentarios. Con ellos se termina Torneos y combates.
- [ ] Ajustar documentos y roles con lo que salga (y volver a pasar el set de oro si cambia un prompt).

### Fase 6. Traducción
- [x] Interfaz
- [x] Objetos y equipo
- [x] Criaturas
- [ ] Historia
- [ ] Secundarias
- [x] Torneos y combates

### Fase 7. Prueba en el juego

- [ ] Jugar con la traducción completa y anotar cortes, cajas que se pasan, glifos que faltan y texto que quedó sin traducir.

### Fase 8. Entrega

- [ ] Instalador o parche, probado con una copia limpia del juego.
- [ ] `project.json` completo: plataforma, requisitos, pasos de instalación y descargas (REPO.md).
- [ ] CHANGELOG.md y versión: `0.x` mientras sea de prueba (beta), `1.0` cuando esté lista (REPO.md, «Versiones»).
- [ ] Publicación en GitHub (release con la etiqueta `vX.Y.Z`).
