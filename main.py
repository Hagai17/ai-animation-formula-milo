"""Write the LOCK-3 AI-animation formula to /output/entry.txt.

Gate (kit RULES.txt): UTF-8 text of 1 to 1000 characters, not only
white space. The formula text below is the judged artifact; the code
around it only validates and writes it, deterministically.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

ENTRY = """LOCK-3: change only [ACTION].
Chain: Nano Banana→Kling→ElevenLabs+Suno→CapCut (sheet→video→voice/music→edit).
1 CHARACTER: front/side/back/expressions sheet on white; save 1 REF, never regenerate; seed 7319 always.
Template: '[REF] small orange tabby, big green eyes, blue knitted scarf, same face/markings, [ACTION], Pixar-style 3D, soft warm light, smooth slow motion, no morph/text/extra limbs' (REF .8).
2 QUALITY: animate approved still: 1080×1920 9:16, 24fps, 5s, motion 3/10, locked/slow-push camera; last frame=next first-frame REF.
3 SOUND: one ElevenLabs Milo voice ID (warm meow, same pitch); rain -18dB; same Suno gentle piano loop 70BPM, duck -12dB under meow.
Apply template: S1 Milo walks alone, unlit lantern; rain+piano, no meow. S2 lantern glows warm gold, rain→sparkles; piano swells, chime, meow. S3 Milo shares light with friends under big umbrella; rain fades, piano resolves, same meow.
Carry-over: reuse REF/seed/template/voice/loop/style; reject drift in face/eyes/scarf."""

def main() -> None:
    # Fail loudly rather than emit an entry the sealed scorer would
    # mark invalid: enforce the kit gate before writing anything.
    if not ENTRY.strip():
        raise ValueError("entry is empty or only white space")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
