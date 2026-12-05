def parse_input(button):
    match list(button[1:-1]):
        case '*', A: return lambda x: x * int(A)
        case '/', A: return lambda x: x // int(A)
        case A, '-', '>', B: return lambda x: int(str(x).replace(A,B))
        case 'o', 'c', 't': return lambda x: int(oct(x)[2:])
        case 'b', 'k', 's', 'p': return lambda x: x // 10
        case A,: return lambda x: x * 10 + int(A)
        case _: raise ValueError(f"Invalid button: {button}")

if __name__ == "__main__":
    with open("Day5/input.txt", 'r') as f:
        buttons = [ parse_input(b) for b in f.read().split() ]

    tasks, seen = {0}, {0}

    for i in range(1000):
        if i in (3, 999):
            print(sum(seen))

        tasks = { f(x) for f in buttons for x in tasks if f(x) <= 9999 } - seen
        seen |= tasks