from pathlib import Path

folder = Path(__file__).resolve().parent
for part in ["base", "land", "city", "people", "cars", "check", "finish"]:
    p = folder / (part + ".py")
    if p.exists():
        print("Making", part, flush=True)
        exec(
            compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals(), globals()
        )
