# Largest Palindrome Product

def isPalindrome(num:int) -> bool:
    s = str(num)
    assert len(s) == 6
    return s[0] == s[5] and s[1] == s[4] and s[2] == s[3]

def solve() -> int:

    a = 999
    b = 999
    flag = 0
    
    ans = []

    # 常にa>=bにする
    for a in range(999, 899, -1):
        for b in range(a, 899, -1):
            num = a * b
            if isPalindrome(num):
                ans.append((num, a, b))

    return ans

print(f"candidates are {solve()}")
            
        
        