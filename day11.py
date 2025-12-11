import functools
import json
import pathlib


def parse_line(line):
    parts = line.split(":")
    node = parts[0].strip()
    outputs = list(parts[1].strip().split())
    return node, outputs


def parse_input(data):
    graph = {}
    for line in data:
        node, outputs = parse_line(line)
        graph[node] = outputs
    return graph


def part1(data):
    graph = parse_input(data)

    def count_paths_from(node):
        if node == "out":
            return 1
        else:
            return sum(count_paths_from(output) for output in graph[node])

    return count_paths_from("you")


def dump_graph(graph):
    print("Digraph G {")
    for node, outputs in graph.items():
        for output in outputs:
            print(f"    {node} -> {output};")

    print(
        """
    svr [shape=box style=filled fillcolor=green];
    out [shape=mbox style=filled  fillcolor=red];
    fft [shape=trapezium style=filled  fillcolor=blue];
    dac [shape=trapezium style=filled fillcolor=orange];
}
""",
        flush=True,
    )


def simplify_graph(graph):
    replacements = {}
    for node, outputs in graph.items():
        if len(outputs) == 1:
            replacements[node] = outputs[0]

    simpler = {}
    for node, outputs in graph.items():
        if node in replacements:
            # print("Removing", node)
            continue

        simpler[node] = [replacements.get(output, output) for output in outputs]

    return simpler


def reverse_graph(graph):
    rev_graph = {}
    for node, outputs in graph.items():
        for output in outputs:
            rev_graph.setdefault(output, []).append(node)
    return rev_graph


def successors(target, rev_graph):
    reachable = {target}
    to_visit = [target]
    while to_visit:
        node = to_visit.pop()
        for precursor in rev_graph.get(node, []):
            if precursor not in reachable:
                reachable.add(precursor)
                to_visit.append(precursor)
    return reachable


def subgraph(full_graph, nodes):
    sub = {}
    for node in nodes:
        sub[node] = [output for output in full_graph.get(node, []) if output in nodes]
    return sub


def count_paths(graph, start, target):
    @functools.cache
    def count_from(node):
        if node == target:
            return 1
        else:
            return sum(count_from(output) for output in graph.get(node, []))

    return count_from(start)


def intermediate_route_count(start, point_a, point_b, end, graph, reverse_graph):
    can_reach_b = successors(point_b, reverse_graph)
    if point_a not in can_reach_b:
        return 0
    # Assume everything can reach `end`.
    # Also assuming (checked by inspection) that there's no cycles.

    can_reach_a = successors(point_a, reverse_graph)
    start_to_point_a = subgraph(graph, can_reach_a)
    assert start in start_to_point_a
    assert point_a in start_to_point_a
    count_start_to_a = count_paths(start_to_point_a, start, point_a)

    point_a_successors = successors(point_a, graph)
    point_a_to_b = subgraph(graph, point_a_successors.intersection(can_reach_b))
    assert point_a in point_a_to_b
    assert point_b in point_a_to_b
    count_a_to_b = count_paths(point_a_to_b, point_a, point_b)

    point_b_successors = successors(point_b, graph)
    point_b_to_end = subgraph(graph, point_b_successors)
    assert point_b in point_b_to_end
    assert end in point_b_to_end
    count_b_to_end = count_paths(point_b_to_end, point_b, end)

    total = count_start_to_a * count_a_to_b * count_b_to_end
    return total


def part2(data):
    graph = parse_input(data)
    rev_graph = reverse_graph(graph)

    total = (
        # Go SVR -> DAC -> FFT -> OUT
        intermediate_route_count("svr", "dac", "fft", "out", graph, rev_graph)
        +
        # Go SVR -> FFT -> DAC -> OUT
        intermediate_route_count("svr", "fft", "dac", "out", graph, rev_graph)
    )
    return total


test_data = [
    "aaa: you hhh",
    "you: bbb ccc",
    "bbb: ddd eee",
    "ccc: ddd eee fff",
    "ddd: ggg",
    "eee: out",
    "fff: out",
    "ggg: out",
    "hhh: ccc fff iii",
    "iii: out",
]

test_data_2 = [
    "svr: aaa bbb",
    "aaa: fft",
    "fft: ccc",
    "bbb: tty",
    "tty: ccc",
    "ccc: ddd eee",
    "ddd: hub",
    "hub: fff",
    "eee: dac",
    "dac: fff",
    "fff: ggg hhh",
    "ggg: out",
    "hhh: out",
]

if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    assert part1(test_data) == 5
    print("Part 1:", part1(data))
    assert part2(test_data_2) == 2
    print("Part 2:", part2(data))
