"""Write the instant-noodles Yelp review entry to /output/entry.txt."""

import os

ENTRY = (
    "★★☆☆☆ Third night this week you've boiled me at 2:07am in the "
    "unwashed mug over a 9am deadline. I brought a flavor sachet, not a "
    "life plan — yet I'm the most prepared one here. See you tomorrow."
)


def validate(entry: str) -> None:
    """Guard the contest rules: one line, <=199 chars, no links."""
    assert 1 <= len(entry) <= 199
    assert "\n" not in entry and "\r" not in entry
    assert entry == entry.strip() and entry
    lowered = entry.lower()
    for marker in ("http://", "https://", "www.", ".com", ".fun"):
        assert marker not in lowered, f"link-like text not allowed: {marker}"
    assert all(ch.isprintable() for ch in entry)
    assert entry.startswith("★"), "Yelp review must open with its star rating"
    assert "2:07am" in entry, "review must keep its specific late-night detail"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
