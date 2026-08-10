
"""
오답1.(바보야 정신차려)
if board[nx][ny] != '#' and fire_dist == 0:
 -> if board[nx][ny] != '#' and fire_dist[nx][ny] == -1:


오답3. 불이 안난 경우
기존엔 앞 조건만 있었는데, fire dist의 초기값(-1)에서도 상근이는 앞으로 갈 수 있음 -> 뒤 조건 추가
if sang_dist[nx][ny] < fire_dist[nx][ny] or fire_dist[nx][ny] == -1:
       sang_dist[nx][ny] = sang_dist[x][y] + 1
       que.append((nx, ny))


오답4. 값 지정 전, 조건으로 사용
기존(오답3)에서 코드 : sang_dist[nx][ny] 값과 비교 -> 아직 값이 들어오기 전이라 비교하면 안됨!!
    -> nt라는 변수로 거리를 따로 설정함
for dx, dy in DIRECTIONS:
    nx, ny = x+dx, y+dy
    nt = sang_dist[x][y] + 1
    ...
    if nt < fire_dist[nx][ny] or fire_dist[nx][ny] == -1:
        sang_dist[nx][ny] = nt + 1
        ...

오답5. 쓸데없는 조건 추가하지 않기 ⭐⭐⭐
if (x in [0, h - 1]) or (y in [0, w - 1]):
    return nt --> 이거 쓸데 없는 함수!!

for dx, dy in DIRECTIONS:
    ...
    if not (0 <= nx < h and 0 <= ny < w):  --> 이렇게 범위를 벗어났다는 것이, 상근이가 끝까지 갔다는 증거
        return nt

"""

import sys
from collections import deque


DIRECTIONS = [(0,1),(1,0),(-1,0),(0,-1)]

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def fire_bfs(w:int, h:int, board:list[str], fire_dist:list[list[int]]) -> None:
    que = deque()
    for x in range(h):
        for y in range(w):
            if board[x][y] == '*':
                que.append((x,y))
                fire_dist[x][y] = 0

    while que:
        x, y = que.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            if not (0 <= nx < h and 0 <= ny < w):
                continue
            if board[nx][ny] != '#' and fire_dist[nx][ny] == -1:
                fire_dist[nx][ny] = fire_dist[x][y] + 1
                que.append((nx, ny))


def sang_bfs(w:int, h:int, board:list[str], sang_dist:list[list[int]], sang_start:list[tuple[int,int]], fire_dist:list[list[int]]) -> int|str:
    que = deque(sang_start)
    sang_dist[sang_start[0][0]][sang_start[0][1]] = 0

    while que:
        x, y = que.popleft()

        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            nt = sang_dist[x][y] + 1
            if not (0 <= nx < h and 0 <= ny < w):
                return nt
            if board[nx][ny] == '#' or sang_dist[nx][ny] != -1:
                continue
            if nt < fire_dist[nx][ny] or fire_dist[nx][ny] == -1:
                sang_dist[nx][ny] = nt
                que.append((nx, ny))

    return -1


def solve(w: int, h: int, board: list[str]) -> int:
    fire_dist = [[-1]*w for _ in range(h)]
    fire_bfs(w, h, board, fire_dist)

    sang_dist = [[-1]*w for _ in range(h)]
    sang_start = [(x, y) for x in range(h) for y in range(w) if board[x][y] == '@']
    min_time = sang_bfs(w, h, board, sang_dist, sang_start, fire_dist)

    return min_time if min_time != -1 else 'IMPOSSIBLE'


def main() -> None:
    t = int(sys_input())
    answer = []
    for _ in range(t):
        w, h = map(int, sys_input().split())
        board = [sys_input() for _ in range(h)]
        answer.append(solve(w, h, board))

    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()