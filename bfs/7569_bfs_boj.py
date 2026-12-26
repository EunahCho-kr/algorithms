# 7569 토마토
# 2시간,..
"""
오답1.(바보)
if dist[z][x][y] == -1 and box[z][x][y] == 0:
    -> if dist[z][x][y] == -1 and box[z][x][y] != -1: 정신차려,,,

오답2.
if all(tomato != 0 for floor in box for lines in floor for tomato in lines):
    return 0 필요없어! -> 짜피 다 익어있어서 bfs start만 했으면 0임

오답3.(minor)
if dist[z][x][y] == -1 and box[z][x][y] == 0:
    -> if dist[z][x][y] == -1 and box[z][x][y] != -1:
안익은 토마토고 visit안한걸 조건으로 달았는데, 익었던 안익었던 visit안한걸 조건으로 달아야함(벽만 아니면 visit했어야함)
근데 짜피 start의 값은 다 visit = 0해서 상관은 없었을듯

오답4.(메모리 초과)
start = [(z,x,y) for z in range(h) for x in range(n) for y in range(m) if box[z][x][y] == 1]
que = deque(start)
메모리 초과 -> start 값을 따로 저장하고 que에 담는건 같은 메모리가 두 개
        -> 최악이면 (10^2)^3인 튜플이 2개
-> 3중 for문 돌면서 바로 que에 넣고 visit표기
"""


import sys
from collections import deque


DIRECTION = [(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)]


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(m: int, n: int, h: int, box: list[list[list[int]]], dist: list[list[list[int]]]) -> None:

    que = deque()
    for z in range(h):
        for x in range(n):
            for y in range(m):
                if box[z][x][y] == 1:
                    que.append((z,x,y))
                    dist[z][x][y] = 0

    while que:
        z, x, y = que.popleft()
        for dz, dx, dy in DIRECTION:
            nz, nx, ny = z+dz, x+dx, y+dy
            if not (0 <= nz < h and 0 <= nx < n and 0 <= ny < m):
                continue
            if dist[nz][nx][ny] == -1 and box[nz][nx][ny] == 0:
                que.append((nz, nx, ny))
                dist[nz][nx][ny] = dist[z][x][y] + 1


def solve(m: int, n: int, h: int, box:list[list[list[int]]]) -> int:
    dist = [[[-1] * m for _ in range(n)] for _ in range(h)]
    bfs(m, n, h, box, dist)

    min_day = 0
    for z in range(h):
        for x in range(n):
            for y in range(m):
                if dist[z][x][y] == -1 and box[z][x][y] != -1:
                    return -1
                min_day = max(min_day, dist[z][x][y])
    return min_day


def main() -> None:
    m, n, h = map(int, sys_input().split())
    box =[[[*map(int, sys_input().split())] for _ in range(n)] for _ in range(h)]

    answer: int = solve(m, n, h, box)
    print(answer)


if __name__ == "__main__":
    main()