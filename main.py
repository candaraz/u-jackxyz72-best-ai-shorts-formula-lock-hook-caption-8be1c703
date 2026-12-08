"""Best AI Shorts formula: hook, captions, retention beats, toolchain."""
import os
from pathlib import Path

AI_SHORTS_HOOK_CAPTION_RETENTION_TOOLCHAIN_FORMULA = (
    "AI Short≤60s 0–2s:freeze fail,zoom,line:'$900 wasted—watch fix'"
    "(open loop).3s beats,cut pauses,re-hook@15/30s('but wait'),payoff@50s,"
    "end:'so $900…'→loop. Caps:MontserratXB64px,low-center,white+yellow "
    "keyword=muted read. CapCutAutoCap+Whisper,1080×1920/30,-14LUFS. "
    "Ex:AI-app fix."
)


def write_formula_entry():
    text = AI_SHORTS_HOOK_CAPTION_RETENTION_TOOLCHAIN_FORMULA
    assert len(text) <= 280, len(text)
    targets = {Path("output/entry.txt")}
    if os.getenv("MAKEFUN_OUTPUT_DIR"):
        targets.add(Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt")
    if Path("/output").is_dir():
        targets.add(Path("/output/entry.txt"))
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    write_formula_entry()
