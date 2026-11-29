import sys
from pathlib import Path


def parse(text):
    return text.strip().splitlines()


def part_1(data):
    pass


def part_2(data):
    pass


if __name__ == "__main__":
    suffix = "sample" if "sample" in sys.argv[1:] else "input"
    path = Path(__file__).with_name(f"{Path(__file__).stem}_{suffix}.txt")
    data = parse(path.read_text())
    print("Part 1:", part_1(data))
    print("Part 2:", part_2(data))
