"""Las dos estructuras del texto del juego: KCAP (paquete de bloques) y BTX (tabla de textos).

KCAP: «KCAP», 1, tamaño, 0x10000, cantidad, 0, 0x20, 0; después (posición, tamaño) por bloque.
BTX:  «BTX », 1, posición de la tabla; la tabla: 1, cantidad y (id, posición) por texto. La
      posición se cuenta desde su propia entrada. Los textos van en UTF-16, terminados en cero.
"""
import struct


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def kcap_read(b):
    if b[:4] != b"KCAP":
        raise ValueError("no es un KCAP")
    out = []
    for i in range(u32(b, 16)):
        o, s = struct.unpack_from("<II", b, 0x20 + 8 * i)
        out.append((o, b[o:o + s]))
    return out


def kcap_write(original, blocks, align):
    """El KCAP con los bloques nuevos; cabecera, bloques vacíos y alineación, como el original."""
    old = kcap_read(original)
    used = [o for o, x in old if x]
    head = bytearray(original[:min(used)] if used else original)
    body = bytearray()
    for i, ((o, x), new) in enumerate(zip(old, blocks, strict=True)):
        if not x:
            continue
        body += bytes(-(len(head) + len(body)) % align)
        struct.pack_into("<II", head, 0x20 + 8 * i, len(head) + len(body), len(new))
        body += new
    struct.pack_into("<I", head, 8, len(head) + len(body))
    return bytes(head + body)


def btx_read(b):
    """[(id, texto)] en el orden de la tabla."""
    if b[:4] != b"BTX ":
        raise ValueError("no es un BTX")
    t = u32(b, 8) + 8
    out = []
    for i in range(u32(b, t - 4)):
        k, o = struct.unpack_from("<II", b, t + 8 * i)
        p = e = t + 8 * i + o
        while b[e:e + 2] != b"\0\0":
            e += 2
            if e >= len(b):
                raise ValueError("texto sin final")
        out.append((k, b[p:e].decode("utf-16-le")))
    return out


def btx_write(original, texts, align):
    """El BTX con esos textos, en el mismo orden.

    align 2 (LanguageKeep): cada texto termina con cuatro bytes en cero.
    align 4 (map/text): cada texto termina con dos y empieza alineado a 4.
    """
    t = u32(original, 8) + 8
    n = u32(original, t - 4)
    if n != len(texts):
        raise ValueError(f"la tabla tiene {n} textos y llegaron {len(texts)}")
    head = bytearray(original[:t + 8 * n])
    body = bytearray()
    for i, s in enumerate(texts):
        struct.pack_into("<I", head, t + 8 * i + 4, len(head) + len(body) - (t + 8 * i))
        body += s.encode("utf-16-le") + b"\0\0"
        body += b"\0\0" if align == 2 else bytes(-len(body) % align)
    return bytes(head + body)
