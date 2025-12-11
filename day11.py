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
        if node == 'out':
            return 1
        else:
            return sum(count_paths_from(output) for output in graph[node])

    return count_paths_from('you')


def part2(data):
    graph = parse_input(data)
    def count_paths_from(node):
        if node == 'fft':
            return 1
        if node == 'out':
            return 0
        else:
            return sum(count_paths_from(output) for output in graph[node])

    return count_paths_from('svr')    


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
