import sys
from collections import deque

directions = [(1,0),(0,1),(-1,0),(0,-1)]

def sys_input() -> str:
    return sys.stdin.readline().rstrip()

def bfs(n: int, m: int, board: list[list[int]], visited:list[list[bool]], start: tuple[int, int]) -> int:
    que = deque([start])
    visited[start[0]][start[1]] = True
    width = 1

    while que:
        x, y = que.popleft()
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and board[nx][ny] and not visited[nx][ny]:
                visited[nx][ny] = True
                que.append((nx, ny))
                width += 1
    return width


def solve(n: int, m: int, board: list[list[int]]) -> tuple[int, int]:
    paints_width = []
    visited = [[False]*m for _ in range(n)]

    for i in range(n):
        for j in range(m):
            if board[i][j] == 1 and not visited[i][j]:
                width = bfs(n, m, board, visited, start = (i,j))
                paints_width.append(width)

    return len(paints_width), max(paints_width) if paints_width else 0


def main() -> None:
    n, m = map(int, sys_input().split())
    board = [list(map(int, sys_input().split())) for _ in range(n)]
    answer: tuple[int, int] = solve(n, m, board)

    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()

