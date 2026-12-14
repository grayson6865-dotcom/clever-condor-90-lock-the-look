#!/usr/bin/env python3
"""Lock the Character, Lock the Look (make.fun) — entry program.

Writes the entry formula to /output/entry.txt (and prints it).
The formula is 999 characters, under the 1,000-character gate.
"""

import os

FORMULA = """LOCK THE LOOK: AI animation formula
1) SHEET: original character front/45/side; 6 anchors verbatim in every prompt: face, hair, outfit, 3-color palette, proportions, signature prop. Never regenerate mid-series.
2) SHOT TEMPLATE: [anchors]+one action+camera(size/angle/move)+lighting+style+negatives(no extra limbs, outfit change, text). 1 action per 5-8s clip.
3) CONTINUITY: same seed+ref every shot (LoRA/adapter if supported); chain last frame N to first frame N+1; lock geography by screen % (door 20% left); identical wardrobe/props/background names.
4) SOUND: 1 fixed voice profile/character (age/accent/pace); bake dialogue in for lip-sync, max 8 words/line; ambience bed + SFX on action beats; music -18dB under voices.
5) FINISH: check first/mid/last vs sheet; re-roll only flickering/drifted clips; interpolate to 24fps, upscale last, export 720x1280.
6) TROUBLESHOOT: contact (hug/tickle) grows limbs: redesign shot (wide/back/voice-over), don't reword; re-roll only once trigger removed."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        pass
    print(FORMULA)


if __name__ == "__main__":
    main()
