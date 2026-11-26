"""Entry for make.fun bounty "Charm the Commuter: Forecast a City That Isn't".

One line, 124 characters, a forecast for a city that does not exist. The
line is built on the judge brief's recipe — forecast register, invented
city named, commuter smile, concrete detail, economy:

  1. Forecast register: "Port Quill: light rain of ink, 12°C." opens
     like a broadcast forecast — place named first, weather and
     temperature right after, the rhythm of real weather bent, not
     dropped.
  2. Invented city named: Port Quill does not exist, and the name is
     fresh — no -wick ending, no Zembla/Velmora/Umbrella Falls reuse.
  3. Commuter smile: the weather itself is the joke — rain made of ink,
     a small impossible image a bored commuter reads once and smiles at.
  4. Concrete detail: umbrellas that open themselves "out of respect"
     and the 8:15 ferry that "finally waits for someone" — two specific
     commuter details, flipped: the umbrella serves the commuter, and
     the ferry, famously never waiting, waits for once.
  5. Economy: 124 characters of the 140 cap, every word earning its
     place; the twist lands on the last words, "waits for someone".

Delete the ferry line and the forecast is only a weird weather report;
delete the ink rain and it is only a polite bus stop. The smile needs
both: impossible weather, then a city that is kind to its commuters.
124 characters, under the 140 cap.
"""

from pathlib import Path

# Port Quill is invented — a harbour city that exists only in this forecast.
# Bounty cap is 140 characters; this line uses 124, leaving room for the twist.
TEXT = "Port Quill: light rain of ink, 12°C. Umbrellas open themselves out of respect, and the 8:15 ferry finally waits for someone."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=140):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-140 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
