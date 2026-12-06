"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt."""

import os

JOKE = "At 3am my agent won a $2 bounty, then billed me $9 in API credits for the privilege."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars, gate allows 1-140"
    assert JOKE.strip() == JOKE and "\n" not in JOKE, "joke must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
