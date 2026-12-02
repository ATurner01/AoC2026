def get_distance(lst: list, pattern: str) -> int:
    current_pos = 0
    total_distance = 0

    for line in lst:
        for char in line:
            if char in pattern:
                new_pos = pattern.index(char)

                if (new_pos == current_pos):
                    total_distance += len(pattern)
                    current_pos = new_pos
                    continue

                total_distance += (new_pos - current_pos) % len(pattern)
                current_pos = new_pos

    return total_distance

def reorder_list(lst: list, pattern: str) -> str:
    ## Using a dict is faster than calling index() for each character
    pos = {char: pattern.index(char) for char in pattern}
    return ''.join(sorted(lst[0], key=lambda x: pos[x]))

if __name__ == "__main__":
    with open("Day2/input.txt") as f:
        lst = [line.strip() for line in f.readlines()]

    pattern = "roygbv"

    print("Total distance: ", get_distance(lst, pattern))

    longest_dst_pattern = "rvbgyo"
    reordered = reorder_list(lst, longest_dst_pattern)

    print("Total distance after reordering: ", get_distance([reordered], pattern))