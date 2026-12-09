import os

# The cat reviews the human, not the other way round.
# Premium food is acknowledged, then immediately discounted.
# The glowing rectangle is the real rival in the house.
# Work, money and dignity all get one feline verdict.
# A star rating opens it like a restaurant review.
# The career is judged by what it costs the cat: attention.
# Sleep is mentioned because the cat never misses any.
# One line, under the 199 character gate.
# Revised: kept the verdict, tightened the rhythm.
LINE = (
    "Two stars: he buys me premium food, then spends his own money, "
    "sleep and dignity chasing numbers on a glowing rectangle he calls work."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
