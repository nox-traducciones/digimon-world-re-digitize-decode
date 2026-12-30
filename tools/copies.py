#!/usr/bin/env python3
"""Copias que dicen otra cosa en japonés.

El parche en inglés usa a veces las mismas palabras para textos distintos en japonés, y `loc.py save`
copia la traducción a todas las líneas con el mismo inglés. Esto las encuentra y las corrige una por una.

  copies.py list > claves.txt   una clave por cada japonés distinto que recibió una copia, y las
                                etiquetas abreviadas que se copiaron a un lugar con espacio.
                                Se revisan con `loc.py prepare --review --keys claves.txt`.
  copies.py apply LOTE          aplica el edits.jsonl de ese lote solo a sus claves y a las copias con
                                el mismo inglés y el mismo japonés (`loc.py edits` tocaría también la original)

Lo ya revisado queda en tools/copies-ok.txt y no vuelve a salir.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path.home() / ".claude/loc-kit/tools")]
import layout  # noqa: E402
from lockit import batch, corpus  # noqa: E402

OK = Path(__file__).with_name("copies-ok.txt")


def plain(ja):
    """El japonés sin lecturas de kanji, espacios ni puntuación: lo que de verdad cambia el sentido."""
    ja = re.sub(r"<[rR]\d*_[^>]*>", "", ja or "")
    return re.sub(r"[\s!?.,。、…・~〜ー-]", "", unicodedata.normalize("NFKC", ja))


def japanese():
    return {k: plain(ja) for k, ja in corpus.support()[0].items()}


def translated_directly():
    """Las claves que pasaron por un traductor; las demás son copias."""
    out = set()
    for p in batch.batch_dir("x").parent.glob("*/translation.jsonl"):
        if not p.parent.name.startswith("oro-"):
            out |= {json.loads(x)["key"] for x in p.read_text(encoding="utf-8").splitlines() if x.strip()}
    return out


def suspects():
    src, done, ja, direct = corpus.source(), corpus.translations(), japanese(), translated_directly()
    seen = {(src[k]["src"], ja.get(k)) for k in direct if k in src}
    abbreviated = {src[k]["src"]: es for k, es in done.items() if layout.LABELS.match(k) and es.endswith(".")}
    ok = set(OK.read_text(encoding="utf-8").split()) if OK.exists() else set()
    out = []
    for k in src:
        if k not in done or k in direct:
            continue
        what = (src[k]["src"], ja.get(k))
        short = abbreviated.get(src[k]["src"]) == done[k] and not layout.LABELS.match(k)
        if what not in seen or short:
            seen.add(what)
            if k not in ok:
                out.append(k)
    return out


def apply(name):
    d = batch.batch_dir(name)
    approved = {}
    for f in batch.read_jsonl(d / "approved.jsonl"):
        for i in [f["id"], *f.get("tambien", [])]:
            approved[i] = f["key"]
    src, done, ja = corpus.source(), corpus.translations(), japanese()
    changes = {}
    for e in batch.read_jsonl(d / "edits.jsonl"):
        k = e["key"]
        if not e.get("hallazgos") or any(approved.get(i) != k for i in e["hallazgos"]) or done.get(k) != e["old"]:
            print("RECHAZADO", k)
            continue
        for other in src:
            if src[other]["src"] == src[k]["src"] and ja.get(other) == ja.get(k) and done.get(other) == done[k]:
                changes.setdefault(other, e["es"])
        changes[k] = e["es"]
    corpus.save(changes)
    reviewed = [x["key"] for x in json.loads((d / "review-items.json").read_text(encoding="utf-8"))]
    old = OK.read_text(encoding="utf-8").split() if OK.exists() else []
    OK.write_text("\n".join(dict.fromkeys(old + reviewed)) + "\n", encoding="utf-8")
    print(f"{len(changes)} líneas cambiadas; {len(reviewed)} revisadas")


if __name__ == "__main__":
    if sys.argv[1:] == ["list"]:
        print("\n".join(suspects()))
    elif len(sys.argv) == 3 and sys.argv[1] == "apply":
        apply(sys.argv[2])
    else:
        sys.exit(__doc__)
