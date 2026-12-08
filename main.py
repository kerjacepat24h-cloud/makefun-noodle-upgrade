"""Entry for make.fun bounty: One Packet, One Genius Upgrade.

Writes one vivid sentence (<= 180 chars) to /output/entry.txt: the single
real-world upgrade that lifts a packet of instant noodles to a restaurant bowl.
"""
from pathlib import Path

# Dry-pan charring blooms allium and ginger oils the sachet never develops.
# Butter deglaze binds soy into a gloss that coats each strand instead of pooling.
LINE = "Ditch the sachet: char scallions and ginger in a dry pan, deglaze with soy and a knob of butter, then fold through noodles cooked 30 seconds short so the glossy sauce clings."

OUTPUT = Path("/output/entry.txt")
LIMIT = 180


def main() -> str:
    line = LINE.strip()
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, gate wants <= {LIMIT}")
    OUTPUT.write_text(line, encoding="utf-8")
    return line


if __name__ == "__main__":
    print(main())
