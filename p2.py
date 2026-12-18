# Even Fibonacci Numbers

def solve(num: int) -> int:

    sum_of_even = 0
    d1 = 0
    d2 = 1

    while d1 < num:
        if d1 % 2 == 0:
            sum_of_even += d1
        temp = d1
        d1 = d1 + d2
        d2 = temp

    return sum_of_even

def test():
    assert solve(1) == 0
    assert solve(2) == 0
    assert solve(3) == 2
    assert solve(8) == 2
    assert solve(9) == 10
    assert solve(13) == 10
    assert solve(34) == 10
    assert solve(35) == 44




test()
print(solve(4000000))




