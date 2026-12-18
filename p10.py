def isPrime(num:int) -> bool:
    a = 11
    while a*a <= num:
        if num % a == 0 or num % (a + 2) == 0:
            return False
        a += 6

    return True

def solve(limit: int) -> int:

    ans = 17
    current = 11 # 奇数から始めて2ずつ増やす

    while current < limit:
        if current % 3 != 0 and current % 5 != 0 and current % 7 != 0 and isPrime(current):
            ans += current
        current += 2
        if current % 3 != 0 and current % 5 != 0 and current % 7 != 0 and isPrime(current):
            ans += current      
        current += 4

    return ans

def test():
    assert solve(10) == 17
    print("passed!")

test()
print(solve(2000000))