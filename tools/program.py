"""Ajustes del programa (`.code`) de la versión japonesa para las letras latinas (T-10).

Escribe un parche IPS (`exefs/code.ips`) con valores propios. Cada cambio dice qué
esperaba encontrar: si el programa no es el previsto, no se escribe nada.

Uso: python3 -I tools/program.py [SALIDA]
"""
import struct
import sys
from pathlib import Path

LOCAL = Path(__file__).resolve().parents[2] / "local" / "digimon-world-re-digitize-decode"
BASE = 0x100000
FREE = 0x4A05B8, 0x4A1000  # ceros al final de las instrucciones, sin uso


def f(value):
    return struct.unpack("<I", struct.pack("<f", value))[0]


def jump(at, to, link=True):
    return (0xEB000000 if link else 0xEA000000) | ((to - at - 8) >> 2) & 0xFFFFFF


CHANGES = {}  # dirección: (valor japonés, valor nuevo)


def word(at, old, new):
    assert at not in CHANGES, hex(at)
    CHANGES[at] = old, new


def number(at, old, new):
    word(at, f(old), f(new))


_free = FREE[0]


def cave(at, old, code):
    """Cambia la instrucción `at` por un salto a código propio en el espacio libre."""
    global _free
    word(at, old, jump(at, _free))
    for w in code:
        word(_free, 0, w)
        _free += 4
    assert _free <= FREE[1]


def load(reg, words):
    """vldr sN, [pc + words]: la constante está `words` palabras después."""
    return 0xED9F0A00 | (reg & 1) << 22 | (reg >> 1) << 12 | (words - 2)


RETURN = 0xE12FFF1E  # bx lr

# --- Todas las pantallas -------------------------------------------------------------
# Separación entre letras: el juego junta las japonesas hasta 5 px porque son anchas.
# Con las latinas eso las monta («MAPADEZONA», «VDA»), así que lo negativo pasa a 0.
cave(0x2AFC80, 0xE59400C4, [0xE59400C4,  # ldr r0, [r4, #0xc4]
                            0xE3500000,  # cmp r0, #0
                            0xB3A00000,  # movlt r0, #0
                            RETURN])

# --- Ficha del Digimon ---------------------------------------------------------------
# Columna izquierda: la placa de las etiquetas mide 35 px; se ensancha LEFT y los valores
# se corren lo mismo. Cada pantalla que muestra la ficha tiene su copia de la rutina.
LEFT = 16


def left(half_label, *pairs):
    number(half_label, 19, 19 + LEFT / 2)
    for at, old in pairs:
        number(at, old, old + (LEFT if old > 0 else -LEFT))


def step(at, old):
    word(at, old, old + LEFT)  # mov/add con el número en los bits bajos


for d in (0, 0x3C7384 - 0x24F254):  # Digivice y su copia
    left(0x24F270 + d, (0x24F254 + d, 168), (0x24F258 + d, -168), (0x24F26C + d, 35))
left(0x3B83A4, (0x3B8388, 168), (0x3B838C, -168), (0x3B83A0, 35), (0x3B83AC, 40))
left(0x26895C, (0x268940, 168), (0x268944, -168), (0x268958, 35), (0x268964, 40))
for at, old in ((0x24F654, 40), (0x24F660, 150), (0x24F668, -150), (0x24FB00, 58), (0x24FB14, 41),
                (0x25018C, 40), (0x2501B0, 150), (0x2501B8, -150), (0x2507FC, 135), (0x250808, 74),
                (0x250C38, 86), (0x250C3C, -86), (0x250C64, 61), (0x250C68, 93), (0x250C6C, 104),
                (0x251350, 130),
                (0x3C7784, 40), (0x3C7790, 150), (0x3C7798, -150), (0x3C7C30, 58), (0x3C7C44, 41),
                (0x3C82B4, 40), (0x3C82D8, 150), (0x3C82E0, -150), (0x3C892C, 135), (0x3C893C, 74),
                (0x3C8D4C, 86), (0x3C8D50, -86), (0x3C8D70, 93), (0x3C8D74, 104), (0x3C9394, 61),
                (0x3C9398, 130),
                (0x3B8798, 150), (0x3B87A0, -150), (0x3B87B0, 58), (0x3B87B8, 41), (0x3B9084, 135),
                (0x3B9094, 86), (0x3B9098, -86), (0x3B9344, 74),
                (0x268D84, 150), (0x268D88, -150), (0x268D94, 58), (0x268DA0, 41), (0x269188, 40),
                (0x269198, 106), (0x26919C, -106), (0x269394, 90)):
    number(at, old, old + (LEFT if old > 0 else -LEFT))
for at in (0x24F68C, 0x3C77BC, 0x3B85A8):
    step(at, 0xE3A08028)
step(0x268C3C, 0xE3A00028)
for d in (0, 0x3C8E10 - 0x250D54):
    step(0x250D54 + d, 0xE2800054)
step(0x250E6C, 0xE2800024)
step(0x3C8F24, 0xE2800024)

# Columna derecha (Felicidad, Disciplina, Maldición): sus x se cuentan desde el borde
# derecho. La placa crece RIGHT hacia la izquierda y la etiqueta queda en su centro.
RIGHT = 14
HALF = 23 + RIGHT  # la placa son dos mitades en espejo


def right(row, add, plate, center, back, regs, at, old):
    number(center, -114, -114 - RIGHT / 2)
    number(back, -70, -70 - RIGHT / 2)
    number(back + 4, 70, 70 + RIGHT / 2)
    half = 70 + RIGHT // 2
    word(row, 0xE0651185, 0xE3A01000 | half)  # mov r1, #77
    word(row + 4, 0xE3E00045, 0xE3E00000 | half - 1)  # mvn r0, #76
    word(row + 8, 0xE0811101, 0xE0010591)  # mul r1, r1, r5
    word(add, 0xE0800081, 0xE0800001)  # add r0, r0, r1
    word(plate, 0xE0650185, 0xE3A00000 | HALF)  # mov r0, #37
    word(plate + 4, 0xE0800205, 0xE0000590)  # mul r0, r0, r5
    word(plate + 8, 0xE2400072, 0xE2400072 + RIGHT)
    cave(at, old, [load(regs[0], 4), load(regs[1], 4), old, RETURN, f(HALF), f(-HALF)])


right(0x251A00, 0x251A10, 0x251B1C, 0x251C54, 0x251C48, (22, 25), 0x251AE8, 0xE1A00004)
right(0x3C9A34, 0x3C9A44, 0x3C9B50, 0x3C9C88, 0x3C9C7C, (29, 25), 0x3C99B8, 0xE3A0C000)
right(0x3B99D0, 0x3B99DC, 0x3B9AE8, 0x3B9C24, 0x3B9C18, (31, 26), 0x3B9950, 0xE3A0C000)
right(0x331010, 0x331020, 0x331120, 0x331250, 0x331244, (18, 24), 0x331074, 0xE3A05000)

# --- Otras pantallas -----------------------------------------------------------------
# Fecha del menú: en japonés va «1年 2日»; en español, «Año 1  Día 2».
number(0x4946D8, 50, 26)  # «Año», alineado a la derecha
number(0x4946C0, 38, 30)  # su número
number(0x4949B4, 84, 70)  # «Día»
number(0x4946DC, 72, 74)
for at in (0x494518, 0x4946FC):  # los dos números, alineados a la izquierda
    cave(at, 0xE58571BC, [0xE3A07007, 0xE58571BC, 0xE3A07009, RETURN])

# «FALTA»: sin los 2 px extra entre letras, que la montaban en la barra
word(0x3B3BD0, 0xEDC4DA31, 0xED849A31)
word(0x3C561C, 0xEDC4DA31, 0xED849A31)
number(0x3B3D48, 18, 15)
number(0x3C5794, 18, 15)

# «CÁMARA» en el combate: sin separación extra, y el botón L o R después de la palabra
number(0x41D2B4, 2, 0)
number(0x41CE7C, 47, 63)
number(0x41D2A0, 46, 62)
number(0x41D2A8, 30, 48)
number(0x41D4E0, -30, -48)

# «Ganancia» en los resultados del combate: sin separación extra
number(0x3C1130, 2, 0)

# «Rotar», separado de su icono
number(0x22B508, -96, -100)
number(0x22B510, -75, -70)


def build(code):
    """IPS para `code` (el programa japonés descomprimido)."""
    out = bytearray(b"PATCH")
    for at, (old, new) in sorted(CHANGES.items()):
        o = at - BASE
        found = struct.unpack_from("<I", code, o)[0]
        if found != old:
            raise SystemExit(f"{at:#x}: esperaba {old:#010x} y hay {found:#010x}")
        out += o.to_bytes(3, "big") + b"\0\4" + struct.pack("<I", new)
    return bytes(out + b"EOF")


def write(out):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(build((LOCAL / "code-jp.bin").read_bytes()))
    return out


if __name__ == "__main__":
    out = write(Path(sys.argv[1]) if len(sys.argv) > 1 else LOCAL / "build/00040000000AFC00/exefs/code.ips")
    print(f"{len(CHANGES)} cambios en {out}")
