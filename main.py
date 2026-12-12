# Dog's one-line Yelp review of living with its human.
# Writes the review to the gate output path.
import os

LINE = (
    "★★★★☆ Slow service; the chef eats toast over the sink and calls "
    "the crust my share. Still, I keep rebooking for the warm laundry "
    "basket, atop the blue hoodie he insists is not a dog bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
