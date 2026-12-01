def k_common_elements(k: int, lst: list, mode: int) -> list:
    
    from collections import Counter
    counter = Counter(lst)
    
    if mode == 0:
        return [item for item, _ in counter.most_common(k)]
    else:
        elements = [item for item, _ in counter.most_common(None)]
        return elements[-k:]

if __name__ == "__main__":
    k = 3
    with open("Day1/input.txt", "r") as f:
        lst = [line.strip() for line in f.readlines()]

    result = k_common_elements(k, lst, 0)

    print("Part 1: ")
    print(result)
    print(int(result[0]) * int(result[1]) * int(result[2]))
    print("------------------")

    result2 = k_common_elements(k, lst, 1)
    print("Part 2: ")
    print(result2)
    print(int(result2[0]) * int(result2[1]) * int(result2[2]))