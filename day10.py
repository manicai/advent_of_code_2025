import functools
import heapq
import itertools
import multiprocessing
import pathlib
import re
import time

import numpy as np

def light_search(lights, switch_groups):
    pending = [(lights, 0)]
    # Optimisation: if we've already seen this pattern then no need
    # to search further as we can't have a faster solution from a
    # later point in the tree.
    seen = set()
    while pending:
        current_lights, i = pending.pop(0)
        seen.add(frozenset(current_lights))
        for attempt in switch_groups:
            switched = frozenset(current_lights ^ attempt)
            if len(switched) == 0:
                return i + 1
            else:
                if switched not in seen:
                    pending.append((switched, i + 1))


def fast_light_search(lights, switch_groups):
    odd_switch_groups = [g for g in switch_groups if len(g) % 2 == 1]
    even_switch_groups = [(g, 1) for g in switch_groups if len(g) % 2 == 0]
    pending = []
    seen = set()  # Track visited configurations to avoid redundant work

    # Use parity to reduce the search. All off is even parity.
    # So if we start with odd number of lights on, we must use
    # an odd set to change the parity. Then we can use even sets
    # to continue.
    if len(lights) % 2 == 0:
        heapq.heappush(pending, (0, lights))
        seen.add(lights)
    else:
        for group in odd_switch_groups:
            switched = lights ^ group
            if len(switched) == 0:
                return 1  # Already done
            # assert len(switched) % 2 == 0  # Parity should be even now.
            if switched not in seen:
                heapq.heappush(pending, (1, switched))
                seen.add(switched)

    # Convert all the odd switches into even switches by combining pairs.
    for a, b in itertools.combinations(odd_switch_groups, 2):
        combined = a ^ b
        if len(combined) == 0:
            continue  # Doesn't do anything
        # assert len(combined) % 2 == 0
        if (combined, 1) not in even_switch_groups and (
            combined,
            2,
        ) not in even_switch_groups:
            even_switch_groups.append((combined, 2))

    best_cost = None
    while pending:
        current_cost, current_lights = heapq.heappop(pending)
        # Heap ordering means we can't do better than best_cost now.
        if best_cost is not None and current_cost >= best_cost:
            return best_cost

        # We have a bit of faff to handle the case where we've multiple
        # configurations that have cost the same so far and an early one
        # we inspect will flip wih a cost 2 switch, but a later one will
        # flip with a cost 1 switch leading to a better overall result.
        for switches, cost in even_switch_groups:
            flipped = frozenset(current_lights ^ switches)
            flipped_cost = current_cost + cost

            # Early termination if we can't improve best_cost
            if best_cost is not None and flipped_cost >= best_cost:
                continue

            if len(flipped) == 0:
                if cost == 1:
                    # Cost increase by 1 or 2 so can't do better than this.
                    return flipped_cost
                elif best_cost is None:
                    best_cost = flipped_cost
                assert best_cost <= flipped_cost
            else:
                # Only continue if we haven't seen this configuration
                if flipped not in seen:
                    heapq.heappush(pending, (flipped_cost, flipped))
                    seen.add(flipped)

    # assert best_cost is not None
    return best_cost


def bitset_light_search(lights, switch_groups):
    # Convert the set to a bit set. Then we can do all the twiddling with
    # bit operations (mostly XOR) and test for completion with integer
    # comparison. Speeds things up but another factor of three.
    def group_to_int(group):
        assert max(group) < 10
        return sum(2**i for i in group)

    odd_switch_groups = [group_to_int(g) for g in switch_groups if len(g) % 2 == 1]
    even_switch_groups = [
        (group_to_int(g), 1) for g in switch_groups if len(g) % 2 == 0
    ]
    pending = []
    seen = set()

    lights_set = group_to_int(lights)
    if len(lights) % 2 == 0:
        heapq.heappush(pending, (0, lights_set))
    else:
        for group in odd_switch_groups:
            switched = lights_set ^ group
            if switched == 0:
                return 1  # Already done
            if switched not in seen:
                heapq.heappush(pending, (1, switched))
                seen.add(switched)

    for a, b in itertools.combinations(odd_switch_groups, 2):
        combined = a ^ b
        if combined == 0:
            continue
        if (combined, 1) not in even_switch_groups and (combined, 2) not in even_switch_groups:
            even_switch_groups.append((combined, 2))

    best_cost = None
    while pending:
        current_cost, current_lights = heapq.heappop(pending)
        if best_cost is not None and current_cost >= best_cost:
            return best_cost

        for switches, cost in even_switch_groups:
            flipped_cost = current_cost + cost

            if best_cost is not None and flipped_cost >= best_cost:
                continue

            flipped = current_lights ^ switches
            if flipped == 0:
                if cost == 1:
                    return flipped_cost
                elif best_cost is None:
                    best_cost = flipped_cost
            else:
                if flipped not in seen:
                    heapq.heappush(pending, (flipped_cost, flipped))
                    seen.add(flipped)

    return best_cost


def parse_line(line):
    match = re.match(r"\[([.#]+)\] ([^{]+) (\{[^}]+\})", line)
    if not match:
        raise ValueError(f"Invalid line format: {line}")

    lights = frozenset(i for i, c in enumerate(match.group(1)) if c == "#")
    switches = [
        frozenset(map(int, s.split(",")))
        for s in match.group(2).strip("() ").split(") (")
    ]
    joltages = list(map(int, match.group(3).strip("{}").split(",")))

    return lights, switches, joltages


class Timer:
    def __init__(self, text="Elapsed time"):
        self.text = text

    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, *args):
        self.end = time.time()
        self.interval = self.end - self.start
        print(f"{self.text}: {self.interval:.3f} seconds", flush=True)


# For the full data set:
#   light_search : about 20s
#   fast_light_search : about 1.3s
#   multiprocessing with fast_light_search : just under 1s
# (for the test data multiprocessing is predictably slower due to overheads)
#
def part1(data):
    with Timer("Part 1 search time"):
        return sum(
            bitset_light_search(lights, switches)
            for lights, switches, _ in map(parse_line, data)
        )


def joltage_search(switch_groups, joltages):
    print(switch_groups, len(joltages))
    m = np.zeros((len(switch_groups), len(joltages)), dtype=np.int32)
    for i, group in enumerate(switch_groups):
        for s in group:
            m[i, s] = 1
    print(m)
    r = np.array(joltages)
    print(r)
    soln = np.linalg.lstsq(m.T, r, rcond=None)
    print(soln)
    return 0


def part2(data):
    return sum(joltage_search(switches, joltages) for _, switches, joltages in map(parse_line, data))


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
    print("Part 1:", part1(data), flush=True)

    assert part2(test_data) == 33
    print("Part 2:", part2(data))
