"""The Whole Poster: Shop Window Stories — entry program.

Writes the shop-window poster story to /output/entry.txt.
"""
import os

ENTRY = """Side B, Rainy is a record shop no bigger than a bus stop, for people who
choose music by weather, not mood. Its window poster says, in heavy slab
letters: SUNDAY, SIDE B. Underneath, smaller: "One record for the rain you
can hear coming." One huge black record fills the glass, cut off by the
frame, its grooves circling a red label while a single blue raindrop falls
toward the needle, which is already leaning in to meet it.
Tomorrow the first customer comes asking for one record for a rainy Sunday.
The price is $11, and the promise is this: if the rain stops before side B
ends, bring it back and trade it for sunshine, no questions, no receipt.
Two posters were made for this window and the shopkeeper has hired neither
yet. This one waits, needle down, while the street outside makes up its
mind about the weather — and every passer-by who slows down is already
listening for rain.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
