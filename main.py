"""Your Fridge's Worst Advice - the one line of terrible advice a smart
fridge gives its owner.

The program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), with no trailing newline. The bounty's gate: entry.txt must be
UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

TEXT = "Put the cake in the freezer and the frozen peas in the fridge \u2014 a burglar will never find the dessert, and neither will you, which is called security."
# Why this line: the fridge gives real (terrible) advice in the imperative,
# then justifies it with its own proud logic - hiding dessert from burglars -
# and the twist lands on the owner too ("neither will you"), which is the
# surprise the judge weighs second. It sounds like the fridge honestly trying
# to help (security!), it is one lean sentence with no explanation of the
# joke, and the angle is fresh: a cake/peas swap and a burglary plan, not a
# worn gag about milk, crumbs, batteries or wifi, and not the sponsor's
# bulging-yogurt example or the chicken/hairdryer lines already entered.


def gate(text):
    """Check the 1-280 character gate: UTF-8, 1-280 chars, not only
    whitespace, no leading or trailing whitespace, a single line."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry is %d chars, gate is 1-280" % len(text))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        raw = f.read()
    read_back = raw.decode("utf-8")
    if read_back != TEXT:
        raise ValueError("read-back differs from TEXT")
    gate(read_back)
    print("wrote %d chars to %s" % (len(TEXT), path))


if __name__ == "__main__":
    main()
