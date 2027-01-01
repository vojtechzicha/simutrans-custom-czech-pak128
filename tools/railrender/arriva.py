#!/usr/bin/env python3
"""OLD STYLE, only for the sheets still made this way; new trains: tools/blendrender (since 2027-01-01).

Regenerate the one Arriva vlaky sheet still in the old style, the RegioPanter 650.

    python tools/railrender/arriva.py                 # the 650
    python tools/railrender/arriva.py --preview DIR   # also write 4x previews to DIR

Writes vehicle-rail/arriva/<family>/sprites/<livery>.png. Needs numpy and
Pillow. Change regiopanter_idpk.py and regenerate instead of painting the PNG by
hand.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE))
FAM = os.path.join(REPO, "vehicle-rail", "arriva")

import railkit as R  # noqa: E402


def jobs():
    """family dir -> list of (livery, rows-callable, preview labels)."""
    import regiopanter_idpk
    return {
        "650": [("plzenskykraj", regiopanter_idpk.rows, ["650", "651"])],
    }


def main():
    args = sys.argv[1:]
    prev = None
    if "--preview" in args:
        i = args.index("--preview")
        prev = args[i + 1]
        del args[i:i + 2]
        os.makedirs(prev, exist_ok=True)
    todo = jobs()
    for fam in (args or list(todo)):
        for liv, make, labels in todo[fam]:
            rows = make()
            out = os.path.join(FAM, fam, "sprites", f"{liv}.png")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            R.save_rows(rows, out)
            if prev:
                R.preview(rows, os.path.join(prev, f"{fam}_{liv}.png"), z=4, labels=labels)
            print("wrote", os.path.relpath(out, REPO))


if __name__ == "__main__":
    main()
