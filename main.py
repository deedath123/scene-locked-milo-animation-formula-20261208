#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python 3.13 stdlib only, deterministic.
"""

import os

ENTRY = """MILO FORMULA
LOCK (paste in every prompt): Milo, small ginger tabby kitten, round green eyes, cream belly, cobalt-blue scarf, round paper lantern glowing amber. Same design, every scene.
TEMPLATE: [LOCK] + [SCENE] + [CAMERA] + [LIGHT] + [SOUND].
S1 Rainy street, lantern unlit: Milo walks, head down; wide static shot; rain -18dB, sparse piano.
S2 First spark: Milo touches the lantern, a flicker; close-up, push-in; hum rises to -24dB.
S3 Lantern lights, rain turns gold: amber light spreads; low-angle orbit; music swells.
S4 Milo shares the light: lifts lantern to a shivering bird; two-shot, dolly; warm strings, soft narrator.
S5 Finale: street bathed amber, Milo smiles; crane-up wide; full theme, hum 220Hz.
SOUND: rain -18dB always; hum 220Hz -24dB once lit; C major 72 BPM piano + strings; narrator only.
SETTINGS: Runway Gen-4 / Kling 2.1, 1280x720, 24fps, 5s/scene, seed 42, motion 5, from one locked Milo still.
QC: reject any frame where eyes, scarf or lantern drift from the LOCK."""


def main() -> None:
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1..1000 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert encoded.decode("utf-8") == ENTRY, "entry must be valid UTF-8"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
