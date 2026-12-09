#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one-line comedy about Wi-Fi passwords.

Writes a single joke (1-140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os

JOKE = (
    "The Wi-Fi password is taped under the router, and the only person "
    "who ever found it was the burglar who stole the router."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
