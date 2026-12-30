# Herramientas

Lo que se programó para este juego: el adaptador del kit y lo propio. Lo que se corre a mano va con su comando.

| Script | Qué hace |
|---|---|
| `adapter.py` | El adaptador: `export` escribe el original y el apoyo en `../local/`, `import` arma los archivos del juego con `translation/`, `pseudo` arma la versión de prueba de la fase 1 y `roundtrip` comprueba la ida y vuelta idéntica |
| `arcv.py` | Lee y arma el contenedor `ARCVINFO.BIN` + `ARCV0.BIN`; `extract` lo descomprime entero |
| `btx.py` | Las estructuras del texto: paquetes `KCAP` y tablas `BTX` |
| `ctr.py` | Extrae los archivos de una imagen de 3DS descifrada (viene de *SMT IV: Apocalypse*) |
| `font.py` | Lee las fuentes del juego y les agrega las letras españolas |
| `images.py` | Redibuja en español los iconos y carteles con texto (necesita Pillow) |
| `program.py` | Los ajustes del programa para las letras latinas; escribe `exefs/code.ips` |
| `layout.py` | La caja de cada tipo de texto: mide en píxeles y parte los renglones |
| `hooks.py` | Lo que este juego le agrega al kit: el relleno que no se traduce, las letras de la fuente y la caja |
