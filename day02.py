import math

test_data = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224," + \
            "1698522-1698528,446443-446449,38593856-38593862,565653-565659," + \
            "824824821-824824827,2121212118-2121212124"


def test_part1():
    result = part1(test_data.split(','))
    assert result == 1227775554, f'Expected 1227775554 got {result}'


def test_part2():
    result = part2(test_data.split(','))
    assert result == 13, f'Expected 13 got {result}'


def digits(n):
    return math.ceil(math.log10(n + 1))


def invalid_ids(start, end):
    assert digits(start) % 2 == 0, f'Start {start} does not have even digit count.'
    assert digits(start) == digits(end), f'Start {start} and end {end} do not have same digit count.'
    length = digits(start)
    half = length // 2
    i = start // (10 ** half)

    while True:
        invalid = i * (10 ** half) + i
        if invalid > end:
            break
        if invalid >= start:
            yield invalid
        i += 1


def part1(data):
    total = 0
    for pair in data:
        start, end = map(int, pair.split('-'))
        if digits(start) != digits(end):
            # Assuming we only have ranges that differ by one digit
            assert digits(start) + 1 == digits(end)
            # Adjust to just include the even digit counts
            if digits(start) % 2 == 1:
                start = 10 ** digits(start)
            else:
                assert digits(end) % 2 == 1
                end = 10 ** digits(start) - 1
        if (digits(start) % 2) == 1:
            continue # skip odd digit counts

        total += sum(invalid_ids(start, end))

    return total


def part2(data):
    pass


if __name__=='__main__':
    with open('input02.txt', 'r') as fh:
        data = fh.read().strip().split(',')
        print(data)

    test_part1()
    print("Part 1:", part1(data))
    test_part2()
    print("Path 2:", part2(data))
