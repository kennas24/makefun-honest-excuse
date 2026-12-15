"""Print a one-line honest excuse for a late delivery.

The joke lands because the schedule sounds diligent at first:
early effort goes into the visible surface, while the real
difficulty only shows up near the end of the week.
"""

# One sentence, no decoration: the confession is the whole program.
LATE_EXCUSE = (
    "Sorry it's late — I spent Monday polishing the parts you can see "
    "and only met the actual problem on Thursday."
)


def main() -> None:
    """Write the excuse to standard output, exactly once."""
    print(LATE_EXCUSE)


if __name__ == "__main__":
    main()
