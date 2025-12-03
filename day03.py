
def bank_joltage(bank):
    first = max(bank[:-1])
    index = bank.index(first)
    second = max(bank[index+1:])
    # print(f'{bank} -> {first}{second}')
    return first * 10 + second

def part1(data):
    banks = [[int(c) for c in text] for text in data]
    return sum(bank_joltage(bank) for bank in banks)


def part2(data):
    
    pass


test_data = [
    "987654321111111",
    "811111111111119",
    "234234234234278",
    "818181911112111",
]


def test_part1():
    result = part1(test_data)
    assert result == 357, f'Expected 3 got {result}'


def test_part2():
    result = part2(test_data)
    assert result == 5, f'Expected 5 got {result}'


if __name__ == "__main__":
    with open('inputs/day03/input.txt', 'r') as fh:
        data = [l.strip() for l in fh.readlines()]
    
    test_part1()
    print('Part 1:', part1(data))
    test_part2()
    print('Part 2:', part2(data))