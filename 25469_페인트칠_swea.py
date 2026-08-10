T = int(input())
for test_case in range(1, T + 1):
    h, w = map(int, input().split())
    board = [list(input().rstrip()) for _ in range(h)]
    visited = [[False] * w for _ in range(h)]

    cnt = 0

    for x in range(h):
        for y in range(w):
            if board[x][y] == '#' and not visited[x][y]:
                cnt += 1
                if all(board[x][z] == '#' for z in range(w)):
                    for i in range(w):
                        visited[x][i] = True
                else:
                    for j in range(h):
                        visited[j][y] = True

    if all(visited[x][y] for x in range(h) for y in range(w)):
        cnt = min(h, w)

    print(cnt)

"""
T = int(input())
 
for t in range(T):
    h, w = map(int, input().split())
    maps = [input() for _ in range(h)]
    H, W = 0, 0
 
    for i in range(h):
        if '.' not in maps[i]:
            H += 1
     
    for j in range(w):
        for i in range(h):
            if maps[i][j] == '.':
                break
        else:
            W += 1
     
    if H == h and W == w:
        print(min(h, w))
    else:
        print(H + W)
        
"""