import functools
import itertools
import pathlib
import re
import time

def apply(lights, switch_set):
    SWAP = { '.': '#', '#': '.'}
    return "".join(SWAP[c] if i in switch_set else c for i, c in enumerate(lights))


def search(lights, switch_groups):
    pending = [(lights, 0)]
    # Optimisation: if we've already seen this pattern then no need
    # to search further as we can't have a faster solution from a
    # later point in the tree.
    seen = set()
    while pending:
        current_lights, i = pending.pop(0)
        seen.add(current_lights)
        for attempt in switch_groups:
            switched = apply(current_lights, attempt)
            if switched.find('#') == -1:
                return i + 1
            else:
                if switched not in seen:
                    pending.append((switched, i + 1))


def parse_line(line):
    match = re.match(r"\[([.#]+)\] ([^{]+) (\{[^}]+\})", line)
    if not match:
        raise ValueError(f"Invalid line format: {line}")

    lights = match.group(1)
    switches = [frozenset(map(int, s.split(','))) for s in match.group(2).strip("() ").split(") (")]
    joltages = list(map(int, match.group(3).strip("{}").split(",")))
    return lights, switches, joltages


def part1(data):
    results = [search(lights, switches) for lights, switches, _ in map(parse_line, data)]
    print("Part 1 results:", results)
    print("Part 1 max:", max(results))
    return sum(results)


def part2(data):
    pass

test_data = [
    "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}",
    "[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}",
    "[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}",
]

if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    assert part1(test_data) == 7
    start = time.process_time()
    print("Part 1:", part1(data))
    print("Time:", time.process_time() - start)
    assert part2(test_data) == -1
    print("Part 2:", part2(data))
