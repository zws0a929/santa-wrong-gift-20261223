#!/usr/bin/env python3
"""Santa's excuse for delivering the wrong gift.

Writes one funny line, in Santa's voice, to /output/entry.txt.
The line has to land fast: a judge compares entries two at a time,
so the excuse needs an unmistakable Santa, a clear wrong-gift
mix-up, and a punchline that arrives before the sentence ends.
"""

import os
import stat

# Candidate excuses, drafted from the classic failure modes of a
# one-night, eight-billion-chimney delivery operation: the reindeer,
# the elves, the wish list, and Santa's own hearing.
CANDIDATES = [
    (
        "Ho ho ho — sorry, kid: the reindeer ate the GPS, the "
        "elves unionized at midnight, and through a chimney, "
        "'a drone' and 'a scone' sound exactly the same."
    ),
    (
        "In my defence, kid, I have one night, eight billion "
        "chimneys, and a workforce that thinks 'a pony' means a "
        "haircut — the mullet was inevitable."
    ),
    (
        "Sorry, kid: your wish list was in cursive, and nobody at "
        "the North Pole has read cursive since 1843 — so you get "
        "socks, and I get to keep my dignity."
    ),
    (
        "Ho ho ho, in my defence the naughty list and the nice list "
        "both said 'socks', and at my age every name looks like "
        "'Dave' after midnight."
    ),
    (
        "Sorry, kid — I deliver to eight billion chimneys in one "
        "night, so you getting your grandma's dentures was only "
        "ever a matter of statistics."
    ),
]

# Words that make a line unmistakably Santa's, and words that pin
# the blame on the delivery operation rather than on the child.
SANTA_MARKERS = ("ho ho ho", "kid", "chimney", "reindeer", "elves",
                 "north pole", "naughty list", "nice list")
BLAME_MARKERS = ("sorry", "in my defence", "unionized", "ate the",
                 "statistics", "inevitable", "cursive")


def score(line):
    """Rank an excuse: Santa voice first, then blame, then brevity.

    A line over the 200-character gate scores nothing at all, and
    a shorter line lands its joke faster, so length is a gentle
    penalty once the voice and the excuse are both present.
    """
    if not 1 <= len(line) <= 200:
        return -1
    lowered = line.lower()
    voice = sum(3 for marker in SANTA_MARKERS if marker in lowered)
    blame = sum(2 for marker in BLAME_MARKERS if marker in lowered)
    # Three stacked mishaps beat one: count the clause separators.
    mishaps = line.count(",") + line.count("—")
    return voice + blame + mishaps - len(line) / 100.0


def best_line():
    """Return the highest-scoring excuse, earliest draft on a tie."""
    return max(CANDIDATES, key=score)


def write_entry(line, output_dir="/output"):
    """Write the line to entry.txt where the grader reads it.

    A fixed filename opened directly (never a temp file, whose
    private permissions would hide it from the grader), then set
    to 0644 so the file is readable whoever mounts the folder.
    The output folder itself is left exactly as found.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR
             | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    line = best_line()
    # The gate wants 1 to 200 characters of real text; refuse to
    # ship anything outside it rather than fail silently.
    assert 1 <= len(line) <= 200 and line.strip()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
