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

class Clusters:
    def __init__(self):
        self._next_id = 0
        self._point_to_id = {}
        self._id_to_point = collections.defaultdict(list)

    def _add_to_cluster(self, cluster_id, *points):
        for point in points:
            self._point_to_id[point] = cluster_id
        self._id_to_point[cluster_id].extend(points)
        return cluster_id

    def link_points(self, p1, p2):
        id1 = self._point_to_id.get(p1, None)
        id2 = self._point_to_id.get(p2, None)

        if id1 and id2:
            if id1 == id2:
                return id1  # Already in the same cluster

            merged_id = id1  # Pick one arbitrarily
            old_id = id2
            for point in self._id_to_point[old_id]:
                self._point_to_id[point] = merged_id
            self._id_to_point[merged_id].extend(self._id_to_point[old_id])
            del self._id_to_point[old_id]
            return merged_id
        elif id1:
            return self._add_to_cluster(id1, p2)
        elif id2:
            return self._add_to_cluster(id2, p1)
        else:  # Neither in a cluster, create a new one
            self._next_id += 1
            return self._add_to_cluster(self._next_id, p1, p2)

    def cluster_size(self, cluster_id):
        return len(self._id_to_point[cluster_id])

    def all_cluster_sizes(self):
        return [len(point_lists) for point_lists in self._id_to_point.values()]


def part1(queue, steps=1000):
    clusters = Clusters()
    for _ in range(steps):
        _, i1, i2 = heapq.heappop(queue)
        clusters.link_points(i1, i2)

    sizes = sorted(clusters.all_cluster_sizes(), reverse=True)
    return sizes[0] * sizes[1] * sizes[2]


def part2(queue, points):
    clusters = Clusters()
    n_points = len(points)
    while True:
        _, i1, i2 = heapq.heappop(queue)
        changed = clusters.link_points(i1, i2)
        # Stop when all points are in the same cluster
        if clusters.cluster_size(changed) == n_points:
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


def run_test():
    points = parse(test_data)
    queue = build_priority_queue(points)
    assert part1(queue.copy(), steps=10) == 40
    assert part2(queue, points) == 25272


if __name__ == "__main__":
    input_file = pathlib.Path("inputs") / pathlib.Path(__file__).stem / "input.txt"
    with input_file.open() as fh:
        data = [line.strip("\n") for line in fh.readlines()]

    run_test()

    points = parse(data)
    queue = build_priority_queue(points)
    print("Part 1:", part1(queue.copy()))
    print("Part 2:", part2(queue, points))
