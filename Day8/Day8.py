def generate_string(seed: str, size: int) -> str:
    word = seed
    n = 0
    while len(word) < size:
        step = word[n:(n+n)+1]
        word = word + step[::-1]
        n += 1

    return word

def test():
    seed = "abcde"
    start = 60
    length = 8
    result = "dceacbed"

    word = generate_string(seed, start+length)
    password = word[start-1:(start+length)-1]

    if password == result:
        print(f"Success: Result {result} equals word {password}")
    else:
        print(f"Fail: Result {result} does not equal word {password}")

if __name__ == "__main__":
    with open("Day8/input.txt", "r") as f:
        lines = f.readlines()

    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1].strip())
    length = int(lines[2].split(":")[1].strip())

    word = generate_string(seed, start+length)
    password = word[start-1:(start+length)-1]
    print(password)

    seed_tmp = seed
    def triangluar_step(n: int, length=len(seed_tmp)) -> str:
        while n > length:
            n = n - length
            step = round((2*n) ** 0.5)
            n = step * (step+1) // 2 - n + step
        return seed[n-1]

    start = start+100000000000000
    print(''.join(map(triangluar_step, range(start, start+length))))
