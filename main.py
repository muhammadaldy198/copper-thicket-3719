"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself I'll take the stairs for my health, then at 8:03 "
    "I press the lift button with my elbow because both hands are "
    "holding croissants."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
