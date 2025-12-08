import collections
import heapq
import pathlib


def parse(data):
    return [list(map(int, line.split(","))) for line in data]


def distance(p1, p2):
    # No need to take square root for comparison purposes
    return sum((c1 - c2) ** 2 for c1, c2 in zip(p1, p2))


def build_priority_queue(points):
    queue = []
    for i1, p1 in enumerate(points):
        for i2, p2 in enumerate(points[i1 + 1 :], start=i1 + 1):
            d = distance(p1, p2)
            heapq.heappush(queue, (d, i1, i2))

    return queue


def part1(data, steps=1000):
    points = parse(data)
    queue = build_priority_queue(points)

    point_cluster = {}
    next_cluster_id = 0
    for _ in range(steps):
        _, i1, i2 = heapq.heappop(queue)

        if i1 in point_cluster and i2 in point_cluster:
            # Merge cluster
            merge_id = point_cluster[i1]  # Arbitrary
            old_id = point_cluster[i2]
            for point, cluster in point_cluster.items():
                if cluster == old_id:
                    point_cluster[point] = merge_id
        elif i1 in point_cluster:
            point_cluster[i2] = point_cluster[i1]
        elif i2 in point_cluster:
            point_cluster[i1] = point_cluster[i2]
        else:
            point_cluster[i1] = next_cluster_id
            point_cluster[i2] = next_cluster_id
            next_cluster_id += 1

    cluster_sizes = collections.defaultdict(int)
    for cluster_id in point_cluster.values():
        cluster_sizes[cluster_id] += 1

    sizes = sorted(list(cluster_sizes.values()), reverse=True)
    return sizes[0] * sizes[1] * sizes[2]


def part2(data):
    points = parse(data)
    queue = build_priority_queue(points)

    point_cluster = {}
    cluster_points = collections.defaultdict(list)
    next_cluster_id = 0
    changed_cluster = None
    while True:
        _, i1, i2 = heapq.heappop(queue)

        if i1 in point_cluster and i2 in point_cluster:
            # Merge two clusters
            merge_id = point_cluster[i1]  # Arbitrary
            old_id = point_cluster[i2]
            if merge_id == old_id:
                continue

            for point, cluster in point_cluster.items():
                if cluster == old_id:
                    point_cluster[point] = merge_id
            cluster_points[merge_id].extend(cluster_points[old_id])
            del cluster_points[old_id]
            changed_cluster = merge_id
        elif i1 in point_cluster:
            point_cluster[i2] = point_cluster[i1]
            cluster_points[point_cluster[i1]].append(i2)
            changed_cluster = point_cluster[i1]
        elif i2 in point_cluster:
            point_cluster[i1] = point_cluster[i2]
            cluster_points[point_cluster[i2]].append(i1)
            changed_cluster = point_cluster[i2]
        else:
            point_cluster[i1] = next_cluster_id
            point_cluster[i2] = next_cluster_id
            cluster_points[next_cluster_id] = [i1, i2]
            changed_cluster = next_cluster_id
            next_cluster_id += 1

        # Stop if we've clustered all points
        if len(cluster_points[changed_cluster]) == len(points):
            break

    return points[i1][0] * points[i2][0]


test_data = [
    "162,817,812",
    "57,618,57",
    "906,360,560",
    "592,479,940",
    "352,342,300",
    "466,668,158",
    "542,29,236",
    "431,825,988",
    "739,650,466",
    "52,470,668",
    "216,146,977",
    "819,987,18",
    "117,168,530",
    "805,96,715",
    "346,949,466",
    "970,615,88",
    "941,993,340",
    "862,61,35",
    "984,92,344",
    "425,690,689",
]

if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    assert part1(test_data, steps=10) == 40
    print("Part 1:", part1(data))
    assert part2(test_data) == 25272
    print("Part 2:", part2(data))
