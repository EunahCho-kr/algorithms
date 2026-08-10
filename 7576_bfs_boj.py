import sys
from collections import deque

DIRECTIONS = [(0,1),(1,0),(0,-1),(-1,0)]

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(n:int, m: int, board:list[list[int]]) -> list[list[int]]:
    starts = [(x, y) for x in range(n) for y in range(m) if board[x][y] == 1]
    queue = deque(starts) # queue를 de_list[de_list[tuple[int,int]]]로 만들려해서 어려웠는데, 사실 시작점을 bfs시작에 넣으면 알아서 번갈아서 해줌;;; -> 오답노트 쓰기,,
    dist = [[-1] * m for _ in range(n)]
    for x, y in starts:
        dist[x][y] = 0

    while queue:
        x, y = queue.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            if 0 <= nx < n and 0 <= ny < m and board[nx][ny] == 0 and dist[nx][ny] == -1:
                queue.append((nx, ny))
                dist[nx][ny] = dist[x][y] + 1
    return dist


def solve(n: int, m: int, board: list[list[int]]) -> int:

#    starts = []
#    for i in range(n):
#        if 1 in board[i]:
#            starts.append((i, board[i].index(1)))

    dist = bfs(n, m, board)
    min_day = 0
    for x in range(n):
        for y in range(m):
            if dist[x][y] == -1 and board[x][y] != -1:
                return -1
            min_day = max(min_day, dist[x][y])

    return min_day
"""
    for x in range(n):
        for y in range(m):
            if dist[x][y] == -1 and board[x][y] != -1:
                return -1
            min_day = max(min_day, dist[x][y])
"""

def main() -> None:
    m, n = map(int, sys_input().split())
    board = [list(map(int, sys_input().split())) for _ in range(n)]

    answer: int = solve(n, m, board)
    print(answer)


if __name__ == "__main__":
    main()