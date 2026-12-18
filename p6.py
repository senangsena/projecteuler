# Sum Square Difference

# 差はつまり全2ab (a != b)

def solve(num: int) -> int:
    ans = 0

    for i in range(1, num + 1):
        for j in range(i + 1, num + 1): 
            ans += i * j

    return ans * 2

def test():
    assert solve(0) == 0
    assert solve(1) == 0
    assert solve(2) == 4 # 9 - 5
    assert solve(3) == 22 # 36 - 14
    assert solve(10) == 2640

    print("test passed")

test()
print(solve(100))