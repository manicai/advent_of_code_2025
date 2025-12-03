
def count_zeroes(instructions):
    dial = 50
    count = 0
    for move in instructions:
        direction = 1 if move[0] == 'R' else -1
        distance = int(move[1:])
        # Python modulo operator with positive divisor is always positive
        dial = (dial + direction * distance) % 100
        if dial == 0:
            count += 1
    return count


test_instructions = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""


def test_part1():
    result = count_zeroes([l.strip() for l in test_instructions.splitlines()])
    assert result == 3, f'Expected 3 got {result}'


def part1():
    with open('input01.txt', 'r') as fh:
        instructions = [l.strip() for l in fh.readlines()]
    print('Part 1:', count_zeroes(instructions))


def count_zero_clicks(instructions):
    dial = 50
    count = 0
    for move in instructions:
        direction = 1 if move[0] == 'R' else -1
        distance = int(move[1:])

        complete_revolutions = distance // 100
        count += complete_revolutions
        distance -= complete_revolutions * 100
        new_dial = dial + direction * distance
        if dial != 0 and (new_dial <= 0 or new_dial >= 100):
            count += 1

        dial = new_dial % 100
        # print(f'{move} takes us to {dial} with {count} clicks')
    return count


def test_part2():
    result = count_zero_clicks([l.strip() for l in test_instructions.splitlines()])
    assert result == 6, f'Expected 6 got {result}'


def part2():
    with open('inputs/day01/input.txt', 'r') as fh:
        instructions = [l.strip() for l in fh.readlines()]
    print('Part 2:', count_zero_clicks(instructions))


if __name__ == '__main__':
    test_part1()
    part1()

    test_part2()
    part2()
