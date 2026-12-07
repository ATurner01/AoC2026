from collections import defaultdict, deque
import numpy as np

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

def construct_grid(graph: dict) -> list:
    edges, count = find_edges(graph)
    
    corners = []
    for key, value in count.items():
        if value == 2:
            corners.append(key)

    if len(corners) < 4:
        raise ValueError("Could not find all corners of the graph")

    if len(corners) > 4:
        raise ValueError("Too many corners found. Is the graph in the correct format?")
    
    corner_a = corners[0] 
    dist_a = calc_distances(edges, corner_a)

    ## Find closest adjacent corner
    corner_b = min(
            (node for node in corners if node != corner_a),
            key = lambda node: dist_a[node]
    )
    dist_b = calc_distances(edges, corner_b)
    
    w = dist_a[corner_b]
    positions = {}
    
    for node in edges:
        a = dist_a[node]
        b = dist_b[node]
    
        x = (a - b + w) // 2
        y = (a + b - w) // 2
    
        positions[node] = (x, y)
    
    width = max(x for x, y in positions.values()) + 1
    height = max(y for x, y in positions.values()) + 1
    
    grid = [[None for _ in range(width)] for _ in range(height)]
    
    for node, (x, y) in positions.items():
        grid[y][x] = node

    return grid

def find_centres(grid: list) -> list:
    height = len(grid)
    width = len(grid[0])

    ## Gets all centre nodes, assuming the grid may not be perfectly symetrical
    rows = {(height - 1) // 2, height // 2}
    cols = {(width - 1) // 2, width // 2}

    return [grid[y][x] for y in sorted(rows) for x in sorted(cols)]

def rotate_grid(grid: list, anchors: dict) -> dict:
    positions = {
        node: (x, y)
        for y, row in enumerate(grid)
        for x, node in enumerate(row)
    }

    if len(anchors) != 3:
        raise ValueError("Not enough anchors to perform transformation.")

    source = np.array([positions[node] for node in anchors])
    target = np.array([anchors[node] for node in anchors])

    source = np.column_stack((source, np.ones(3)))

    transform = np.linalg.solve(source, target)

    linear = transform[:2]

    if not np.allclose(linear @ linear.T, np.eye(2)):
        raise ValueError("Anchor coordinates disort the grid.")

    return {
        node: tuple(
            round(v) for v in np.array([x, y, 1]) @ transform
        )
        for node, (x, y) in positions.items()
    }

    
if __name__ == "__main__":
    with open("Day6/input.txt", "r") as f:
        lines = f.readlines()

        lights = {
            int(key): list(map(int, value.split(",")))
            for key, value in (item.strip().split("-", 1) for item in lines)
        }

    grid = construct_grid(lights)
    centre = find_centres(grid)
    print(centre)

    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }

    coordinates = rotate_grid(grid, anchors)
    print(coordinates[2026])
    