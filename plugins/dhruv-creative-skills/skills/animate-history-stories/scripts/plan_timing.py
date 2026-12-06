"""Scale the observed narrative turns into a draft timeline and word budget."""
import argparse


# End positions in the 420-second reference. An endpoint owns the preceding beat.
FULL_BEATS = [
    (24, "Imbalance and outcome tease"),
    (41, "Plant the object and promised moment"),
    (105, "Rewind to the date, place and person"),
    (143, "Let the person discover the problem"),
    (198, "Constraint, choice and renewed question"),
    (272, "Return to the planted clue"),
    (306, "Hold for the promised change"),
    (372, "Deliver the visual payoff"),
    (405, "Consequence and human reflection"),
    (420, "Two-moment question or closing image"),
]
# In a short edit, combine functions and preserve a complete story.
SHORT_BEATS = [
    (65, "Imbalance and one concrete question"),
    (150, "Orient us through one person or place"),
    (265, "Decision and returning clue"),
    (370, "Visible consequence and payoff"),
    (420, "Human closing image or question"),
]


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("Enter a positive whole number.")
    return number


def clock(seconds):
    minutes, remaining = divmod(seconds, 60)
    return f"{minutes}:{remaining:02d}"


def make_plan(seconds, wpm):
    beats = SHORT_BEATS if seconds < 120 else FULL_BEATS
    start = 0
    for endpoint, description in beats:
        end = round(seconds * endpoint / 420)
        if end > start:
            budget = round(end * wpm / 60) - round(start * wpm / 60)
            yield start, end, budget, description
        start = end


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seconds", type=positive_int, help="Total cut length in seconds")
    parser.add_argument("--wpm", default=159, type=positive_int,
                        help="Spoken words per elapsed minute, including pauses")
    args = parser.parse_args()
    print("| In | Out | Draft words | Story function |")
    print("|---|---|---:|---|")
    total = 0
    for start, end, words, description in make_plan(args.seconds, args.wpm):
        print(f"| {clock(start)} | {clock(end)} | {words} | {description} |")
        total += words
    print(f"\nTarget: {clock(args.seconds)}, about {total} spoken words.")
    print("Use the performed read to set final cuts.")


if __name__ == "__main__":
    main()
