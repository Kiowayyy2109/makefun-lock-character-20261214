"""Write the Lock the Character formula to /output/entry.txt.

Candidates weighed on judge coverage (consistency > sound/lip-sync >
visual quality > reusability/template+troubleshooting):
  A generic prompt tips, no numbers -- thin on every criterion.
  B tool-specific workflow (one app's buttons) -- strong finish,
    weak reusability for creators on other tools.
  C original named hero + numbered defaults (ref sheet, template+
    negative, seed/ref/LoRA/denoise, voice/lip-sync, QC/export,
    fixes) -- chosen: every criterion checkable in <1000 chars.
"""

import os

TEXT = (
    "Nia, 9: round face, amber eyes, black bob+red "
    "clip, teal hoodie, mustard shorts, 3.5-head build.\n"
    "1 REF SHEET front/side/back/3-4+6 faces, neutral light/"
    "plain bg; lock hex palette+outfit/props. LoRA/adapter "
    "15-25 frames, or character-ref 0.7-0.85.\n"
    "2 SHOT '[anchors verbatim]+[action/emotion]+[shot/camera]+"
    "[place/time]+[light]+flat 2D/bold outline' Neg: new face/"
    "hair/outfit, extra fingers, morphing, text. Ref each shot; "
    "fixed seed, denoise 0.35-0.55; 1 change/retake.\n"
    "3 CONTINUITY wardrobe/props/bg locked; storyboard; "
    "last frame=next first; match eyeline/direction; dissolve "
    "8-12f only between scenes.\n"
    "4 SOUND 1 voice profile (age/pitch/accent/pace), same TTS/"
    "clone preset; <=12 words/4s, mark pauses; lip-sync to final "
    "audio, lips shut on m/b/p; ambience -24dB, music -18dB "
    "ducked, SFX on beats.\n"
    "5 QC check face/hands/flicker; deflicker, "
    "12->24fps, upscale 2x last; H.264 1080x1920, -14 LUFS.\n"
    "FIX drift:+ref/LoRA,-denoise; flicker:seed+deflicker; "
    "lips:shorten/re-sync; hands:crop/pose ref."
)


assert 1 <= len(TEXT) <= 1000, len(TEXT)
assert TEXT.strip() and "Neg:" in TEXT and "lip-sync" in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
