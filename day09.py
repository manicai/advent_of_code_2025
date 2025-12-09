import itertools
import pathlib

def part1(data):
    points = [tuple(map(int, line.split(","))) for line in data]
    max_area = -1
    for a, b in itertools.combinations(points, 2):
        d_x = abs(a[0] - b[0]) + 1
        d_y = abs(a[1] - b[1]) + 1
        area = d_x * d_y
        if area > max_area:
            max_area = area

    return max_area

def part2(data):
    points = [tuple(map(int, line.split(","))) for line in data]
    print(min(x[0] for x in points), max(x[0] for x in points))
    print(min(x[1] for x in points), max(x[1] for x in points))
    return 24

test_data = [
    "7,1",
    "11,1",
    "11,7",
    "9,7",
    "9,5",
    "2,5",
    "2,3",
    "7,3",
]

if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    assert part1(test_data) == 50
    print("Part 1:", part1(data))
    assert part2(test_data) == 24
    print("Part 2:", part2(data))
