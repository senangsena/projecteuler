def odd_squares(num: int) -> int:
    count = 1
    ans = 0
    while count <= num:
        ans += count**2
        count += 2

    return ans

def test():
    assert odd_squares(5) == 35
    assert odd_squares(1) == 1
    assert odd_squares(6) == 35

test()
print(odd_squares(760000))