# Highly Divisible Triangular Number

def howmany_divisors(num:int) -> int:
    ans = 2
    current = 2

    while current**2 <= num:
        if num%current == 0:
            ans += 1
            if num//current != current:
                ans += 1
        current += 1
    return ans

def solve(limit:int):

    num = 1
    count = 1

    while True:
        if howmany_divisors(num) > limit:
            return num
        num += (count + 1)
        count += 1

def test():
    assert solve(5) == 28
    print("passed!")

test()
print(solve(500))