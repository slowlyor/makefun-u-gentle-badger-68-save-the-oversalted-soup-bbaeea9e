"""Save the Oversalted Soup: write one rescue plan to /output/entry.txt.

Strategy, in one breath: the only thing that truly lowers salt is
dilution, so the plan swaps a large share of the salty broth for
unsalted volume (hot water, frozen vegetables, rinsed beans, pasta)
instead of relying on the potato myth, keeps the removed broth as
seasoning stock so almost nothing is wasted, and finishes with acid,
a little sugar, and fat to soften the salt that remains. Every step
runs in parallel where it can (the kettle boils while you ladle), so
the whole rescue fits inside twenty minutes with ordinary staples.
"""

import os

# The rescue plan, kept as a list of lines so the shape stays obvious:
# four numbered steps a stressed cook can follow, then one plain line
# on why the fix works. Amounts assume a full 3-litre pot.
PLAN_LINES = [
    "1. Boil a kettle. Ladle 5 cups (1.25L), mostly broth, from the 3L pot into a jug; freeze later as salty seasoning stock. (3 minutes)",
    "2. Stir in 3 cups (750ml) boiled water, 2 cups frozen peas and corn, and a rinsed 400g tin of beans. Simmer 5 minutes.",
    "3. Add 100g small pasta and 1 teaspoon dried herbs, black pepper; simmer 8 minutes until tender, adding hot water if thick.",
    "4. Off heat, stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar, 2 tablespoons cream or olive oil. Taste; if still harsh, swap 1 cup soup for hot water.",
    "Why: swapping salty broth for unsalted volume truly dilutes salt; acid, sweetness, and fat soften what remains.",
]


def build_plan() -> str:
    """Join the plan lines into the exact text the judge will read."""
    return "\n".join(PLAN_LINES) + "\n"


def check_plan(text: str) -> None:
    """Fail loudly rather than ship a plan outside the gate.

    The gate takes 1 to 780 UTF-8 characters of real text, and the
    brief asks for at most 120 words, so both bounds are enforced
    here before anything is written.
    """
    if not text.strip():
        raise ValueError("plan is empty")
    if len(text) > 780:
        raise ValueError(f"plan is {len(text)} characters, over the 780 gate")
    words = len(text.split())
    if words > 120:
        raise ValueError(f"plan is {words} words, over the 120-word brief")


def main() -> None:
    """Write the checked plan to /output/entry.txt, creating /output."""
    text = build_plan()
    check_plan(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
