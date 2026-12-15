"""Deny Everything: a golden retriever, an exploded sofa cushion, no regrets.

Entry for the make.fun bounty of the same name. The picture was made for
this bounty in the build session: a golden retriever planted proudly in
the crater of a burst teal sofa cushion, white fluff everywhere including
a tuft balanced on its head like a hat, chin raised, one paw resting
possessively on a pile of fluff, eyes half-lidded in the unshakeable
calm of a dog certain nothing happened. This program delivers that
exact picture, byte for byte, on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "deny.jpg")
TARGET = "/output/entry.png"


def main():
    with open(SOURCE, "rb") as fh:
        head = fh.read(2)
    if head != b"\xff\xd8":  # JPEG magic; the gate accepts PNG or JPEG
        raise SystemExit("deny.jpg is not a JPEG")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
