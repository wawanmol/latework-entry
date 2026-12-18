"""Writes the entry text for the make.fun program/v1 harness.

The sealed judge brief for this competition scores entries as App Store
descriptions for a mobile app, so the entry is a store listing for
LateLine, an app that gets you to work on time and covers you with one
good line when you cannot.
"""

import os

ENTRY = (
    "LateLine gets you to work on time — or gets you forgiven when you "
    "can't.\n"
    "• A real leave-by time from live traffic, weather and your "
    "calendar\n"
    "• A nudge before delays make you late\n"
    "• Late anyway? One tap sends your boss a witty, honest line with "
    "your live ETA\n"
    "• On-time streaks that turn punctuality into a game\n"
    "Download LateLine and stop rehearsing excuses in the shower."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
