# Large Sum

def solve():

    with open("p13.txt", "r", encoding="utf-8") as f:
        numbers = f.read().splitlines()
        numbers = list(map(int, numbers))

    s = 0
    for num in numbers:
        s += num

    s_str = str(s)
    return s_str[:10]

print(solve())