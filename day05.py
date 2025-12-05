def parse_input(data):
    ranges = []
    numbers = []
    for line in data:
        if not line:
            continue
        if "-" in line:
            start, end = map(int, line.split("-"))
            ranges.append((start, end))
        else:
            numbers.append(int(line))  #

    return ranges, numbers


def part1(data):
    ranges, numbers = parse_input(data)

    fresh_count = 0
    for number in numbers:
        for start, end in ranges:
            if start <= number <= end:
                fresh_count += 1
                break

    return fresh_count


def part2(data):
    ranges, _ = parse_input(data)
    ranges.sort()
    start, end = ranges[0]
    overlapped = []
    for next_start, next_end in ranges[1:]:
        if next_start <= end:
            end = max(end, next_end)
        else:
            overlapped.append((start, end))
            start, end = next_start, next_end
    overlapped.append((start, end))
    return sum(e - s + 1 for s, e in overlapped)


test_data = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""


def test_part1():
    data = [l.strip() for l in test_data.split("\n")]
    assert part1(data) == 3


def test_part2():
    data = [l.strip() for l in test_data.split("\n")]
    result = part2(data)
    assert result == 14, f"Expected 14 got {result}"


if __name__ == "__main__":
    with open("inputs/day05/input.txt") as f:
        data = [l.strip() for l in f.readlines()]

    test_part1()
    print("Part 1:", part1(data))
    test_part2()
    print("Part 2:", part2(data))
