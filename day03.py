import functools 
def bank_joltage_2(bank):
    first = max(bank[:-1])
    index = bank.index(first)
    second = max(bank[index+1:])
    # print(f'{bank} -> {first}{second}')
    return first * 10 + second


def part1(data):
    banks = [[int(c) for c in text] for text in data]
    return sum(bank_joltage_2(bank) for bank in banks)


# Lazy dynamic programming with cache.
@functools.cache
def bank_joltage(bank, n):
    if n > len(bank):
        return 0
    if n == 1:
        return max(bank)
    prefix = bank[0] * (10 ** (n - 1))
    return max(prefix + bank_joltage(bank[1:], n - 1), 
               bank_joltage(bank[1:], n))


def part2(data, n = 12):
    banks = [tuple(int(c) for c in text) for text in data]
    return sum(bank_joltage(bank, n) for bank in banks)


test_data = [
    "987654321111111",
    "811111111111119",
    "234234234234278",
    "818181911112111",
]


def test_part1():
    result = part1(test_data)
    assert result == 357, f'Expected 357 got {result}'


def test_part2():
    result = part2(test_data)
    assert result == 3121910778619, f'Expected 3121910778619 got {result}'
    result = part2(test_data, 2)
    assert result == 357, f'Part 2 solution for part 1 wrong, got {result}'


if __name__ == "__main__":
    with open('inputs/day03/input.txt', 'r') as fh:
        data = [l.strip() for l in fh.readlines()]
    
    test_part1()
    print('Part 1:', part1(data))
    test_part2()
    print('Part 2:', part2(data))