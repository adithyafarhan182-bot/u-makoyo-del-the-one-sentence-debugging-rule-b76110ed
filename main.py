"""Write the one-sentence debugging rule entry.

The trap this rule targets is the vacuous green test: a test written
after (or beside) a fix that passes whether or not the bug is fixed,
so a developer or coding agent ships a fix that was never verified.
"""

import os

RULE = (
    "Never trust a green test you haven't seen go red: revert only "
    "the fix, confirm it fails for the original bug, then restore "
    "it—otherwise the test may never have caught anything."
)


def main() -> None:
    assert 1 <= len(RULE) <= 200, len(RULE)
    assert RULE.strip()
    # One sentence: a single full stop, and it closes the rule.
    assert RULE.count(".") == 1 and RULE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
