from collections import defaultdict, deque

def find_edges(nodes: dict) -> tuple:
    edges = defaultdict(set)
    for key, values in nodes.items():
        edges[key].update(values)

        for value in values:
            edges[value].add(key)
    
    edges = { key: sorted(values) for key, values in edges.items() }
    counts = { key: len(values) for key, values in edges.items() }

    return edges, counts

def calc_distances(nodes: dict, start: int) -> dict:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbour in nodes[node]:
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                queue.append(neighbour)

    return distances

if __name__ == "__main__":
    with open("Day6/input.txt", "r") as f:
        lines = f.readlines()

        lights = {
            int(key): list(map(int, value.split(",")))
            for key, value in (item.strip().split("-", 1) for item in lines)
        }

    edges, count = find_edges(lights)
    # distances = { node: calc_distances(edges, node) for node in edges }
    # for start, value in distances.items():
    #     for end, distance in value.items():
    #         print(f"{start} -> {end} = {distance}")

    # print("------------------")

    corners = []
    for key, value in count.items():
        if value == 2:
            corners.append(key)

    distance_from_corner = calc_distances(edges, corners[0])
    print(f"Distances from {corners[0]}")
    for node, distance in distance_from_corner.items():
        print(f"{node} = {distance}")

    