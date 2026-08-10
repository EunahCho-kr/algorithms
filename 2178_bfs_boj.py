import sys
from collections import deque


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(n:int, m:int, board:list[list[int]]) -> int:

    directions = [(0,1),(1,0),(-1,0),(0,-1)]
    distances = [[0]*m for _ in range(n)]
    que = deque([(0, 0)])
    distances[0][0] = 1

    while que:
        x, y = que.popleft()
        for dx, dy in directions:
            nx, ny = x+dx, y+dy
            if 0 <= nx < n and 0 <= ny < m and board[nx][ny] == 1 and distances[nx][ny] == 0:
                distances[nx][ny] = distances[x][y] + 1
                que.append((nx, ny))

    return distances[n-1][m-1]


def main() -> None:
    n, m = map(int, sys_input().split())

    board = []
    for _ in range(n):
        temp_str = sys_input()
        temp_list = [int(i) for i in temp_str]
        board.append(temp_list)

# board = [list(map(int, sys_input())) for _ in range(n)]으로 한 줄 작성 가능

    answer: int = bfs(n, m, board)
    print(answer)

if __name__ == "__main__":
    main()