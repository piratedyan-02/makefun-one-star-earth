#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth entry: writes one text to /output/entry.txt (gate: 1-160 UTF-8 chars)."""
import os

TEXT = 'One star. Great views, terrible landlords, and the Wi-Fi drops every time it rains. Would not recommend this planet to a friend.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
