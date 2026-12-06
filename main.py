"""Best AI Video Formula for Animation: lock character, sound and quality.

Writes the winning formula (981 chars) to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR`` or ``/output``). Pure stdlib, no network,
fully deterministic: two runs produce byte-identical output.

The formula itself is a compact, repeatable recipe: a verbatim prompt
template, a character lock (sheet + fixed seed 4242 + reference image),
a sound lock (one voice per character, named SFX and music plan), a
quality lock (resolution, one style, motion settings), a named tool chain,
a step-by-step workflow, and the formula applied scene by scene to the
example story "Milo the Orange Cat and the Rain Lantern", ending with
how consistency carries from one scene to the next.
"""

import os
import stat

ENTRY = """PROMPT TEMPLATE (use verbatim, fill [ ] only):
"[CHAR] [ACTION] in [SETTING], [LIGHT], Pixar-style 3D, 9:16, 24fps, soft warm light, seed 4242, ref image ON."
CHAR LOCK: sheet: Milo, small orange tabby, big green eyes, blue knitted scarf. Same sheet + seed 4242 + ref frame every scene; never rewrite it.
SOUND LOCK: Milo voice WarmKitten-01 (ElevenLabs) every line; soft rain -18dB; piano 60bpm C major, in S2, swells S3; meow same voice.
QUALITY LOCK: 1080x1920, 24fps, Pixar-style 3D, motion 0.4, slow push-in only.
TOOLS: Midjourney (ref) / Runway Gen-4 (video) / ElevenLabs (voice) / CapCut (mix).
FLOW: sheet > ref frame > S1 > S2 > S3 > sound mix > QC vs ref, re-render drift.
S1: Milo walks alone, gentle rain, lantern unlit. S2: lantern glows warm gold, rain turns to sparkles. S3: Milo shares light with friends under one big umbrella.
CARRY-OVER: last frame of a scene is the first frame + ref of the next; seed, voice, style, palette stay; only action and light change."""


def validate_entry(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
