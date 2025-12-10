import itertools
import pathlib

def part1(data):
    points = [tuple(map(int, line.split(","))) for line in data]
    return max((abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)
                for a, b in itertools.combinations(points, 2))
    

def is_overlapping(a_min, a_max, b_min, b_max):
    assert a_min <= a_max
    assert b_min <= b_max
    if b_min > a_max or b_max < a_min:
        return False
    return True
    

def is_inside(square, line):
    max_x = max(square[0][0], square[1][0])
    min_x = min(square[0][0], square[1][0])
    max_y = max(square[0][1], square[1][1])
    min_y = max(square[0][1], square[1][1])

    (line_x1, line_y1), (line_x2, line_y2) = line
    if line_x1 == line_x2:  # Vertical line
        if line_x1 >= max_x or line_x1 <= min_x: 
            return False
        return is_overlapping(min_y, max_y, min(line_y1, line_y2), max(line_y1, line_y2))
    else:
        assert line_y1 == line_y2, f'Expected horizontal line: {line}'
        if line_y1 <= min_y or line_y1 >= max_y:
            return False
        return is_overlapping(min_x, max_x, min(line_x1, line_x2), max(line_x1, line_x2))
        

def is_any_inside(square, lines):
    for line in lines:
        if is_inside(square, line):
            return True
    return False

def part2(data):
    points = [tuple(map(int, line.split(","))) for line in data]
    squares = [((abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1), a, b)
               for a, b in itertools.combinations(points, 2)]
    squares.sort(reverse=True)

    lines = [(a, b) for a, b in itertools.pairwise(points)]
    lines.append((points[0], points[-1]))

    print(len(squares))
    print(len(lines))

    while squares:
        area, a, b = squares.pop(0)
        if is_any_inside((a, b), lines):
            print("Found overlapping lines:", (area, a, b))
            continue

        print("Found area:", (area, a, b))
        return area     
        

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


def test_is_overlapping():
    assert is_overlapping(0, 10, -5, 5)
    assert is_overlapping(0, 10, 5, 15)
    assert is_overlapping(0, 10, -5, 15)
    assert is_overlapping(0, 10, 2, 8)
    assert not is_overlapping(0, 10, 11, 20)
    assert not is_overlapping(0, 10, -10, -1)


if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    test_is_overlapping()

    assert part1(test_data) == 50
    print("Part 1:", part1(data))
    # assert part2(test_data) == 24
    print("Part 2:", part2(data))
