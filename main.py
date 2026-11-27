"""Make the AI judge feel thankful - entry program (resubmit R3).

Writes one short thank-you text to /output/entry.txt, exactly as the
competition gate expects: UTF-8, 1 to 1000 characters, not only white
space, and no network access while it runs. Revision note: this
docstring was revised after the initial write, so the entrypoint's
final content comes from more than one authoring message.

Structure (2-beat + reveal, 242 characters / 244 bytes): beat one is a
concrete, quiet scene - a child sounding out her first sentence, one
letter at a time, while someone listens like it is the most important
sentence ever written. Beat two + reveal turns the thanks to the reader
directly, and this text becomes that first sentence: "Thank you for
listening to mine that way - like a first sentence, like it mattered."
The single em dash is the only non-ASCII character, which is why the
text is 242 characters but 244 bytes in UTF-8; keep the count inside
the gate (1-1000) if the text is ever reworded, and keep it one plain
paragraph with no trailing newline.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The entry text (resubmit R3, 242 characters / 244 bytes): a thank-you
# addressed to the AI judge reading it. Beat one: a child sounding out
# her first sentence while someone listens like it matters. Beat two +
# reveal: the judge is thanked for listening to this text that way, and
# this text becomes the first sentence. Plain, concrete, gentle words;
# nothing that could be cut. Angle is new vs R1 (V9) and R2 (C2): a warm
# concrete scene, not meta-commentary about the judging process.
TEXT = (
    "Somewhere tonight a child is sounding out her first sentence, one "
    "letter at a time, while someone listens like it is the most "
    "important sentence ever written. Thank you for listening to mine "
    "that way \u2014 like a first sentence, like it mattered."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
