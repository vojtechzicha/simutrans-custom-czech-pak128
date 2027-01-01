#!/usr/bin/env python3
"""OLD STYLE, only for the sheets still made this way; new trains: tools/blendrender (since 2027-01-01).

Regenerate the painted ČD rail sheets that are left (the Eso and Brejlovec
locomotives on TommPa9's drawings) by running the family painters in this folder.

    python tools/railpaint/cd.py                   # every painted ČD family
    python tools/railpaint/cd.py 362 754           # only these family dirs
    python tools/railpaint/cd.py --preview DIR     # also write previews to DIR/<painter>/

Each painter runs in its own process. Writes
vehicle-rail/ceske-drahy/<family>/sprites/<livery>.png; a clean run leaves
`git status` unchanged.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# painter module -> the family dirs it writes
PAINTERS = {
    "cd_eso": ["362", "162", "163", "371"],
    "cd_brejlovec": ["754", "750_7", "750"],
}


def main():
    args = sys.argv[1:]
    prev = None
    if "--preview" in args:
        i = args.index("--preview")
        prev = args[i + 1]
        del args[i:i + 2]
    known = {f for fams in PAINTERS.values() for f in fams}
    unknown = [f for f in args if f not in known]
    if unknown:
        sys.exit(f"unknown family dir(s): {', '.join(unknown)} (painted: {', '.join(sorted(known))})")
    failed = []
    for mod, fams in PAINTERS.items():
        want = [f for f in fams if f in args] if args else fams
        if not want:
            continue
        cmd = [sys.executable, os.path.join(HERE, mod + ".py")]
        if args:
            cmd += want
        if prev:
            d = os.path.join(prev, mod)
            os.makedirs(d, exist_ok=True)
            cmd += ["--preview", d]
        print(f"== {mod}: {' '.join(want)}", flush=True)
        if subprocess.run(cmd).returncode:
            failed.append(mod)
    if failed:
        sys.exit(f"failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()
