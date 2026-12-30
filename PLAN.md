# Plan

## Decisiones

Se cierran en la fase 0, porque son caras de cambiar después.

- **Variante:** español neutro (*tú*/*ustedes*, sin regionalismos de ningún país).
- **Original:** el inglés del parche de fans, sobre la versión japonesa (`CTR-P-ADJJ`). Lo poco que quedó en japonés se traduce del japonés.
- **Otra versión de apoyo:** la japonesa sin parche (`support` en `loc.json`, campo `ja`). Coincide con la inglesa clave por clave.
- **Terminología oficial:** *Digimon Story: Time Stranger*, si trae español (por comprobar). Los nombres de los Digimon quedan en inglés.
- **Pruebas:** Azahar, con los dos archivos del contenedor (`ARCVINFO.BIN` y `ARCV0.BIN`) como mod.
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
- [ ] Caracteres: letras españolas dibujadas en la fuente de los diálogos y en la de los títulos (T-5). Falta verlas en el juego.
- [ ] Límites: ancho y renglones de cada tipo de texto medidos sobre el inglés, con sus chequeos en `hooks` (T-3, T-4). Falta confirmarlos en el juego.
- [ ] Pseudolocalización (`tools/adapter.py pseudo`, ya armada; falta probarla): todo el texto más largo y con letras españolas, en el juego, para ver cortes y glifos que faltan.
- [ ] Completar TECH.md y `loc.json` (`codes`, `fixed_break`, `excluded`, `sections`).

### Fase 2. Inventario y costo

- [ ] Volumen por sección (`loc.py progress`).
- [ ] Costo estimado por sección, antes de empezarla.

### Fase 3. Glosario y fichas

- [ ] Glosario: el terminólogo propone las filas.
- [ ] Fichas de personajes: el perfilador, antes de cada sección.
- [ ] DECISIONS.md y PENDING.md al día.

### Fase 4. Set de oro

Obligatorio: sin él, `loc.py prepare` no arma lotes.

- [ ] Elegir con el usuario los casos reales (al menos uno de cada tipo; mejor dos o tres).
- [ ] Aprobarlo (`loc.py golden approve`).
- [ ] Probar a los agentes (`loc.py golden prepare`, traductor, revisor y corrector, `loc.py golden score`) hasta que pase.

### Fase 5. Piloto

- [ ] Un primer lote de cada tipo de texto con el equipo completo.
- [ ] Ajustar documentos y roles con lo que salga (y volver a pasar el set de oro si cambia un prompt).

### Fase 6. Traducción
- [ ] Interfaz
- [ ] Objetos y equipo
- [ ] Criaturas
- [ ] Historia
- [ ] Secundarias
- [ ] Torneos y combates

### Fase 7. Prueba en el juego

- [ ] Jugar con la traducción completa y anotar cortes, cajas que se pasan, glifos que faltan y texto que quedó sin traducir.

### Fase 8. Entrega

- [ ] Instalador o parche, probado con una copia limpia del juego.
- [ ] `project.json` completo: plataforma, requisitos, pasos de instalación y descargas (REPO.md).
- [ ] CHANGELOG.md y versión: `0.x` mientras sea de prueba (beta), `1.0` cuando esté lista (REPO.md, «Versiones»).
- [ ] Publicación en GitHub (release con la etiqueta `vX.Y.Z`).
