"""La caja de cada tipo de texto (T-3): ancho en píxeles con la fuente del juego y renglones.

Los límites son los del texto en inglés que ya entra en el juego; no son los de la pantalla.
Quien traduce no tiene que cuidar los saltos: fit() vuelve a partir lo que se pasa.
"""
import re
from functools import lru_cache
from pathlib import Path

import font

LOCAL = Path(__file__).resolve().parents[2] / "local" / "digimon-world-re-digitize-decode"
SPACE = 4
# lo que ocupa un nombre que inserta el juego (<n1001>, <x1>): no se sabe cuál, se calcula uno medio
INSERTED = 60

# (comienzo de la clave, ancho, renglones); renglones None: el juego deja bajar o no se midió
BOXES = (
    ("map/", 344, 2),
    ("battle/", 344, 2),
    ("keep/messages#", 336, 3),
    ("keep/mail_texts#", 334, None),
    ("keep/news_texts#", 382, None),
    ("keep/glossary_texts#", 381, None),
    ("keep/library_texts#", 280, None),
    ("keep/card_set_texts#", 383, None),
    ("keep/key_item_texts#", 336, None),
    ("keep/digivolution_hints#", 338, None),
    ("keep/skill_texts#", 320, None),
    ("keep/item_effects#", 255, 3),
    ("keep/tournament_intros#", 414, 3),
    ("keep/tournament_defeats#", 419, 3),
    ("keep/tournament_victories#", 396, 3),
    ("keep/battle_", 351, None),
    ("keep/comments#", 334, None),
)
# nombres de un solo renglón: solo se avisa
NAMES = (
    ("keep/item_names#", 250), ("keep/key_item_names#", 186), ("keep/accessory_names#", 157),
    ("keep/finisher_names#", 142), ("keep/skill_names#", 183), ("keep/digimon_names#", 212),
    ("keep/character_names#", 153), ("keep/npc_names#", 242), ("keep/personalities#", 72),
    ("keep/medal_names#", 180), ("keep/mail_senders#", 142), ("keep/mail_subjects#", 247),
    ("keep/news_titles#", 257), ("keep/glossary_names#", 232), ("keep/library_names", 194),
    ("keep/card_set_names#", 196), ("keep/tournament_titles#", 260), ("keep/tournament_rules#", 161),
)
# avisos y opciones del menú, vistos en el juego: el recuadro central deja unos 515
NOTICE = 500
# etiquetas de la ficha, del mapa y de la barra de botones: no hay lugar libre al lado,
# así que el límite de cada una es lo que ocupa la inglesa
LABELS = re.compile(r"keep/system#(?:[1-6]?\d|271[01]|28\d\d)$|keep/menus#1009[12]$")
# anchos vistos en el juego (Azahar, 2026-12-30), en píxeles de la fuente de los diálogos
MEASURED = {
    27: 85, 48: 90, 161: 80, 200: 141, 201: 165, 202: 165, 203: 165, 204: 190, 205: 190, 206: 190,
    300: 142, 301: 142, 302: 142, 303: 142, 304: 142, 305: 142, 306: 142, 602: 76, 603: 46, 630: 155,
    1213: 90, 1922: 64, 2802: 55, 3510: 135, 3511: 135,
}
# lo que se vio con la fuente chica: opciones, combate y leyenda del mapa, en píxeles de esa fuente
SMALL = {**dict.fromkeys(range(210, 220), 50), 310: 32, 1130: 40, **dict.fromkeys(range(7100, 7108), 44)}
# salto que solo parte un renglón; los de una lista («2x Digihongo») y el que la abre (tras dos puntos) se conservan
SOFT = re.compile(r"(?<![\n:])\n(?!\n|\d+x )")
CODE = re.compile(r"<([a-zA-Z])\d*>|%[-+0-9.]*[sdifxXu]")


@lru_cache(None)
def dialogue_font():
    data = (LOCAL / "jp" / "arcv" / font.FILE).read_bytes()
    return font.fonts(font.add_spanish(data))[0]


@lru_cache(None)
def small_font():
    data = (LOCAL / "jp" / "arcv" / font.FILE).read_bytes()
    return font.fonts(font.add_spanish(data))[1]


def small_width(line):
    """El ancho en la fuente chica, o None si le falta una letra (el juego la borra sin avisar)."""
    f = small_font()
    if any(f.index(c) == font.NONE for c in line if c != " "):
        return None
    return sum(3 if c == " " else f.glyph(f.index(c))["advance"] for c in line)


def menu_number(key):
    n = key.removeprefix("keep/system#")
    return int(n) if n != key and n.isdigit() else None


@lru_cache(None)
def advance(ch):
    """Los píxeles que avanza una letra, o None si la fuente no la tiene."""
    if ch == " ":
        return SPACE
    f = dialogue_font()
    i = f.index(ch)
    return None if i == font.NONE else f.glyph(i)["advance"]


def width(line):
    inserted = sum(m.group(1) in (None, "n", "x") for m in CODE.finditer(line)) * INSERTED
    return inserted + sum(advance(c) or 0 for c in CODE.sub("", line))


def box(key):
    return next(((w, n) for p, w, n in BOXES if key.startswith(p)), None)


def pages(text):
    """El texto partido en sus pausas; cada <p> queda al final de su parte, con el salto que lo sigue."""
    return re.findall(r".*?<p>\n?|.+$", text, re.S)


def wrap(text, limit):
    lines, line = [], ""
    for word in text.split(" "):
        trial = f"{line} {word}" if line else word
        if line and width(trial) > limit:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def fit(key, text):
    """El texto con los renglones partidos al ancho de su caja. Si ya entra, no se toca."""
    b = box(key)
    if not b:
        return text
    limit, rows = b
    out = []
    for page in pages(text):
        tail = re.search(r"(?:<p>)?\n?$", page).group()
        body = page[:len(page) - len(tail)]
        lines = body.split("\n")
        if any(width(x) > limit for x in lines):
            if rows:  # caja chica: se une y se parte de nuevo
                lines = wrap(" ".join(x.strip() for x in lines), limit)
            else:  # texto largo: cada párrafo y cada línea de lista por su lado
                lines = [x for p in re.sub(SOFT, " ", body).split("\n") for x in wrap(p.strip(), limit)]
        out.append("\n".join(lines) + tail)
    return "".join(out)


def label_limit(key, original):
    """El ancho de un texto de menú; None si no se midió (los largos, que bajan o se desplazan)."""
    if not key.startswith(("keep/system#", "keep/menus#")):
        return None
    n = menu_number(key)
    if n in MEASURED:
        return MEASURED[n]
    if n is not None and 5000 <= n < 6600:  # la lista de registros, alineada a la derecha
        return 200
    widest = max(width(x) for x in original.split("\n"))
    if LABELS.match(key):
        return widest
    if widest <= 200 and "\n" not in original and not re.search(r"[.?!]$|<", original):
        return max(70, round(widest * 1.35))  # etiqueta suelta: el recuadro deja algo más que el inglés
    return NOTICE if widest <= NOTICE else None


def problems(key, text, original=""):
    """Los avisos de caja de un texto ya traducido, después de partirlo."""
    out = []
    b = box(key)
    if b:
        limit, rows = b
        for i, page in enumerate(pages(fit(key, text)), 1):
            lines = CODE.sub(lambda m: m.group() if m.group(1) != "p" else "", page).strip("\n").split("\n")
            if rows and len(lines) > rows:
                out.append(f"parte {i}: {len(lines)} renglones y entran {rows}")
            wide = max(width(x) for x in lines)
            if wide > limit:
                out.append(f"parte {i}: una palabra ocupa {wide} px y entran {limit}")
        return out
    small = SMALL.get(menu_number(key))
    if small:
        for x in text.split("\n"):
            wide = small_width(x)
            if wide is None:
                out.append(f"«{x}»: la fuente chica solo tiene mayúsculas, cifras y dos puntos")
            elif wide > small:
                out.append(f"ocupa {wide} px de la fuente chica y entran {small}")
        return out
    limit = label_limit(key, original)
    if limit:
        wide = max(width(x) for x in text.split("\n"))
        if wide > limit:
            out.append(f"ocupa {wide} px y entran {limit}")
        return out
    limit = next((w for p, w in NAMES if key.startswith(p)), None)
    if limit and width(text) > limit:
        out.append(f"ocupa {width(text)} px; el más largo en inglés, {limit}")
    return out
