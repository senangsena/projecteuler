# Multiples of 3 or 5

def solve_x(num: int) -> int:
    num = num - 1 # below
    sum_of_three = 3 * (1 + int(num/3)) * int(num/3) / 2 # int(num/X) == 0. 1でも成り立つ
    sum_of_five = 5 * (1 + int(num/5)) * int(num/5) / 2
    sum_of_fifteen = 15 * (1 + int(num/15)) * int(num/15) / 2

    return sum_of_three + sum_of_five - sum_of_fifteen

def test():
    assert solve_x(10) == 23
    assert solve_x(1) == 0
    assert solve_x(0) == 0
    print("test passed")

if __name__ == "__main__":
    test()
    print(solve_x(1000))