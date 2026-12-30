"""The keys explain themselves, in exactly one sentence."""

import os

EXCUSE = (
    "In fairness, after six years in the chipped bowl by the door, we "
    "assumed we were the tenants, so frankly you're lucky we didn't "
    "change the locks while you were visiting."
)


def main() -> None:
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
