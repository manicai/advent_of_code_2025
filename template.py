import pathlib

def part1(data):
    pass

def part2(data):
    pass

test_data = [
    
]

if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    assert part1(test_data) == -1
    print("Part 1:", part1(data))
    assert part2(test_data) == -1
    print("Part 2:", part2(data))
