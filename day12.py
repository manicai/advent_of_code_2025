import pathlib
import re


def parse_input(data):
    presents = []
    trees = []
    i = 0
    while i < len(data):
        if m := re.match(r"(\d):", data[i]):
            index = int(m.group(1))
            # All the shapes are 3 lines.
            shape = [data[i + r].strip() for r in range(1, 4)]
            i += 3
            assert index == len(presents)
            presents.append(shape)
        elif m := re.match(r"(\d+)x(\d+): ([\d ]+)", data[i]):
            rows = int(m.group(1))
            cols = int(m.group(2))
            counts = list(map(int, m.group(3).split()))
            trees.append((rows, cols, counts))
        i += 1

    return presents, trees


def part1(data):
    presents, trees = parse_input(data)


def part2(data):
    pass

test_data = [
    "0:",
    "###",
    "##.",
    "##.",
    "",
    "1:",
    "###",
    "##.",
    ".##",
    "",
    "2:",
    ".##",
    "###",
    "##.",
    "",
    "3:",
    "##.",
    "###",
    "##.",
    "",
    "4:",
    "###",
    "#..",
    "###",
    "",
    "5:",
    "###",
    ".#.",
    "###",
    "",
    "4x4: 0 0 0 0 2 0",
    "12x5: 1 0 1 0 2 2",
    "12x5: 1 0 1 0 3 2",
]

if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    assert part1(test_data) == 2
    print("Part 1:", part1(data))
    # assert part2(test_data) == -1
    # print("Part 2:", part2(data))
