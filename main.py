"""Entry for the make.fun song-on-repeat bounty: a one-line joke about a song looped 112 times while baking a wedding cake, whose oven timer came in so clean on the final chorus it earned a writing credit."""

import os

ENTRY = "I looped one song 112 times baking a wedding cake, and the oven timer came in so clean on the final chorus I gave it a writing credit."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()