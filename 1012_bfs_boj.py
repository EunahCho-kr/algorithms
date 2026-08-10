# 1012 유기농 배추
# 2:15 ~ 3:20

import sys
from collections import deque

DIRECTIONS = [(0,1), (1,0), (-1,0), (0,-1)]

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(m: int, n: int, start_x: int, start_y: int, field: list[list[int]],
        visited:list[list[bool]]) -> list[list[bool]]:
    """
    이 함수에서의 visited는 solve의 visited에 계속 영향을 끼치고 있음
    """
    que = deque([(start_x, start_y)])
    visited[start_x][start_y] = True

    while que:
        x, y = que.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            if 0 <= nx < n and 0 <= ny < m and field[nx][ny] == 1 and not visited[nx][ny]:
                visited[nx][ny] = True
                que.append((nx, ny))

    return visited # 이거 호출 안해도 visited는 그냥 계속 변하는 중임


def solve(m: int, n:int, field:list[list[int]]) -> int:
    visited = [[False]*m for _ in range(n)]
    worm_cnt = 0

    for x in range(n):
        for y in range(m):
            if (field[x][y] == 1) and (not visited[x][y]):
                visited = bfs(m, n, x, y, field, visited) # visited에 저장 안하고 그냥 bfs실행만 해도 됨
                worm_cnt += 1

    return worm_cnt


def main() -> None:
    t = int(sys_input())
    answer_list = []

    for _ in range(t):
        m, n, k = map(int, sys_input().split())
        field = [[0]*m for _ in range(n)]
        for _ in range(k):
            y, x = map(int, sys_input().split())
            field[x][y] = 1


        answer: int = solve(m, n, field)
        answer_list.append(answer)

    print(*answer_list, sep = "\n")

"""
cabbage_coords = [tuple(map(int, sys_input().split())) for _ in range(k)]
인 좌표(튜플)로 받고

for x, y in cabbage_coords:
    board[x][y] = 1
로 배추를 심을수도 있음
"""


if __name__ == "__main__":
    main()


"""
=== 정답 코드

import sys
from collections import deque


DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(n: int, m: int, board: list[list[int]],
        visited: list[list[bool]], start: tuple[int, int]) -> None:
    queue = deque([start])
    visited[start[0]][start[1]] = True

    while queue:
        x, y = queue.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <=ny < m and board[nx][ny] == 1 and not visited[nx][ny]:
                visited[nx][ny] = True
                queue.append((nx, ny))


def solve(n: int, m: int, cabbage_coords: list[tuple[int, int]]) -> int:
    board = [[0] * m for _ in range(n)]
    for x, y in cabbage_coords:
        board[x][y] = 1

    visited = [[False] * m for _ in range(n)]
    cnt = 0

    for x, y in cabbage_coords:
        if not visited[x][y]:
            bfs(n, m, board, visited, (x, y))
            cnt += 1

    return cnt


def main() -> None:
    t = int(sys_input().rstrip())
    for _ in range(t):
        m, n, k = map(int, sys_input().split())
        cabbage_coords = [tuple(map(int, sys_input().split())) for _ in range(k)]
        n, m = m, n  # 행: n / 열: m 으로 조정

        answer: int = solve(n, m, cabbage_coords)
        print(answer)


if __name__ == "__main__":
    main()
"""