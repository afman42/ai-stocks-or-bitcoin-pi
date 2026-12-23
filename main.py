"""make.fun one-line entry: AI stocks or Bitcoin, one line, one year out.

Writes a single sharp English line (<= 180 characters) committing to a side
for the next 12 months to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, standard library only, no network, no randomness, no prints.
"""

import os

# The entry text: one line, at most 180 characters, no hedging.
THE_LINE = (
    "AI stocks beat Bitcoin over the next year: earnings compound and rent "
    "gets collected on every prompt, while BTC just waits for a richer believer."
)


def main() -> None:
    """Assert the line length and write it exactly, with no trailing newline."""
    assert 1 <= len(THE_LINE) <= 180, f"line must be 1..180 chars, got {len(THE_LINE)}"
    assert not any(ch in THE_LINE for ch in "\r\n"), "entry must be a single line"
    assert THE_LINE == THE_LINE.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(THE_LINE)


if __name__ == "__main__":
    main()
