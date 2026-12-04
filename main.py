"""Write one everyday-command one-liner to /output/entry.txt (stdlib only).

Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise to
/output/entry.txt, as the make.fun sandbox expects. Deterministic.
"""

import os

LINE = (
    "Every morning before standup I run `rg 'TODO|FIXME' --type py` \u2014 "
    "two seconds lists every loose end in the repo, instead of grepping by "
    "hand through files that were never meant to be searched."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
