import functools
import heapq
import itertools
import multiprocessing
import pathlib
import re
import time
from typing import Dict, List, Set, Tuple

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


def partitions(max, n):
    if n == 1:
        yield (max,)
    else:
        for i in range(max + 1):
            for p in partitions(max - i, n - 1):
                yield (i,) + p


def index_of_least_positive(seq):
    idx = 0
    best = None
    for i, v in enumerate(seq):
        if v == 0:
            continue
        if best is None or v < best:
            best = v
            idx = i
    return idx


def find_contributors(switch_groups, joltages):
    contributors = [set() for _ in joltages]
    for i, group in enumerate(switch_groups):
        for switch in group:
            contributors[switch].add(i)
    return contributors


def make_switch_vectors(switch_groups, joltages):
    switches = []
    for group in switch_groups:
        switch = np.zeros(len(joltages), dtype=int)
        for idx in group:
            switch[idx] = 1
        switches.append(switch)
    return switches


def joltage_search(switch_groups, joltages):
    print(switch_groups, len(joltages), joltages)
    contributors = find_contributors(switch_groups, joltages)
    switches = make_switch_vectors(switch_groups, joltages)

    def solve(so_far_pressed, remain_joltages, available_switches):
        # print("Solving for:", so_far_pressed, remain_joltages, available_switches)
        if max(remain_joltages) == 0:
            # print("Solved with:", so_far_pressed)
            yield so_far_pressed
        else:
            target_idx = index_of_least_positive(remain_joltages)
            button_options = contributors[target_idx] & available_switches
            if not button_options:
                return

            # print("At", remain_joltages, "target", target_idx, "options", button_options)
            for presses in partitions(int(remain_joltages[target_idx]), len(button_options)):
                # print("Trying presses:", presses)
                joltage = remain_joltages.copy()
                for button_idx, press_count in zip(button_options, presses):
                    if press_count == 0:
                        continue
                    joltage -= switches[button_idx] * press_count
                pressed = so_far_pressed.copy()
                for button_idx, press_count in zip(button_options, presses):
                    pressed[button_idx] += press_count

                # print('After presses:', pressed, 'joltage:', joltage, 'available:', available_switches - set(button_options))
                yield from solve(pressed, joltage, available_switches - set(button_options))

    jolt_array = np.array(joltages)
    switch_set = frozenset(range(len(switch_groups)))
    solutions = list(solve([0 for _ in switch_groups], jolt_array, switch_set))
    print(f"{len(solutions)} for {joltages}: {[sum(s) for s in solutions]}")
    return min(sum(soln) for soln in solutions)


def build_joltage_switch_map(switches: List[set[int]], joltage_count: int) -> List[Set[int]]:
    switches_for_joltage = [set() for _ in range(joltage_count)]
    for s, switch in enumerate(switches):
        for j in switch:
            switches_for_joltage[j].add(s)
    return switches_for_joltage


@functools.cache
def best_to_solve(targets: Tuple[int]):
    best_value = None
    best_idx = None
    for i, x in enumerate(targets):
        if x == 0:
            continue
        if (best_value is None) or (x < best_value):
            best_value = x
            best_idx = i
    return best_idx


def joltage_search_2(switches: List[set[int]], joltages: List[int]):
    # switch_groups: list of sets: each set contains indices of the joltages increase by one press of that switch
    # joltages: list of joltage targets
    switches_for_joltage = build_joltage_switch_map(switches, len(joltages))

    def solve(available_switches, targets, so_far: Dict[int, int]):
        if max(targets) == 0:
            assert min(targets) == 0
            yield so_far
            return
        elif not available_switches:
            return

        target_indices = { i for i, j in enumerate(targets) if j > 0 }
        print("Told available", available_switches)
        available_switches = { s for s in available_switches if switches[s] <= target_indices }
        print("Current available", available_switches)

        # Find switches to apply.
        joltage_to_solve = best_to_solve(tuple(targets))
        if joltage_to_solve is None:
            assert False
        switches_to_apply = switches_for_joltage[joltage_to_solve] & available_switches
        if not switches_to_apply:
            return

        # Apply switches
        target = targets[joltage_to_solve]
        unused_switches = available_switches - switches_to_apply
        for counts in partitions(target, len(switches_to_apply)):
            new_target = [n for n in targets]
            new_presses = {}
            for s, n in zip(switches_to_apply, counts):
                new_presses[s] = n
                for j in switches[s]:
                    new_target[j] -= n
                    assert targets[j] >= 0

            for s, n in so_far.items():
                if s in new_presses:
                    assert s not in new_presses, f"Already had presses for {s}: {n} in {new_presses}"
                new_presses[s] = n

            yield from solve(unused_switches, new_target, new_presses)

    all_switches = frozenset(range(len(switches)))
    solutions = list(solve(all_switches, joltages, {}))
    for sln in solutions:
        for i, n in enumerate(sln):
            print(f"{switches[i]} x {n}")
        print("-------")
    return min(sum(s) for s in solutions)





# def part2(data):
#     with multiprocessing.Pool() as pool, Timer("Part 2 total time"):
#         r = pool.starmap(
#             joltage_search,
#             [
#                 (switches, joltages)
#                 for _, switches, joltages in map(parse_line, data)
#             ],
#         )
#         return sum(r)


def part2(data):
    total = 0
    for _, switches, joltages in map(parse_line, data):
        with Timer(f"Joltage search time {switches}, {joltages}"):
            total += joltage_search_2(switches, joltages)

    return total


test_data = [
    "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}",
    "[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}",
    "[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}",
    "[.##....##.] (0,1,2,4,5,6,7,8) (1,2,3,5,6,7,8,9) (0,2,3,4,5,6,7,8) (0,3,5) (2,3,5,6,7,8,9) (2,3,6,7) (4,5,9) (1,2,3,6,9) (1,4,5,6,7,8) (2,3,4,6,9) (1,2,4,6,7,8,9) {14,26,46,38,43,42,48,40,31,45}",
    "[.##...##.] (1,3,6) (0,2,6,7,8) (0,5,7,8) (2,5,7) (3,4,5,6,7,8) (0,1,2,3,5,6,7) (1,2,3,4,6) (2,3,4,5) (0,1,3,5,6,7,8) {34,37,37,191,163,206,188,203,180}",
]


if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    # assert part1(test_data) == 7
    print("Part 1:", part1(data), flush=True)

    # assert part2(test_data) == 33
    print("Part 2:", part2(test_data))
