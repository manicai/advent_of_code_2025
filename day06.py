import operator
import functools

OPERATORS = {
    "+": operator.add,
    "*": operator.mul,
}


def part1(data):
    rows = len(data)
    cols = len(data[0])

    total = 0
    for c in range(cols):
        func = OPERATORS[data[-1][c]]
        total += functools.reduce(func, (int(data[i][c]) for i in range(rows - 1)))

    return total


def part2(data):
    rows = len(data)
    cols = len(data[0])

    total = 0
    stack = []
    c = cols - 1
    while c >= 0:
        n = 0
        for r in range(rows - 1):
            if data[r][c] == " ":
                continue
            n = n * 10 + int(data[r][c])
        stack.append(n)

        # Operators are in the last column of each sum
        if data[-1][c] != " ":
            func = OPERATORS[data[-1][c]]
            total += functools.reduce(func, stack)
            stack = []
            # Next column is always blank
            c -= 1

        c -= 1

    return total


test_data = ["123 328  51 64 ", " 45 64  387 23 ", "  6 98  215 314", "*   +   *   +  "]


if __name__ == "__main__":
    with open("inputs/day06/input.txt") as f:
        data = [line.strip("\n") for line in f.readlines()]

    assert part1([line.split() for line in test_data]) == 4277556
    print("Part 1:", part1([line.split() for line in data]))
    assert part2(test_data) == 3263827
    print("Part 2:", part2(data))
