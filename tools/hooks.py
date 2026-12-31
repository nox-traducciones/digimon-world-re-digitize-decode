"""Hooks del kit de traducción de juegos para Digimon World Re:Digitize Decode (loc.json, «hooks»).

  excluded(key, item)   el relleno de los desarrolladores, que no cuenta ni se traduce (T-6)
  missing_chars(key, es)   los caracteres que no tiene la fuente, con las letras agregadas (T-5)
  check(key, item, es)     la caja: ancho en píxeles y renglones (T-3)
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

FILLER = (
    ("keep/skill_names#", re.compile(r"Special Move \d+")),
    ("keep/skill_texts#", re.compile(r"Special Move Text \d+")),
    ("keep/accessory_names#", re.compile(r"n")),
    ("keep/accessory_texts#", re.compile(r"n")),
    ("keep/comments#", re.compile(r"Comment \d+")),
    ("keep/tournament_", re.compile(r"Text \d+")),
    ("keep/item_", re.compile(r"DUMMY ?\d+")),
    ("keep/mail_", re.compile(r"Dummy")),
    ("keep/library_texts#", re.compile(r"Card \d+")),
)


def excluded(key, item):
    if key in ("keep/menus#10", "keep/menus#11"):  # las letras permitidas en los nombres: no es texto
        return True
    text = ((item or {}).get("en") or "").strip()
    return any(key.startswith(prefix) and rx.fullmatch(text) for prefix, rx in FILLER)


def missing_chars(key, es):
    return sorted({c for c in layout.CODE.sub("", es) if c != "\n" and layout.advance(c) is None})


def check(key, item, es):
    return [("caja", "T-3", detail) for detail in layout.problems(key, es, (item or {}).get("en") or "")]
