"""Morning lie line: writes the one-sentence entry to entry.txt."""

import os

# Coffee version reads like a slogan; the bedtime promise feels truer.
morning_lie = (
    "When the alarm goes off I tell myself tonight I'll be in bed by ten, "
    "as if the idiot scrolling at 1 a.m. with one eye open were a stranger."
)


def write_entry() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(morning_lie)


if __name__ == "__main__":
    write_entry()
