"""Taste of Home: one line, one trick. Stdlib only."""
import os

LINE = "Pisang goreng like home: rice flour in the batter, a pinch of lime water, fry twice \u2014 shattering crust, molten banana, and the second fry is just for the cook's tax."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
