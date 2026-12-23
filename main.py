"""Emit the washing machine's one-line excuse."""

from pathlib import Path

EXCUSE = (
    "I ate your left argyle sock because you keep stuffing me with wet "
    "jeans and loose coins; consider it my one unpaid spin-cycle tip."
)


def check_excuse(text: str) -> None:
    # The drum accepts one confession only, and it must fit the lint trap.
    if "\n" in text or "\r" in text:
        raise ValueError("excuse spilled onto a second line")
    if not 1 <= len(text) <= 160:
        raise ValueError("excuse does not fit the 160-character drum")


def main() -> None:
    check_excuse(EXCUSE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
