#!/usr/bin/env python3
"""Write one original fictional Christmas gift tag to /output/entry.txt.

Comic beats, revised final:
1. A plain To/From tag sets up an ordinary holiday gift.
2. The sender is the Christmas leftovers, so the fridge becomes a tiny
   fictional country with its own politics.
3. "Day four" implies a whole unseen history, the elected turkey gives
   that history a ridiculous leader, and the plea for gravy ends on a
   small, urgent, very holiday specific demand.
"""

import os

# Final parts: recipient, impossible sender, and the escalating message.
RECIPIENT = "Mom"
SENDER = "the Christmas leftovers"
MESSAGE = "Day four. Government formed. Turkey elected. Sprouts banned. Send more gravy."

MAX_CHARS = 120


def build_tag(recipient: str, sender: str, message: str) -> str:
    """Assemble the tag and validate the gate rules before writing."""
    tag = f"To: {recipient}. From: {sender}. {message}"
    if not tag.strip():
        raise ValueError("gift tag must not be blank")
    if len(tag) > MAX_CHARS:
        raise ValueError(f"gift tag is {len(tag)} chars, limit is {MAX_CHARS}")
    if "\n" in tag or "\r" in tag:
        raise ValueError("gift tag must be a single line")
    if not tag.startswith("To: ") or ". From: " not in tag:
        raise ValueError("gift tag must keep its To/From format")
    tag.encode("utf-8")  # raises if the text is not encodable
    return tag


def main() -> None:
    tag = build_tag(RECIPIENT, SENDER, MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(tag)


if __name__ == "__main__":
    main()
