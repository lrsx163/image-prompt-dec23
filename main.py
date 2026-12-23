"""Write the two-line entry for One Image Prompt That Always Works.

Line 1 is a reusable image-generation prompt of at most 140 characters:
swap [subject] for a person, animal, object or building and the eye-level
framing, warm dawn light from the left and shallow focus still hold.
Line 2 names the one concrete visual detail the prompt forces.
The whole file stays within the 140-character gate.
"""

import os

ENTRY = (
    "[subject], eye-level, warm dawn light from the left, "
    "one long shadow toward camera, shallow focus, film photo\n"
    "one long shadow toward camera"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
