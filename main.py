"""The keys explain themselves, in exactly one sentence."""

import os

EXCUSE = (
    "In fairness, you left us hanging in your coat pocket by the door for "
    "three winters, so when the latch clicked we assumed we lived here and "
    "you were just visiting."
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
