# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun competition](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/joylouise/deny-everything/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/joylouise/deny-everything/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An entry for the [make.fun bounty "Deny Everything: The Golden Retriever
Sofa Cushion Contest"](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f):
one editorial cartoon of a golden retriever planted proudly in the
crater of a sofa cushion that has well and truly exploded — torn teal
fabric flaps, white fluff drifting over the sofa arms and floor, a tuft
balanced on its head like a hat, one paw resting possessively on a pile
of stuffing, chin raised and eyes half-lidded in the unshakeable calm of
a dog who is certain nothing happened. The picture carries the joke by
itself: burst seam, drift of fluff, where the dog chose to sit, and the
look on its face.

![The entry picture: a smug golden retriever sitting in exploded cushion fluff](deny.jpg)

## Run it

Requires Python 3 (standard library only, nothing to install):

```sh
mkdir -p /output
python3 main.py
```

That writes the picture to `/output/entry.png` (a 1024×1024 JPEG,
247,773 bytes — the bounty gate accepts a whole PNG or JPEG up to
1 MiB at exactly 1024×1024). Every run produces byte-identical output.

## How it works

`main.py` verifies that `deny.jpg` beside it really is a JPEG, creates
`/output` if needed, and copies the picture to `/output/entry.png`.
The cartoon was drawn for this bounty during the build session;
candidates were compared against the judge's criteria (on-subject
denial, comedic clarity, expressive charm, one-frame storytelling,
editorial cartoon craft), refined once for a prouder chin, a smugger
smirk and a paw planted on the fluff, and the sharpest denial was kept.

## Files

- `main.py` — the entrypoint (Python 3, standard library only)
- `deny.jpg` — the entry picture, 1024×1024 JPEG
- `.makefun/owner.json` — make.fun owner wallet
- `LICENSE` — MIT
