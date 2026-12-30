"""Los dibujos con texto de Keep/GlobalKeepRes.res, en español (T-11).

Se dibujan al armar el juego, con las letras del propio juego sobre la imagen japonesa, y
ocupan lo mismo que el original. En el repo no va ninguna imagen. Necesita Pillow.
"""
import struct
from functools import lru_cache

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import font

RGBA8, LA8, A4 = 0x1001, 0x1101, 0x1202


class Texture:
    """Una imagen GMIO: se lee como RGBA y se vuelve a escribir en su mismo formato."""

    def __init__(self, data, index):
        base = (font.u32(data, 8) + 0x7F) // 0x80 * 0x80
        p = -1
        for _ in range(index + 1):
            p = data.find(b"GMIO", p + 1)
        self.at = base + font.u32(data, p + 12)
        self.format = font.u32(data, p + 24) >> 16
        self.width, self.height = struct.unpack_from("<HH", data, p + 36)
        self.image = Image.new("RGBA", (self.width, self.height))
        px = self.image.load()
        for y in range(self.height):
            for x in range(self.width):
                i = font.texel(x, y, self.width)
                if self.format == RGBA8:
                    a, b, g, r = data[self.at + 4 * i:self.at + 4 * i + 4]
                    px[x, y] = r, g, b, a
                elif self.format == LA8:
                    a, v = data[self.at + 2 * i:self.at + 2 * i + 2]
                    px[x, y] = v, v, v, a
                elif self.format == A4:
                    v = (data[self.at + i // 2] >> 4 * (i & 1) & 15) * 17
                    px[x, y] = 255, 255, 255, v
                else:
                    raise ValueError(f"formato {self.format:#x} sin soporte")

    def write(self, out):
        px = self.image.load()
        for y in range(self.height):
            for x in range(self.width):
                i = font.texel(x, y, self.width)
                r, g, b, a = px[x, y]
                if self.format == RGBA8:
                    out[self.at + 4 * i:self.at + 4 * i + 4] = bytes((a, b, g, r))
                elif self.format == LA8:
                    out[self.at + 2 * i:self.at + 2 * i + 2] = bytes((a, r))
                else:
                    o, v = self.at + i // 2, (a + 8) // 17
                    out[o] = out[o] & (0x0F if i & 1 else 0xF0) | v << 4 * (i & 1)


class Letters:
    """Escribe con una fuente del juego en una máscara de Pillow."""

    def __init__(self, face):
        self.face = face

    @lru_cache(None)
    def glyph(self, ch):
        i = self.face.index(ch)
        if i == font.NONE:
            raise ValueError(f"la fuente no tiene «{ch}»")
        page, x0, y0, x1, y1 = self.face.box(i)
        m = Image.new("L", (x1 - x0, y1 - y0))
        m.putdata([self.face.pixel(page, x, y) * 17 for y in range(y0, y1) for x in range(x0, x1)])
        return m, self.face.glyph(i)

    def write(self, text, height, width, stretch=1.0):
        """La palabra en una máscara recortada: `height` es el alto de una mayúscula; se angosta
        si pasa de `width`."""
        parts, x = [], 0
        for ch in text:
            if ch == " ":
                x += 7
                continue
            m, g = self.glyph(ch)
            parts.append((m, x + g["left"], -g["base"]))
            x += g["advance"]
        top = min(y for _, _, y in parts)
        low = max(y + m.height for m, _, y in parts)
        full = Image.new("L", (x + 8, low - top))
        for m, a, y in parts:
            full.paste(ImageChops.lighter(m, full.crop((a, y - top, a + m.width, y - top + m.height))), (a, y - top))
        box = full.getbbox()
        full = full.crop((box[0], 0, box[2], full.height))
        cap = self.glyph("H")[0].getbbox()
        k = height / (cap[3] - cap[1])
        w = min(width, round(full.width * k * stretch))
        out = full.resize((max(1, w), max(1, round(full.height * k))), Image.LANCZOS)
        return out.crop((0, *out.getbbox()[1:2], out.width, out.getbbox()[3]))


def grow(mask, size=1):
    """La máscara con un borde de `size` píxeles alrededor."""
    m = Image.new("L", (mask.width + 2 * size, mask.height + 2 * size))
    m.paste(mask, (size, size))
    return m.filter(ImageFilter.MaxFilter(2 * size + 1))


def fade(size, colors):
    """Degradado vertical entre dos o más colores."""
    w, h = size
    im = Image.new("RGBA", (1, h))
    for y in range(h):
        t = y / max(1, h - 1) * (len(colors) - 1)
        k = min(int(t), len(colors) - 2)
        im.putpixel((0, y), tuple(round(a + (b - a) * (t - k)) for a, b in zip(colors[k], colors[k + 1])) + (255,))
    return im.resize(size)


def stamp(image, mask, xy, colors, border=None, size=1):
    """Pega la palabra (máscara) con su degradado y, si se pide, un borde."""
    layer = Image.new("RGBA", image.size)
    if border:
        g = grow(mask, size)
        layer.paste(Image.new("RGBA", g.size, border + (255,)), (xy[0] - size, xy[1] - size), g)
    top = Image.new("RGBA", image.size)
    top.paste(fade(mask.size, colors), xy, mask)
    image.alpha_composite(Image.alpha_composite(layer, top))


WHITE, BLACK = (255, 255, 255), (0, 0, 0)

# --- menú del Digivice (121): nueve nombres alineados a la derecha ---
MENU = 121, (("HABILIDADES", "ACCESORIOS", "DIGIRRECUERDOS"), ("DIGIMON", "ENTRENADOR", "CORREO"),
             ("MAPA", "BIBLIOTECA", "SISTEMA"))


def menu(im, title):
    im.paste((0, 0, 0, 0), (0, 0, *im.size))
    for row, names in enumerate(MENU[1]):
        for col, name in enumerate(names):
            m = title.write(name, 9, 74)
            stamp(im, m, ((82, 167, 251)[col] - 1 - m.width, 15 + 21 * row - m.height), (WHITE, WHITE), BLACK)


# --- barra lateral (130): letras de 5 píxeles de alto, porque el nombre mide 32 de ancho ---
SIDEBAR = 130, ("OBJETOS", "ELOGIAR", "REGAÑAR", "DORMIR", "DIGIVICE")
PIXEL = {"A": "### #.# ### #.# #.#", "B": "##. #.# ##. #.# ##.", "C": "### #.. #.. #.. ###",
         "D": "##. #.# #.# #.# ##.", "E": "### #.. ##. #.. ###", "G": "### #.. #.# #.# ###",
         "I": "### .#. .#. .#. ###", "J": "..# ..# ..# #.# ###", "L": "#.. #.. #.. #.. ###",
         "M": "#...# ##.## #.#.# #...# #...#", "O": "### #.# #.# #.# ###", "R": "##. #.# ##. #.# #.#",
         "S": "### #.. ### ..# ###", "T": "### .#. .#. .#. .#.", "V": "#.# #.# #.# #.# .#.",
         "Ñ": ".##. .... #..# ##.# #.## #..# #..#"}


def sidebar(im, _):
    im.paste((255, 255, 255, 0), (0, 21, 32, 64))
    px = im.load()
    for line, name in enumerate(SIDEBAR[1]):
        glyphs = [PIXEL[ch].split() for ch in name]
        x = (32 - sum(len(g[0]) + 1 for g in glyphs) + 1) // 2
        for rows in glyphs:
            for j, row in enumerate(rows):
                for i, c in enumerate(row):
                    if c == "#":
                        px[x + i, (28 if line else 26) + 9 * line - len(rows) + j] = 255, 255, 255, 255
            x += len(rows[0]) + 1


# --- cartel al abrir el Digivice (618): nueve casillas que se mueven por separado. De cada una
# (28 px) el juego muestra solo los 20 del medio: van dos letras por casilla ---
OPENING = 618, " DIGIVICE ACTIVO"


def opening(im, title):
    im.paste((0, 0, 0, 0), (0, 0, *im.size))
    mask = Image.new("L", im.size)
    for i, ch in enumerate(OPENING[1]):
        if ch != " ":
            m = title.write(ch, 12, 9)
            mask.paste(m, (round(14.8 + 28.1 * (i // 2) + (5 if i % 2 else -5) - m.width / 2), 22 - m.height))
    glow = grow(mask, 1).filter(ImageFilter.GaussianBlur(2)).crop((1, 1, 1 + im.width, 1 + im.height))
    im.paste(Image.new("RGBA", im.size, (90, 190, 255, 255)))
    im.putalpha(glow.point(lambda v: min(255, v * 2)))
    stamp(im, mask, (0, 0), (WHITE, WHITE))


# --- carteles del combate (967, 970, 973; los de al lado son la misma imagen) ---
BANNERS = {967: ("ATAQUE ↑", ((90, 215, 240), (30, 90, 255), (20, 20, 255))),
           970: ("DEFENSA ↑", ((255, 245, 60), (255, 200, 20), (235, 90, 10))),
           973: ("¡BUEN APOYO!", ((130, 245, 180), (40, 235, 110), (0, 235, 0)))}


def arrow(height):
    m = Image.new("L", (height * 3, height * 4))
    d, w, h = ImageDraw.Draw(m), height * 3, height * 4
    d.line((w / 2, h, w / 2, h * 0.08), fill=255, width=w // 6)
    d.line((w * 0.08, h * 0.42, w / 2, h * 0.06, w * 0.92, h * 0.42), fill=255, width=w // 6, joint="curve")
    return m.resize((height * 3 // 4, height), Image.LANCZOS)


def banner(im, title, text, colors):
    im.paste((0, 0, 0, 0), (0, 0, *im.size))
    up = text.endswith("↑")
    m = title.write(text.rstrip(" ↑"), 20, 185 if up else 225, 1.1)
    if up:
        a, base = arrow(22), m
        m = Image.new("L", (base.width + 8 + a.width, max(base.height, a.height)))
        m.paste(base, (0, m.height - base.height))
        m.paste(a, (base.width + 8, m.height - a.height))
    lean = round(m.height * 0.3)
    wide = Image.new("L", (m.width + lean, m.height))
    wide.paste(m, (0, 0))
    m = wide.transform(wide.size, Image.AFFINE, (1, 0.3, -lean, 0, 1, 0), Image.BICUBIC)
    stamp(im, m, ((im.width - m.width) // 2, (im.height - m.height) // 2), colors, WHITE)


# --- órdenes del combate (17): 17 iconos con su nombre y tres cartas ---
ORDERS = 17, (("OBJETO", "HUYE", "TÚ DECIDES", "A FONDO"), ("CON CALMA", "ALÉJATE", "RESISTE", "OBJETIVO"),
              ("MOVERSE",) + ("HABILIDAD",) * 3, ("HABILIDAD",) * 4, ("HABILIDAD",))
CARDS = ((0, ("ESPECIAL",)), (80, ("INVOCAR",)), (160, ("ESTRUCTURA", "GOSPEL")))


def orders(im, title):
    draw = ImageDraw.Draw(im)
    for row, names in enumerate(ORDERS[1]):
        for col, name in enumerate(names):
            x, y = 1 + 54 * col, 32 + 51 * row
            # la placa tapa el nombre japonés, que está dibujado sobre el icono
            draw.rounded_rectangle((x, y, x + 47, y + 16), 4, (16, 20, 38, 255), (214, 220, 232, 255))
            m = title.write(name, 9, 42)
            stamp(im, m, (x + 24 - m.width // 2, y + 13 - m.height), (WHITE, WHITE))
    px = im.load()
    for left, words in CARDS:
        x0, x1 = 219 + left, 289 + left
        top, low = (sorted(px[x, y][0] for x in range(x0, x1))[(x1 - x0) // 2] for y in (83, 134))
        for y in range(84, 134):  # se borra el nombre siguiendo el degradado de la carta
            tone = round(top + (low - top) * (y - 83) / 51)
            for x in range(x0, x1):
                px[x, y] = tone, tone, tone, px[x, y][3]
        for i, w in enumerate(words):
            m = title.write(w, 17 if len(words) == 1 else 13, 62)
            stamp(im, m, (x0 + 35 - m.width // 2, (118 if len(words) == 1 else 106 + 19 * i) - m.height), (WHITE, WHITE))


# --- nombres de los lugares en el mapa (81): dos columnas de 81 píxeles ---
PLACES = 81, """Ciudad File|Coliseo
Llanura Ferrocarril|Bosque de Señales
Capital Sumergida|Pantano de Huesos
Alcantarillas|Cueva Fluorescente
Páramo de Grava|Cañón Nocturno
Volcán Bonkeno|Acantilado Nevado
Castillo Binario|Casa de Jijimon
Gimnasio|Almacén
Tienda de objetos|Restaurante
Clínica Ángel|Mansión DoReMiFa
Campo de carne|Transp. Birdra
Digicomercio|Accesorios
Digirrecuerdos|Tienda secreta
Guía de la isla|Teletransporte
Piso 1|Piso 10
Piso 20|Piso 30
Piso 40|Combates
Noticias|Digialmacén
Rey Sukamon|Buscatesoros
Coleccionista|Tienda de cartas
Casa del Adivino|Tiempo rápido
Tiempo lento|Clasificación
Mirador de Cherry|Depósito de Trenes
Whamon|Torre del Reloj
Buque Helado|Montaña Infinita
Zona Oscura|Viajes Parrot
Bar de Master|Elegir piso
Información|Wizardmon"""


def places(im, text):
    im.paste((255, 255, 255, 0), (0, 0, *im.size))
    for row, line in enumerate(PLACES[1].split("\n")):
        for col, name in enumerate(line.split("|")):
            m = text.write(name, 7, 78)
            low = 2 if set(name) & set("gjpqy") else 0
            stamp(im, m, (40 + 81 * col - m.width // 2, 10 + 11 * row + low - m.height), (WHITE, WHITE))


def add_spanish(data):
    """GlobalKeepRes.res (ya con las letras españolas) con los dibujos en español."""
    out = bytearray(data)
    text, _, titles = (Letters(f) for f in font.fonts(data))
    jobs = [(MENU[0], menu, titles), (SIDEBAR[0], sidebar, titles), (OPENING[0], opening, titles),
            (ORDERS[0], orders, titles), (PLACES[0], places, text)]
    for index, draw, letters in jobs:
        t = Texture(data, index)
        draw(t.image, letters)
        t.write(out)
    for index, (words, colors) in BANNERS.items():
        t = Texture(data, index)
        banner(t.image, titles, words, colors)
        t.write(out)
    return bytes(out)
