"""Houseplant's One-Line Complaint: write the plant's text to entry.txt."""

import os

# Candidates were scored in judge order: on-subject week-unwatered text,
# biggest laugh, the plant's own voice, the neglect felt in the joke,
# and tight one-breath phrasing. Saturated rival angles (cactus lawyer /
# witness / pity, the plant's will, dust-as-family, crispy-leaf evidence,
# hospice, sourdough-starter guilt) were avoided. The winner keeps the
# wounded dignity of every plant ever sold as "low maintenance" and puts
# that label last, where the punchline belongs.
ENTRY = (
    "Day 7. I don't need much — just water, light, and for you to stop "
    "telling guests I'm 'low maintenance.'"
)


def main() -> None:
    # Gate (exact): UTF-8 text, 1 to 160 characters, not only white
    # space; this entry is 103 characters, one line, no padding.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
