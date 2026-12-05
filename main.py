#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline (a single line, 1-200 chars) to
/output/entry.txt, then self-checks the output: UTF-8, one line,
non-blank, within the 1-200 character gate.

Python 3.13, standard library only, no network access.
"""

import hashlib
import pathlib
import sys

HEADLINE = (
    "BITCOIN FALLS BELOW $50,000 ON CRYPTO'S LAST DAY; "
    "FEAR INDEX AT ALL-TIME LOW AS HODLERS INSIST IT'S JUST A DIP"
)

OUTPUT_PATH = pathlib.Path("/output/entry.txt")


def self_check(text: str) -> list[str]:
    """Validate the headline against the competition gate. Returns errors."""
    errors: list[str] = []
    if not text.strip():
        errors.append("headline is blank or only whitespace")
    if text != text.strip():
        errors.append("headline has leading or trailing whitespace")
    if "  " in text:
        errors.append("headline contains consecutive spaces")
    if "\n" in text.rstrip("\n") or "\r" in text:
        errors.append("headline is not a single line")
    if not 1 <= len(text) <= 200:
        errors.append(f"headline is {len(text)} chars, must be 1-200")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover - defensive
        errors.append(f"headline is not encodable as UTF-8: {exc}")
    return errors


def main() -> int:
    errors = self_check(HEADLINE)
    if errors:
        for error in errors:
            print(f"self-check FAILED: {error}", file=sys.stderr)
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(HEADLINE + "\n", encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != HEADLINE + "\n":
        print("self-check FAILED: written file does not match headline",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(OUTPUT_PATH.read_bytes()).hexdigest()
    print(f"headline ({len(HEADLINE)} chars): {HEADLINE}")
    print(f"wrote {OUTPUT_PATH} (sha256 {digest})")
    print("self-check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
