T = int(input())
for test_case in range(1, T+1):
    board = [list(input().rstrip()) for _ in range(8)]

    ans = 'yes'
    cnt_o = 0
    for y in range(8):
        cnt_x = 0
        for x in range(8):
            if board[x][y] == 'O':
                cnt_x +=1
                cnt_o +=1

            if cnt_x > 1:
                ans = 'no'
                break

    for x in range(8):
        cnt_y = 0
        for y in range(8):
            if board[x][y] == 'O':
                cnt_y += 1

            if cnt_y > 1:
                ans = 'no'
                break

    if cnt_o != 8:
        ans = 'no'

    print(f"#{test_case} {ans}")