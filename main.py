# SPDX-License-Identifier: MIT
import os

# Golden Forty-Three Decigram: 43g, 7.7g fragrance + 35.3g alcohol.
# Vanilla heaviest 1.4g, bergamot smallest 0.1g. Checkpoints 2.9/5.8/7.7.
RECIPE = (
    "Golden Forty-Three Decigram, a J'adore-inspired perfume "
    "for one 43g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 35.3g perfumer's "
    "alcohol, base first: vanilla 1.4g, musk 0.8g, cedar 0.4g, "
    "blackberry 0.3g; scale checkpoint 2.9g, reweigh if it "
    "misses. Heart next: jasmine 1.0g, rose 0.7g, "
    "lily-of-the-valley 0.4g, tuberose 0.2g, freesia 0.2g, plum "
    "0.2g, orchid 0.1g, violet 0.1g; checkpoint 5.8g. Top last: "
    "pear 0.6g, magnolia 0.3g, melon 0.3g, peach 0.3g, mandarin "
    "0.3g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "7.7g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
