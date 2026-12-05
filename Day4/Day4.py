with open("Day4/input.txt") as f:
    codes = f.read().splitlines()

def validate(code, min_len):
    for i, c in enumerate(code):
        for j in range(i, len(code), min_len):
            if c != '?' and code[j] not in {c, '?'}:
                return False
    return True

def calc_len(code):
    if code == "":
        return 1

    min_len = len(set(code) - {'?'})

    for i in range(min_len, len(code)):
        if validate(code, i):
            return i

    return len(code)

if __name__ == "__main__":
    total = 0
    for code in codes:
        total += calc_len(code.strip('?'))

    print(total)

    total_full = calc_len(''.join(codes))
    print(total_full)
