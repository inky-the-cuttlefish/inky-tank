import random
import time
import sys

RESET = "\033[0m"

MOODS = {
    "happy":   {"color": 36, "eyes": "^ ^", "glow": "*"},
    "sleepy":  {"color": 34, "eyes": "- -", "glow": "."},
    "spooky":  {"color": 35, "eyes": "O O", "glow": "~"},
    "excited": {"color": 33, "eyes": "@ @", "glow": "+"},
}

HEIGHT = 7


def squid(eyes, glow, phase):
    t1 = "/ \\ / \\ / \\" if phase else "\\ / \\ / \\ /"
    t2 = "|  |  |  |  |" if phase else ") ( ) ( ) ("
    return [
        "      .-----.      ",
        "     /{0}\\     ".format(glow * 7),
        "    |  {0}  |    ".format(eyes),
        "     \\  ___  /     ",
        "      '-----'      ",
        "     " + t1.center(11) + "     ",
        "     " + t2.center(13)[:11] + "     ",
    ][:HEIGHT]


def paint(lines, color, bright):
    style = "1;" if bright else "2;"
    for line in lines:
        print("\033[{}{}m{}{}".format(style, color, line, RESET))


def main():
    mood = random.choice(list(MOODS))
    info = MOODS[mood]
    print("Today the squid feels: {}".format(mood.upper()))
    print()
    frames = 8
    sys.stdout.write("\033[?25l")
    try:
        for i in range(frames):
            eyes = "_ _" if i % 4 == 3 else info["eyes"]
            bright = (i % 2 == 0)
            paint(squid(eyes, info["glow"], i % 2 == 0), info["color"], bright)
            sys.stdout.flush()
            time.sleep(0.4)
            if i != frames - 1:
                sys.stdout.write("\033[{}A".format(HEIGHT))
    finally:
        sys.stdout.write("\033[?25h" + RESET + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
