#!/usr/bin/env python3
"""Adaptador del juego: del contenedor al formato común del kit, y de vuelta.

    python3 tools/adapter.py export      escribe source.jsonl (inglés) y support.jsonl (japonés)
    python3 tools/adapter.py roundtrip   comprueba que leer y volver a armar da los mismos bytes
    python3 tools/adapter.py import      arma los dos archivos del juego y el parche del programa con
                                         translation/
    python3 tools/adapter.py pseudo      lo mismo, con todo el texto en inglés más largo y con letras
                                         españolas, para ver en el juego qué se corta (fase 1)

Trabaja con ../local/digimon-world-re-digitize-decode/: romfs/ es la copia con el parche en
inglés y jp/romfs/ la japonesa. Nada de eso va en el repo.

Claves: keep/TABLA#ID (las 43 tablas de LanguageKeep) y map/ARCHIVO#BLOQUE.ID (los diálogos).
Un id repetido en la misma tabla lleva ~2, ~3...
"""
import json
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import font  # noqa: E402
import images  # noqa: E402
import layout  # noqa: E402
import program  # noqa: E402
from arcv import Archive  # noqa: E402
from btx import btx_read, btx_write, kcap_read, kcap_write, u32  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LOCAL = ROOT.parent / "local" / "digimon-world-re-digitize-decode"
TITLE_ID = "00040000000AFC00"
BUILD = LOCAL / "build"
KEEP = "Keep/LanguageKeep_jp.res"
# las letras que el juego acepta al escribir un nombre: no se traducen (si falta una, lo rechaza)
NAME_LETTERS = ("keep/menus#10", "keep/menus#11")
MAPS = "map/text/"
TUTORIALS = ("BattleEvent/battleTutorial.bin", "BattleEvent/finisherTutorial.bin")

# las tablas de LanguageKeep, en su orden
TABLES = (
    "item_names", "item_texts", "item_effects", "key_item_names", "key_item_texts",
    "accessory_names", "accessory_texts", "finisher_names", "finisher_texts",
    "skill_names", "skill_texts", "digimon_names", "digivolution_hints",
    "character_names", "npc_names", "system", "personalities", "medal_names", "medal_texts",
    "mail_senders", "mail_subjects", "mail_texts", "menus", "news_titles", "news_texts",
    "glossary_names", "glossary_texts", "library_names", "library_names_2", "library_texts",
    "card_set_names", "card_set_texts", "passwords", "comments", "messages",
    "tournament_titles", "tournament_intros", "tournament_rules", "tournament_defeats",
    "tournament_victories", "battle_openings", "battle_defeats", "battle_victories",
)
RUBY = re.compile(r"<r\d+_[^<>]*>")
CODE = re.compile(r"<[^<>]*>|%[-+0-9.]*[sdifxXu]")


def has_text(s):
    return any(c.isalpha() for c in CODE.sub("", s))


def keep_tables(b):
    return [x for _, x in kcap_read(kcap_read(b)[0][1])]


def split_block(x):
    """(BTX, datos por texto) de un bloque de diálogo: el primer número dice dónde empiezan los datos."""
    z = u32(x, 0)
    return x[4:z], x[z:]


def numbered(btx):
    """[(id para la clave, id, texto)]: un id repetido en la misma tabla lleva ~2, ~3..."""
    seen, out = {}, []
    for k, s in btx_read(btx):
        seen[k] = seen.get(k, 0) + 1
        out.append((str(k) if seen[k] == 1 else f"{k}~{seen[k]}", k, s))
    return out


def rows(archive):
    """(clave, texto, id de hablante) de todo el juego, en su orden."""
    for name, x in zip(TABLES, keep_tables(archive.read(KEEP)), strict=True):
        for k, _, s in numbered(x):
            yield f"keep/{name}#{k}", s, 0
    for path in TUTORIALS:
        for k, _, s in numbered(split_block(archive.read(path))[0]):
            yield f"battle/{Path(path).stem}#{k}", s, 0
    for path in sorted(n for n in archive.index if n.startswith(MAPS)):
        b = archive.read(path)
        if b[:4] != b"KCAP":
            continue
        name = path[len(MAPS):].removesuffix("_text.pack")
        for i, (_, x) in enumerate(kcap_read(b)):
            if not x:
                continue
            btx, rest = split_block(x)
            who = {u32(rest, o): u32(rest, o + 4) for o in range(0, len(rest) - 47, 48)}
            for k, n, s in numbered(btx):
                yield f"map/{name}#{i}.{k}", s, who.get(n, 0)


def unique(items):
    out = {}
    for key, *rest in items:
        if key in out:
            raise ValueError(f"clave repetida: {key}")
        out[key] = rest
    return out


def speaker_names(archive):
    t = dict(zip(TABLES, keep_tables(archive.read(KEEP)), strict=True))
    names = dict(btx_read(t["digimon_names"]))
    names.update(btx_read(t["character_names"]))
    names.update(btx_read(t["npc_names"]))
    return names


def export():
    en_archive, ja_archive = Archive(LOCAL / "romfs"), Archive(LOCAL / "jp" / "romfs")
    en, ja = unique(rows(en_archive)), unique(rows(ja_archive))
    if list(en) != list(ja):
        raise SystemExit("las dos versiones no tienen las mismas claves")
    names = speaker_names(en_archive)
    n = 0
    with open(LOCAL / "source.jsonl", "w", encoding="utf-8") as f, \
            open(LOCAL / "support.jsonl", "w", encoding="utf-8") as g:
        for key, (s, who) in en.items():
            if not has_text(s):
                continue
            row = {"key": key, "en": s}
            # 0 y 1 son «sin dato» y el valor de relleno, no un personaje
            if who > 1 and names.get(who):
                row["speaker"] = names[who]
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            jp = RUBY.sub("", ja[key][0])
            if has_text(jp):
                g.write(json.dumps({"key": key, "ja": jp}, ensure_ascii=False) + "\n")
            n += 1
    print(f"{n:,} textos en {LOCAL / 'source.jsonl'}")


def apply(archive, es):
    """{archivo del juego: bytes} con los textos de es ({clave: texto}); lo que no está queda igual."""
    out, used = {}, set()

    def texts(btx, prefix):
        result = []
        for k, _, s in numbered(btx):
            key = f"{prefix}{k}"
            if key in es:
                used.add(key)
                s = es[key]
            result.append(s)
        return result

    b = archive.read(KEEP)
    inner = kcap_read(b)[0][1]
    blocks = [btx_write(x, texts(x, f"keep/{n}#"), 2) for n, x in zip(TABLES, keep_tables(b), strict=True)]
    out[KEEP] = kcap_write(b, [kcap_write(inner, blocks, 4)], 16)
    for path in TUTORIALS:
        btx, rest = split_block(archive.read(path))
        new = btx_write(btx, texts(btx, f"battle/{Path(path).stem}#"), 4)
        out[path] = struct.pack("<I", len(new) + 4) + new + rest
    for path in sorted(n for n in archive.index if n.startswith(MAPS)):
        b = archive.read(path)
        if b[:4] != b"KCAP":
            continue
        name = path[len(MAPS):].removesuffix("_text.pack")
        blocks = []
        for i, (_, x) in enumerate(kcap_read(b)):
            if x:
                btx, rest = split_block(x)
                new = btx_write(btx, texts(btx, f"map/{name}#{i}."), 4)
                x = struct.pack("<I", len(new) + 4) + new + rest
            blocks.append(x)
        out[path] = kcap_write(b, blocks, 16)
    lost = set(es) - used
    if lost:
        raise SystemExit(f"{len(lost)} claves no existen en el juego, por ejemplo {sorted(lost)[:3]}")
    return out


def roundtrip():
    ok = True
    for label, romfs in (("inglés", LOCAL / "romfs"), ("japonés", LOCAL / "jp" / "romfs")):
        a = Archive(romfs)
        texts = {k: s for k, s, _ in rows(a)}
        new = apply(a, texts)
        bad = [n for n, b in new.items() if b != a.read(n)]
        info, data = a.build(new)
        same = not bad and info == a.info and data == a.data
        ok &= same
        print(f"{label}: {len(texts):,} textos, {len(new)} archivos, "
              + ("idéntico byte por byte" if same else f"DISTINTO en {bad[:5] or 'el contenedor'}"))
    return ok


def translation():
    es = {}
    for p in sorted((ROOT / "translation").rglob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("es"):
                    es[r["key"]] = r["es"]
    return es


def build(es, dest):
    """Los dos archivos del juego con los textos partidos a su caja y las letras españolas."""
    a = Archive(LOCAL / "jp" / "romfs")  # la entrega va sobre la versión japonesa
    es = {k: layout.fit(k, s) for k, s in es.items() if k not in NAME_LETTERS}
    used = "".join(set("".join(es.values())))
    letters = next(s for k, s, _ in rows(a) if k == NAME_LETTERS[0])
    es[NAME_LETTERS[0]] = letters + "".join(c for c in font.SPANISH if c not in letters)
    files = apply(a, es)
    files[font.FILE] = images.add_spanish(font.add_spanish(a.read(font.FILE), used))
    info, data = a.build(files)
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "ARCVINFO.BIN").write_bytes(info)
    (dest / "ARCV0.BIN").write_bytes(data)
    program.write(dest.parent / "exefs" / "code.ips")
    return dest


def pseudo(text):
    """El mismo texto un 15 % más largo y con letras españolas; los códigos no se tocan."""
    swap = str.maketrans("aeiounAEIOUN", "áéíóúñÁÉÍÓÚÑ")
    parts = re.split(f"({CODE.pattern})", text)
    out = "".join(p if i % 2 else p.translate(swap) for i, p in enumerate(parts))
    extra = max(1, round(len(CODE.sub("", text)) * 0.15) - 2)
    end = re.search(r"\s*$", out).start()
    return "¿¡" + out[:end] + " " + ("ñandú " * extra)[:extra].strip() + out[end:]


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) == 2 else ""
    if cmd == "export":
        export()
    elif cmd == "roundtrip":
        sys.exit(0 if roundtrip() else 1)
    elif cmd == "import":
        es = translation()
        print(f"{len(es):,} textos traducidos en {build(es, BUILD / TITLE_ID / 'romfs')}")
    elif cmd == "pseudo":
        es = {}
        for line in open(LOCAL / "source.jsonl", encoding="utf-8"):
            r = json.loads(line)
            if not r["key"].startswith("keep/passwords") and r["key"] not in NAME_LETTERS:
                es[r["key"]] = pseudo(r["en"])
        print(f"{len(es):,} textos de prueba en {build(es, BUILD / 'pseudo' / TITLE_ID / 'romfs')}")
    else:
        sys.exit(__doc__)
