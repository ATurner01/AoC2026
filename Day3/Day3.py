trees = { (x, y) for x, row in enumerate(open('Day3/input.txt'))
                 for y, col in enumerate(row.strip()) if col == '#' }

def part1(t: set) -> set:
    squares = set()

    for x1, y1 in t:
        for x2, y2 in t:
            dx = x2 - x1
            dy = y2 - y1

            if dx > 0 and dx == dy:
                if (x1, y2) in t and (x2, y1) in t:
                    squares.add(
                        tuple(sorted([
                        (x1, y1), (x2, y2), (x1, y2), (x2, y1)
                        ])))

    return squares

def part2(t: set) -> set:
    squares = set()

    for x1, y1 in t:
        for x2, y2 in t:
            if (x1, y1) != (x2, y2):

                dx = x2 - x1
                dy = y2 - y1

                for rx, ry in [(-dy, dx), (dy, -dx)]:
                    x3, y3 = x1 + rx, y1 + ry
                    x4, y4 = x2 + rx, y2 + ry

                    if (x3, y3) in t and (x4, y4) in t:
                        square = tuple(sorted([
                            (x1, y1), (x2, y2), (x3, y3), (x4, y4)
                            ]))
                        squares.add(square)

    return squares

print("Number of squares (not rotated): ", len(part1(trees)))
print("Number of squares (including rotated): ", len(part2(trees)))