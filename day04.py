
def at(grid, r,  c, default='.'):
    if r < 0 or r >= len(grid):
        return default
    if c < 0 or c >= len(grid[r]):
        return default
    return grid[r][c]


def part1(data):
    reachable = 0
    for r_i, row in enumerate(data):
        for c_i, cell in enumerate(row):
            if cell != '@':
                continue
            
            neighbours = 0
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    if at(data, r_i + dr, c_i + dc) == '@':
                        neighbours += 1
            if neighbours < 4:
                reachable += 1
    return reachable


def part2(data):
    removable = set()
    for r_i, row in enumerate(data):
        for c_i, cell in enumerate(row):
            if cell != '@':
                continue
            
            neighbours = 0
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    if at(data, r_i + dr, c_i + dc) == '@':
                        neighbours += 1
            if neighbours < 4:
                removable.add((r_i, c_i))
    
    if not removable:
        return 0
    
    new_grid = []
    for r_i, row in enumerate(data):
        new_row = list(row)
        for c_i in range(len(row)):
            if (r_i, c_i) in removable:
                new_row[c_i] = '.'            
        new_grid.append(new_row)

    return len(removable) + part2(new_grid)


test_data = [
    "..@@.@@@@.",
    "@@@.@.@.@@",
    "@@@@@.@.@@",
    "@.@@@@..@.",
    "@@.@@@@.@@",
    ".@@@@@@@.@",
    ".@.@.@.@@@",
    "@.@@@.@@@@",
    ".@@@@@@@@.",
    "@.@.@@@.@.",
    ]


def test_part1():
    result = part1(test_data)
    assert result == 13, f'Expected 13 got {result}'


def test_part2():
    result = part2(test_data)
    assert result == 43, f'Expected -1 got {result}'


if __name__=='__main__':
    with open('inputs/day04/input.txt', 'r') as fh:
        data = [l.strip() for l in fh.readlines()]
    
    test_part1()
    print('Part 1:', part1(data))
    test_part2()
    print('Part 2:', part2(data))