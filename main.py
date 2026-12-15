# One Formula, Same Face - make.fun bounty entry
# Writes the formula-v4 text (1 file, 1000 bytes, UTF-8, no trailing newline).
import os

FORMULA = '''LOCK v4 "Nia Vex". ANCHOR (verbatim every prompt): oval face, 63mm eye spacing, almond amber eyes #8A5A2B, straight dark brows, narrow nose, full lower lip, freckles left cheek, widow's peak, silver undercut, skin #E8B89A. STYLE (verbatim): cel-shaded 35mm film-grain; teal #1F6F6B, amber #E8A33D. LIGHT (verbatim): key left 45deg 5200K, rim right #FFD9A0, contrast 1.3:1. TEMPLATE: ANCHOR+STYLE+LIGHT, then one change: POSE{waist-up 3/4} WARDROBE{teal jacket} CAM{50mm eye-level} SCENE{studio}; slots 2-4 words. SCENES=anchor+slots: S1 POSE{looking back} SCENE{rain neon alley}; S2 CAM{wide} SCENE{glass office dawn}; S3 POSE{walking away} SCENE{dunes sunset}, sun yields to key. BUILD: ComfyUI FLUX.1-dev+PuLID 0.85, seed 424242, CFG 3.5, 30 steps, denoise 0.55. QC FAIL=reject: eye shape/brow/hairline/freckles=anchor? key-left rim-right? skin dE<=5? five fingers? palette teal/amber only? grain 35mm? DRIFT: reroll seed, re-feed sheet, denoise 0.4; never edit an edit. NEW FACE: swap ANCHOR only.'''

# Gate self-check: 1-1000 chars, UTF-8, not whitespace-only.
assert 1 <= len(FORMULA) <= 1000, f"formula length {len(FORMULA)} outside 1-1000"
assert FORMULA.strip(), "formula is whitespace-only"

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(FORMULA)  # no trailing newline: the gate counts raw bytes
print(len(FORMULA), "chars written to /output/entry.txt")