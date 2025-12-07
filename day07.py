import functools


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
    @functools.cache
    def count_routes(row_idx, col_idx):
        if row_idx == len(data):
            return 1
        if data[row_idx][col_idx] == ".":
            return count_routes(row_idx + 1, col_idx)
        else:
            assert data[row_idx][col_idx] == "^"
            return (count_routes(row_idx + 1, col_idx - 1) 
                    + count_routes(row_idx + 1, col_idx + 1))

    return count_routes(1, data[0].index("S"))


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
