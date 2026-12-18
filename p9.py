# Special Pythagorean Triplet
# a < b < cとする


def pythagorean(sum):
    for a in range(1, 1000):
        for b in range(a, 1000):
            if a**2 + b**2 == (sum - a - b)**2:
                return a, b, sum-a-b, a*b*(sum-a-b) 

def test():
    assert pythagorean(12) == (3, 4, 5, 60)


test()
print(pythagorean(1000))