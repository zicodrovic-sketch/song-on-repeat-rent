"""Entry for the make.fun song-on-repeat bounty: a one-line joke about a song played 41 times today, whose chorus now pays rent in the author's head."""

import os

ENTRY = "I have played it 41 times today; at this point the chorus is not stuck in my head, it pays rent there."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()