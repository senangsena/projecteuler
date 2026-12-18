# Smallest Multiple
# python3では　/ はfloat

def solve(num):

    contents = []

    for i in range(2, num + 1):
        for content in contents:
            
            if i % content == 0: # すでにあるもので構成できる部分を切り落とす
                i = i // content

        # contents内一周しても残ったものを付け加える
        if i != 1:
            contents.append(i)

    answer = 1
    for number in contents:
        answer *= number

    return answer

def test():
    assert solve(1) == 1
    assert solve(2) == 2
    assert solve(3) == 6
    assert solve(4) == 12
    assert solve(10) == 2520

    print("test passed")

test()
print(solve(20))

