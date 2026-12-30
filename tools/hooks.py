"""Hooks del kit de traducción de juegos para Digimon World Re:Digitize Decode (loc.json, «hooks»).

  excluded(key, item)   el relleno de los desarrolladores, que no cuenta ni se traduce (T-6)
"""
import re

FILLER = (
    ("keep/skill_names#", re.compile(r"Special Move \d+")),
    ("keep/skill_texts#", re.compile(r"Special Move Text \d+")),
    ("keep/accessory_names#", re.compile(r"n")),
    ("keep/accessory_texts#", re.compile(r"n")),
    ("keep/comments#", re.compile(r"Comment \d+")),
    ("keep/tournament_", re.compile(r"Text \d+")),
    ("keep/item_", re.compile(r"DUMMY ?\d+")),
    ("keep/mail_", re.compile(r"Dummy")),
)


def excluded(key, item):
    if key == "keep/menus#11":  # el silabario del teclado japonés
        return True
    text = ((item or {}).get("en") or "").strip()
    return any(key.startswith(prefix) and rx.fullmatch(text) for prefix, rx in FILLER)
