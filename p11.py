# Largest Product in a Grid

# from p8.py
def find_largest_pro(s: list):

    length = 4
    if len(s) < 4:
        return [], 0
    current_digits = s[:length]
    current_greatest_pro = 1
    for i in range(length):
        current_greatest_pro *= s[i]

    left = 0
    nextright = left + length

    limit = len(s)

    while nextright < limit:
        if s[left] < s[nextright]:
            s_pro = 1
            for i in range(length):
                s_pro *= s[left + i + 1]
            if s_pro > current_greatest_pro:
                current_greatest_pro = s_pro
                current_digits = []
                for i in range(left, nextright):
                    current_digits.append(s[i+1])

        left += 1
        nextright += 1

    return current_digits, current_greatest_pro


def solve():
    with open("p11.txt", "r", encoding="utf-8") as f:
        grid = f.read().splitlines()

    grid_across = [[] for i in range(20)]
    grid_down = [[] for i in range(20)]
    grid_diagonal_right = [[] for i in range(39)] # 0~38
    grid_diagonal_left = [[] for i in range(39)]



    # i行目j列を適切な場所に振り分ける
    for i in range(20):
        grid_across[i] = list(map(int, (grid[i].split(" "))))

        for j in range(20):
            grid_down[j].append(grid_across[i][j])
            grid_diagonal_right[19 + j - i].append(grid_across[i][j])
            grid_diagonal_left[j + i].append(grid_across[i][j])

    print(grid_across[3])
    print(grid_diagonal_left[19])

    current_max_pro = 0
    current_max_digits = []
    # 横
    for i in range(20):
        i_list, i_pro = find_largest_pro(grid_across[i])
        if i_pro > current_max_pro:
            current_max_pro = i_pro
            current_max_digits = i_list


    # 縦
    for i in range(20):
        i_list, i_pro = find_largest_pro(grid_down[i])
        if i_pro > current_max_pro:
            current_max_pro = i_pro
            current_max_digits = i_list


    # 斜め右下
    for i in range(39):
        i_list, i_pro = find_largest_pro(grid_diagonal_right[i])
        if i_pro > current_max_pro:
            current_max_pro = i_pro
            current_max_digits = i_list

    # 斜め左下
    for i in range(39):
        i_list, i_pro = find_largest_pro(grid_diagonal_left[i])
        if i_pro > current_max_pro:
            current_max_pro = i_pro
            current_max_digits = i_list

    return current_max_digits, current_max_pro

print(solve())
