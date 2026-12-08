import re
import numpy as np
from collections import defaultdict
from fractions import Fraction

def parse_input(input: list) -> tuple:
    loc, loc_half, loc_rel = set(), set(), set()
    
    abs_pattern = r"(\w+) is at (\d+),\s*(\d+)"
    between_pattern = r"(\w+) is between (\w+) and (\w+)"
    rel_pattern = r"(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)"
    
    for line in lines:
        line = line.strip()
        if match := re.fullmatch(abs_pattern, line):
            a, x, y = match.groups()
            loc.add((a, int(x), int(y)))
        elif match := re.fullmatch(between_pattern, line):
            loc_half.add(match.groups())
        elif match := re.fullmatch(rel_pattern, line):
            a, x, y, b = match.groups()
            loc_rel.add((a, int(x), int(y), b))
        else:
            raise ValueError(f"Invalid instruction: {line}")

    return loc, loc_half, loc_rel

def gaussian_elimination(matrix, values):
    m = len(matrix)
    n = len(matrix[0])

    aug = [
        [Fraction(v) for v in row] +
        [Fraction(v) for v in rhs]
        for row, rhs in zip(matrix, values)
    ]

    pivot_row = 0
    pivots = []

    for col in range(n):
        pivot = next(
            (r for r in range(pivot_row, m)
             if aug[r][col] != 0),
             None
        )

        if pivot is None:
            continue

        aug[pivot_row], aug[pivot] = (
            aug[pivot], aug[pivot_row]
        )

        divisor = aug[pivot_row][col]

        aug[pivot_row] = [
            v / divisor for v in aug[pivot_row]
        ]

        for r in range(m):
            if r == pivot_row:
                continue

            factor = aug[r][col]

            if factor != 0:
                aug[r] = [
                    a - factor * b
                    for a, b in zip(aug[r], aug[pivot_row])
                ]

        pivots.append(col)
        pivot_row += 1

        if pivot_row == m:
            break

    for row in aug:
        if all(v == 0 for v in row[:n]):
            if any(v != 0 for v in row[n:]):
                raise ValueError("Contradictory rules")

    solution: list[tuple[Fraction, ...] | None] = [None] * n

    for r, col in enumerate(pivots):
        solution[col] = tuple(aug[r][n:])

    return solution

def generate_positions(absolute: set, between: set, relative: set) -> dict:
    nodes = set()

    for a, dx, dy, b in relative:
        nodes.update((a, b))

    for a, x, y in absolute:
        nodes.add(a)

    for c, a, b in between:
        nodes.update((c, a, b))

    if not nodes:
        return {}

    nodes = sorted(nodes)
    index = { node: i for i, node in enumerate(nodes) }

    matrix = []
    values = []

    for a, dx, dy, b in relative:
        row = np.zeros(len(nodes))
        row[index[a]] += 1
        row[index[b]] -= 1

        matrix.append(row)
        values.append((dx, dy))

    for a, x, y in absolute:
        row = np.zeros(len(nodes))
        row[index[a]] = 1

        matrix.append(row)
        values.append((x, y))

    for c, a, b in between:
        row = np.zeros(len(nodes))
        row[index[c]] += 2
        row[index[a]] -= 1
        row[index[b]] -= 1

        matrix.append(row)
        values.append((0, 0))

    solution = gaussian_elimination(matrix, values)

    return {
        node: solution[i]
        for node, i in index.items()
    }

if __name__ =="__main__":
    with open("Day7/input.txt", "r") as f:
        lines = f.readlines()

    absolute, between, relative = parse_input(lines)
    positions = generate_positions(absolute, between, relative)

    for node, pos in positions.items():
        if node == "SHOVEL" or node == "X":
            print(node, pos)
    
