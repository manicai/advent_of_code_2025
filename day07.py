def part1(data):
    previous_beams = set([data[0].index("S")])
    splits = 0
    for row in data[1:]:
        beams = set()
        for i in previous_beams:
            if i in previous_beams and row[i] == ".":
                beams.add(i)
            if i in previous_beams and row[i] == "^":
                beams.update([i - 1, i + 1])
                splits += 1
        previous_beams = beams

    return splits


def part2(data):
    pass


test_data = [
    ".......S.......",
    "...............",
    ".......^.......",
    "...............",
    "......^.^......",
    "...............",
    ".....^.^.^.....",
    "...............",
    "....^.^...^....",
    "...............",
    "...^.^...^.^...",
    "...............",
    "..^...^.....^..",
    "...............",
    ".^.^.^.^.^...^.",
    "...............",
]

if __name__ == "__main__":
    with open("inputs/day07/input.txt") as f:
        data = [line.strip("\n") for line in f.readlines()]

    assert part1(test_data) == 21
    print("Part 1:", part1(data))
    assert part2(test_data) == 40
    print("Part 2:", part2(data))
