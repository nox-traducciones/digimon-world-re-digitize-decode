"""Lee las tres fuentes del juego (Keep/GlobalKeepRes.res) y sus páginas de dibujos.

Cada fuente (KPTF/TNFO) tiene una lista de dibujos de 16 bytes y una tabla de letra a dibujo.
Un dibujo: página, 0, margen izquierdo (con signo), alto sobre la línea base, ancho, alto, avance, 0 y u0, u1, v0, v1, donde
0x8000 es el tamaño completo de la página y el origen vertical está abajo. La tabla de letras es
de tipo 2 (un número por letra, desde la primera) o 4 (pares letra y dibujo). Las páginas son
texturas de 4 bits por píxel, en bloques de 8x8 con orden Z y de arriba hacia abajo.
"""
import struct
import unicodedata

FILE = "Keep/GlobalKeepRes.res"
NONE = 0xFFFF


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def texel(x, y, width):
    """La posición de un píxel en la textura, contada en píxeles."""
    z = 0
    for b in range(3):
        z |= ((x >> b) & 1) << (2 * b) | ((y >> b) & 1) << (2 * b + 1)
    return ((y >> 3) * (width >> 3) + (x >> 3)) * 64 + z


class Font:
    def __init__(self, data, start, size, textures):
        self.data = data
        t = start + 0x40
        self.first_at = t + 0x14
        self.first = u32(data, self.first_at)
        table = t + 0x5C
        self.glyphs = table + u32(data, table)
        self.map = table + u32(data, table + 4)
        self.map_count, self.map_kind = u32(data, table + 8), u32(data, table + 12) & 0xFFFF
        self.count = (self.map - self.glyphs) // 16
        self.pages = []  # (posición de la textura, ancho, alto)
        p = data.find(b"GMIO", self.map, start + size)
        while p != -1:
            w, h = struct.unpack_from("<HH", data, p + 20)
            self.pages.append((textures + u32(data, p + 12), w, h))
            p = data.find(b"GMIO", p + 4, start + size)
        self.pairs = {}
        if self.map_kind == 4:
            for i in range(self.map_count):
                c, g = struct.unpack_from("<HH", data, self.map + 4 * i)
                self.pairs[c] = g

    def index(self, ch):
        c = ord(ch)
        if self.map_kind == 4:
            return self.pairs.get(c, NONE)
        if not 0 <= c - self.first < self.map_count:
            return NONE
        return struct.unpack_from("<H", self.data, self.map + 2 * (c - self.first))[0]

    def glyph(self, i):
        page, x, y, base, w, h, advance, _, *uv = struct.unpack_from("<BbbB4B4H", self.data, self.glyphs + 16 * i)
        return {"page": page, "x": x, "left": y, "base": base, "w": w, "h": h, "advance": advance, "uv": uv}

    def box(self, i):
        """(página, izquierda, arriba, derecha, abajo) del dibujo, en píxeles."""
        g = self.glyph(i)
        _, w, h = self.pages[g["page"]]
        u0, u1, v0, v1 = g["uv"]
        return (g["page"], round(u0 * w / 0x8000 - 0.01), h - round(v0 * h / 0x8000 + 0.01),
                round(u1 * w / 0x8000), h - round(v1 * h / 0x8000))

    def pixel(self, page, x, y):
        o, w, _ = self.pages[page]
        p = texel(x, y, w)
        return self.data[o + p // 2] >> (4 * (p & 1)) & 15


def fonts(data):
    textures = (u32(data, 8) + 0x7F) // 0x80 * 0x80
    return [Font(data, *struct.unpack_from("<II", data, 0x20 + 8 * i), textures) for i in range(3)]


# --- letras españolas -------------------------------------------------------------------------

SPANISH = "áéíóúüñÁÉÍÓÚÜÑ¿¡"
# letras de los diálogos con un píxel de sobra a la derecha: sin él entran los renglones en español
TIGHT = "acxyLPTY127"
LATIN = "".join(map(chr, [*range(0x30, 0x3B), *range(0x41, 0x5B), *range(0x61, 0x7B)])) + "!%()+,-./?"

# marcas dibujadas con la escala de grises del juego (0-f)
MARKS = {
    "small": {"\u0301": ("..cf4", ".7f7.", ".d6.."), "\u0308": ("dd..dd", "dd..dd"), "\u0303": ("2cfb44f", "9629fc3")},
    "capital": {"\u0301": ("..9fb", ".7e5."), "\u0308": ("dd..dd", "dd..dd"), "\u0303": ("2cfb44f", "9629fc3")},
    "title": {"\u0301": ("....8fffe", "...4fffe4", "..1effe3.", "..bffd2.."),
              "\u0308": ("eeee..eeee", "ffff..ffff", "ffff..ffff", "eeee..eeee"),
              "\u0303": (".2cfc4..61.", ".dffffabff4", "6ffffffffe.", "5de48ffff5.")},
}


def art(font, ch):
    """(dibujo, filas) de una letra, sin las filas vacías de arriba y abajo."""
    i = font.index(ch)
    page, left, top, right, bottom = font.box(i)
    rows = [[font.pixel(page, x, y) for x in range(left, right)] for y in range(top, bottom)]
    g = font.glyph(i)
    border = 0 if any(rows[0]) else 1  # la fuente de títulos no deja margen
    while not any(rows[0]):
        rows.pop(0)
    while not any(rows[-1]):
        rows.pop()
    return g, rows, border


def compose(font, ch, title):
    """(filas, alto sobre la línea, margen izquierdo, avance) de una letra española."""
    base, mark = (unicodedata.normalize("NFD", ch) + " ")[:2]
    if ch in "¿¡":
        g, rows, _ = art(font, {"¿": "?", "¡": "!"}[ch])
        drop = 6 if title else 3
        return [r[::-1] for r in rows[::-1]], g["base"] - drop, g["left"], g["advance"]
    g, rows, _ = art(font, base)
    height = g["base"]
    if base == "i":  # sin el punto: solo el palo, del alto de las demás minúsculas
        stem = art(font, "u")[0]["base"]
        body = rows[-min(stem - 1, 14 if title else 8):]
        rows = [body[1]] * (stem - len(body)) + body
        height = stem
    if base.isupper():  # se quitan filas repetidas del medio, para que la tilde quepa en el renglón
        for _ in range(3 if title else 1):
            same = [k for k in range(3, len(rows) - 3)
                    if sum(abs(a - b) for a, b in zip(rows[k], rows[k - 1])) == min(
                        sum(abs(a - b) for a, b in zip(rows[j], rows[j - 1])) for j in range(3, len(rows) - 3))]
            rows.pop(same[len(same) // 2])
            height -= 1
    kind = "title" if title else "capital" if base.isupper() else "small"
    m = [[int(c, 16) if c != "." else 0 for c in r] for r in MARKS[kind][mark]]
    # la marca, centrada sobre la parte dibujada de la letra
    cols = [x for x in range(len(rows[0])) if any(r[x] for r in rows)]
    at = round((cols[0] + cols[-1] + 1 - len(m[0])) / 2) + (1 if mark == "\u0301" else 0)
    pad = max(0, (0 if title else 1) - at)
    width = max(len(rows[0]) + pad, at + pad + len(m[0]) + (0 if title else 1))
    out = [[0] * (at + pad) + r + [0] * (width - at - pad - len(r)) for r in m]
    out.append([0] * width)
    out += [[0] * pad + r + [0] * (width - pad - len(r)) for r in rows]
    advance = max(g["advance"], 5) if base == "i" and not title else g["advance"]
    return out, height + len(m) + 1, g["left"] - pad, advance


def free_row(font, page):
    """La primera fila desde la que la página está vacía."""
    _, w, h = font.pages[page]
    y = h
    while y and not any(font.pixel(page, x, y - 1) for x in range(w)):
        y -= 1
    return y + 1


def add_letters(font, out, page, slots, title):
    """Dibuja las letras en la zona libre de la página y las conecta a los dibujos de slots."""
    offset, pw, ph = font.pages[page]
    x, y, line = 1, free_row(font, page) + 1, 0
    for ch, slot in zip(SPANISH, slots, strict=True):
        rows, base, left, advance = compose(font, ch, title)
        # un píxel vacío alrededor: el juego suaviza al dibujar
        border = 0 if title else 1
        if border:
            rows = [[0] * len(rows[0])] + rows + [[0] * len(rows[0])]
        w, h = len(rows[0]), len(rows)
        if x + w + 1 > pw:
            x, y, line = 1, y + line + 2, 0
        if y + h >= ph:
            raise ValueError("no queda lugar en la página de la fuente")
        for j, r in enumerate(rows):
            for i, v in enumerate(r):
                p = texel(x + i, y + j, pw)
                o = offset + p // 2
                out[o] = out[o] & (0x0F if p & 1 else 0xF0) | v << (4 * (p & 1))
        uv = [x * 0x8000 // pw - 1, (x + w) * 0x8000 // pw - 1,
              (ph - y) * 0x8000 // ph - 1, (ph - y - h) * 0x8000 // ph - 1]
        struct.pack_into("<BbbB4B4H", out, font.glyphs + 16 * slot, page, 0, left, base, w, h, advance, 0, *uv)
        x, line = x + w + 2, max(line, h)


# la fuente chica (opciones, leyenda del mapa, combate): solo mayúsculas de un trazo, de 6 filas
SMALL_CAPS = {"Á": ("A", ("...f..", "..f...")), "É": ("E", ("...f.", "..f..")), "Í": ("I", ("..f", ".f.")),
              "Ó": ("O", ("...f.", "..f..")), "Ú": ("U", ("...f.", "..f..")), "Ü": ("U", (".....", ".f.f.")),
              "Ñ": ("N", (".ff.f", "f..f."))}


def add_small_caps(font, out, used):
    """Dibuja Á É Í Ó Ú Ü Ñ en la zona libre de la fuente chica y devuelve su tabla nueva.

    El punto no se puede agregar: el juego no dibuja letras anteriores al 0 en esta fuente.
    """
    offset, pw, ph = font.pages[0]
    x, y = 1, free_row(font, 0) + 1
    spare = [c for c in sorted(font.pairs) if 0x3041 <= c < 0x30A0 and chr(c) not in used][:len(SMALL_CAPS)]
    pairs = {c: g for c, g in font.pairs.items() if c not in spare}
    for ch, old in zip(SMALL_CAPS, spare, strict=True):
        letter, mark = SMALL_CAPS[ch]
        g, body, _ = art(font, letter)
        rows = [[int(c, 16) if c != "." else 0 for c in r] for r in mark]
        rows += [[0] * len(body[0])] + body + [[0] * len(body[0])]
        for j, r in enumerate(rows):
            for i, v in enumerate(r):
                p = texel(x + i, y + j, pw)
                o = offset + p // 2
                out[o] = out[o] & (0x0F if p & 1 else 0xF0) | v << (4 * (p & 1))
        uv = [x * 0x8000 // pw - 1, (x + len(rows[0])) * 0x8000 // pw - 1,
              (ph - y) * 0x8000 // ph - 1, (ph - y - len(rows)) * 0x8000 // ph - 1]
        slot = font.pairs[old]
        struct.pack_into("<BbbB4B4H", out, font.glyphs + 16 * slot, 0, 0, g["left"], len(rows) - 1, g["w"],
                         len(rows), g["advance"], 0, *uv)
        pairs[ord(ch)] = slot
        x += len(rows[0]) + 2
    return pairs


def write_pairs(font, out, pairs):
    for i, (c, g) in enumerate(sorted(pairs.items())):  # la tabla va ordenada por letra
        struct.pack_into("<HH", out, font.map + 4 * i, c, g)


def add_latin(data, keep=""):
    """La fuente japonesa con A-Z, a-z, cifras y signos en la chica y en la de títulos.

    Esas dos solo traen las letras anchas (Ａ), con el mismo avance para todas. Cada letra normal usa
    el dibujo de la ancha, recortado a su trazo, en la entrada de un kana o símbolo que no está en keep.
    """
    out = bytearray(data)
    text, small, titles = fonts(data)
    used = set(keep)
    for ch in TIGHT:
        out[text.glyphs + 16 * text.index(ch) + 6] -= 1
    for f, space, gap, room in ((small, range(0x30A0, 0x30FB), 1, 0), (titles, range(0xA0, 0x3100), 2, 1)):
        letters = [c for c in LATIN if f.index(c) == NONE and f.index(chr(ord(c) + 0xFEE0)) != NONE]
        spare = [c for c in sorted(f.pairs) if c in space and not 0x2200 <= c < 0x2300 and chr(c) not in used]
        pairs = dict(f.pairs)
        for ch, old in zip(letters, spare[:len(letters)], strict=True):
            i = f.index(chr(ord(ch) + 0xFEE0))
            g, (page, left, top, right, bottom) = f.glyph(i), f.box(i)
            ink = [x for x in range(left, right) if any(f.pixel(page, x, y) for y in range(top, bottom))]
            pw = f.pages[page][1]
            uv = [ink[0] * 0x8000 // pw - 1, (ink[-1] + 1) * 0x8000 // pw - 1, *g["uv"][2:]]
            w = ink[-1] + 1 - ink[0]
            slot = pairs.pop(old)
            struct.pack_into("<BbbB4B4H", out, f.glyphs + 16 * slot, page, 0, room, g["base"], w, g["h"],
                             w + gap + room, 0, *uv)
            pairs[ord(ch)] = slot
        write_pairs(f, out, pairs)
        struct.pack_into("<I", out, f.first_at, min(pairs))
    return bytes(out)


def add_spanish(data, keep=""):
    """GlobalKeepRes.res con las letras españolas en sus tres fuentes.

    No cambia ningún tamaño: cada letra ocupa la entrada de un kanji (o de un símbolo) que no
    está en keep, los caracteres que usa el juego.
    """
    data = add_latin(data, keep)
    out = bytearray(data)
    text, small, titles = fonts(data)
    used = set(keep)
    kanji = [c for c in range(0x9FA0, 0x4E00, -1) if text.index(chr(c)) != NONE and chr(c) not in used]
    kanji = kanji[:len(SPANISH)]
    slots = [text.index(chr(c)) for c in kanji]
    add_letters(text, out, 6, slots, False)
    for c in kanji:
        struct.pack_into("<H", out, text.map + 2 * (c - text.first), NONE)
    for ch, slot in zip(SPANISH, slots):
        struct.pack_into("<H", out, text.map + 2 * (ord(ch) - text.first), slot)

    spare = [c for c in sorted(titles.pairs) if 0x2200 <= c < 0x2300 and chr(c) not in used][:len(SPANISH)]
    slots = [titles.pairs[c] for c in spare]
    add_letters(titles, out, 0, slots, True)
    pairs = {c: g for c, g in titles.pairs.items() if c not in spare}
    pairs.update((ord(ch), slot) for ch, slot in zip(SPANISH, slots))
    write_pairs(titles, out, pairs)
    write_pairs(small, out, add_small_caps(small, out, used))
    return bytes(out)
