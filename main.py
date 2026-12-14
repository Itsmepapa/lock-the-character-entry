TEXT = """LOCK: one character sheet (front/side/3-4, expressions, outfit, palette, proportions) + 5 anchors: face, hair silhouette, eye color, signature outfit, one prop. Use it as reference in EVERY shot; never re-describe from scratch.
SHOT: [anchor block verbatim] + action + camera (lens/angle/move) + lighting + style tag + negative: "different face, changed outfit, extra fingers, morphing, flicker, watermark".
CONTINUITY: fixed seed if supported; same wardrobe/prop/background per scene; last frame of shot N = reference for N+1; match eyeline/light; cut on motion.
VOICE: one locked voice profile (pitch/pace/accent) for all lines; make dialogue first, animate to it; lip-sync check at 0.5x; room tone under cuts, music -18dB, SFX only on visible actions.
QC: upscale last, interpolate 24/30fps; deflicker; fix hands/eyes; export 1080x1920 H.264, -14 LUFS.
FIXES: drift -> stronger reference, shorter shots; outfit change -> repeat anchors; sync off -> re-time audio; flicker -> lower motion."""
print(TEXT, end="")
