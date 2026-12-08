import re

def parse_input(input: list) -> tuple:
    loc, loc_half, loc_rel = set(), set(), set()
    
    abs_pattern = r"(\w+) is at (\d+),\s*(\d+)"
    between_pattern = r"(\w+) is between (\w+) and (\w+)"
    rel_pattern = r"(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)"
    
    for line in lines:
        line = line.strip()
        if match := re.fullmatch(abs_pattern, line):
            loc.add(match.groups())
        elif match := re.fullmatch(between_pattern, line):
            loc_half.add(match.groups())
        elif match := re.fullmatch(rel_pattern, line):
            a, x, y, b = match.groups()
            loc_rel.add((a, int(x), int(y), b))
        else:
            raise ValueError(f"Invalid instruction: {line}")

    return loc, loc_half, loc_rel

if __name__ =="__main__":
    with open("Day7/input.txt", "r") as f:
        lines = f.readlines()

    loc, loc_half, loc_rel = parse_input(lines)

    print(loc)
    print(loc_half)
    print(loc_rel)