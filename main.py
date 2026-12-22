"""Mosquito one-liner: time, place in room, bite spot, under 100 chars."""
import os

LINE = (
    "3:07 a.m., behind your left ear by the cracked window: "
    "I bit the one spot both hands miss."
)


# Mock Judge revision: 3:07, cracked window, behind left ear in 90 chars.
def validate(line):
    # Gate: one line, at most 100 characters, all three facts named.
    assert isinstance(line, str)
    assert 1 <= len(line) <= 100
    assert "\n" not in line
    assert line.strip() == line
    assert "3:07" in line
    assert "cracked window" in line
    assert "left ear" in line
    return line


def emit():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    emit()
