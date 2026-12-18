# 10001 st Prime

def isPrime(num:int) -> bool:
    a = 2
    while a < num:
        if num % a == 0:
            return False
        a += 1

    return True

def solve(num):

    count = 0
    current = 2

    while True:

        if isPrime(current):
            count += 1
            if count == num:
                return current
        current += 1

def test():

    assert solve(1) == 2
    assert solve(2) == 3
    assert solve(3) == 5
    assert solve(6) == 13
    print("test passed")

test()
print(solve(10001))




