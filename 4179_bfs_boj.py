import sys
from collections import deque

DIRECTIONS = [(0,1), (1,0), (0,-1), (-1,0)]

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(r: int, c:int, maze: list[str], starts: list[tuple[int,int]]) -> list[list[int]]:
    dist = [[-1] * c for _ in range(r)]
    que = deque(starts)
    for start_x, start_y in starts:
        dist[start_x][start_y] = 0

    while que:
        x, y = que.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            if 0 <= nx < r and 0 <= ny < c and maze[nx][ny] != '#' and dist[nx][ny] == -1:
                dist[nx][ny] = dist[x][y] + 1
                que.append((nx, ny))

    return dist


def jihoon_bfs(r: int, c: int, maze: list[str], start: tuple[int, int], fire_map: list[list[int]]) -> None|int:
    visited = [[-1]*c for _ in range(r)]
    que = deque([start])
    visited[start[0]][start[1]] = 0

    while que:
        x, y = que.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            nt = visited[x][y] + 1
            if not (0 <= nx < r and 0 <= ny < c):
                return nt

            if maze[nx][ny] == '#' or visited[nx][ny] != -1:
                continue
            if fire_map[nx][ny] <= nt and fire_map[nx][ny] != -1:
                continue

            visited[nx][ny] = nt
            que.append((nx, ny))

    return None


def solve(r: int, c:int, maze:list[str]) -> str:
    fire_starts = []
    jihoon_start = tuple()

    for row_idx, row in enumerate(maze):
        for col_idx, col in enumerate(row):
            if col == "J":
                jihoon_start = (row_idx, col_idx)
            elif col == "F":
                fire_starts.append((row_idx, col_idx))

    fire_map = bfs(r, c, maze, fire_starts)
    min_time = jihoon_bfs(r, c, maze, jihoon_start, fire_map)

    return str(min_time) if min_time else "IMPOSSIBLE"


def main() -> None:
    r, c = map(int, sys_input().split())
    maze = [sys_input() for _ in range(r)]
    answer = solve(r, c, maze)
    print(answer)


if __name__ == "__main__":
    main()