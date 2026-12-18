# Largest Prime Factor

def isPrime(num:int) -> bool:
    a = 2
    while a < num:
        if num % a == 0:
            return False
        a += 1

    return True

def largest_prime_factor(num: int) -> int:

    a = 2
    while a < num:
        if num % a == 0 and isPrime(num/a):
            return num/a
            
        a += 1

    return num

def test():
    assert isPrime(2)
    assert isPrime(3)
    assert not isPrime(4)
    assert isPrime(5)
    assert isPrime(7)
    assert isPrime(11)

    assert largest_prime_factor(13195) == 29
    assert largest_prime_factor(0) == 0
    assert largest_prime_factor(1) == 1 # 仕様
    assert largest_prime_factor(2) == 2
    assert largest_prime_factor(3) == 3
    assert largest_prime_factor(12) == 3
    assert largest_prime_factor(81) == 3

    print("test passed")

test()

print(largest_prime_factor(600851475143))



    