#!/usr/bin/env python3
"""Lee y arma el contenedor del juego: ARCVINFO.BIN (índice) y ARCV0.BIN (datos).

    python3 tools/arcv.py extract CARPETA_ROMFS DESTINO

Índice: cabecera de 32 bytes, una entrada de 32 bytes por archivo y, al final, los nombres.
Cada entrada: 0, tamaño guardado, tamaño real, posición del nombre, sector (de 2048 bytes),
posición de una cabecera auxiliar «MARV» (que repite el tamaño), 0, comprimido (zlib) o no.
No hay sumas de control.
"""
import struct
import sys
import zlib
from pathlib import Path

SECTOR = 0x800


class Archive:
    def __init__(self, romfs):
        romfs = Path(romfs)
        self.info = (romfs / "ARCVINFO.BIN").read_bytes()
        self.data = (romfs / "ARCV0.BIN").read_bytes()
        if self.info[:4] != b"VCRA":
            raise ValueError("ARCVINFO.BIN no tiene la cabecera esperada")
        self.count = struct.unpack_from("<I", self.info, 8)[0]
        self.entries, self.index = [], {}
        for k in range(self.count):
            e = list(struct.unpack_from("<8I", self.info, 32 + 32 * k))
            name = self.info[e[3]:self.info.index(b"\0", e[3])].decode()
            if name.startswith("/") or ".." in name.split("/"):
                raise ValueError(f"nombre no válido: {name}")
            self.entries.append(e)
            self.index[name] = k

    def raw(self, k):
        e = self.entries[k]
        return self.data[e[4] * SECTOR:e[4] * SECTOR + e[1]]

    def read(self, name):
        k = self.index[name]
        b = self.raw(k)
        if self.entries[k][7]:
            b = zlib.decompress(b)
        if len(b) != self.entries[k][2]:
            raise ValueError(f"tamaño distinto del índice: {name}")
        return b

    def _resize_header(self, info, name, pos, size):
        """La cabecera auxiliar «MARV» repite el tamaño: solo se cambia en archivos sin texturas."""
        h = struct.unpack_from("<4s7I", self.info, pos)
        old = self.entries[self.index[name]][2]
        if size == old:
            return
        if h[0] != b"MARV" or h[2] != old or h[4] != 0 or h[7] != old + 0x20:
            raise ValueError(f"no se puede cambiar el tamaño de {name}")
        struct.pack_into("<I", info, pos + 8, size)
        struct.pack_into("<I", info, pos + 28, size + 0x20)

    def build(self, changed):
        """(ARCVINFO, ARCV0) con los archivos de changed ({nombre: bytes}). Lo demás queda byte por byte."""
        unknown = set(changed) - set(self.index)
        if unknown:
            raise ValueError(f"no están en el juego: {sorted(unknown)}")
        info = bytearray(self.info)
        out = bytearray()
        names = {k: n for n, k in self.index.items()}
        for k in sorted(range(self.count), key=lambda k: self.entries[k][4]):
            e = list(self.entries[k])
            start = e[4] * SECTOR
            # el sector completo: el relleno de algunos no es cero
            chunk = self.data[start:(start + e[1] + SECTOR - 1) // SECTOR * SECTOR]
            if names[k] in changed and changed[names[k]] != self.read(names[k]):
                b = changed[names[k]]
                stored = zlib.compress(b, 9) if e[7] else b
                e[1], e[2] = len(stored), len(b)
                if e[5]:
                    self._resize_header(info, names[k], e[5], len(b))
                chunk = stored + bytes(-len(stored) % SECTOR)
            e[4] = len(out) // SECTOR
            out += chunk
            struct.pack_into("<8I", info, 32 + 32 * k, *e)
        return bytes(info), bytes(out)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] != "extract":
        sys.exit(__doc__)
    a = Archive(sys.argv[2])
    for n in a.index:
        p = Path(sys.argv[3]) / n
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(a.read(n))
    print(f"{a.count:,} archivos")
