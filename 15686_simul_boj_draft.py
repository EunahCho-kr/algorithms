# 이얏호 성공

"""
오답1. combinations 값 잘못 꺼내 씀
    for x, y in combinations(ch_coord, len(ch_coord) - m):
        new_map = [row[:] for row in city_map]
        new_map[x][y] = '0'

    ==> combination 값은 아래와 같이 출력됨
    >> list(combinations([(1,2),(2,2),(4,4)], 1))
        [((1, 2),), ((2, 2),), ((4, 4),)]
    >> list(combinations([(1,2),(2,2),(4,4)], 2))
        [((1, 2), (2, 2)), ((1, 2), (4, 4)), ((2, 2), (4, 4))]

    ==> 따라서 for문 하나 더 써줘야함
        for close_coord in combinations(ch_coord, len(ch_coord) - m):
            new_map = [row[:] for row in city_map]
            if close_coord:  # 폐업하는 가게가 없는 경우도 있음
                for x, y in close_coord:
                    new_map[x][y] = '0'

오답2. bfs에서 처음에 dist array안만들고 숫자로만 해결하려함
        -> 그 전 값에 해당하는 거리가 뭔지 모르니 안됨 -> array 꼭 만들기
    & 아래;; 정신차려
    while que:
        x, y = que.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
         ...
            else:
                dist[nx][ny] = dist[x][y] + 1
                que.append((x, y)) #### 여기 이거 말고 nx, ny 해야됨
    return 0
"""

"""
bfs 안쓰고, map 안바꾸고 실행할 수 있음 -> 15686_simul_baek_modified.py 확인
"""

import sys
from itertools import combinations
from collections import deque


DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def sys_input() -> str:
    return sys.stdin.readline().rstrip()

def find_location(n: int, city_map: list[list[str]], what: str) -> list[tuple[int, int]]:
    coord = []
    for x in range(n):
        for y in range(n):
            if city_map[x][y] == what:
                coord.append((x, y))
    return coord


def find_dist(n: int, new_map: list[list[str]], start:tuple[int, int]) -> int|None:
    que = deque([start])
    dist = [[0]*n for _ in range(n)]

    while que:
        x, y = que.popleft()
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < n and 0 <= ny < n):
                continue
            if new_map[nx][ny] == '2':
                dist[nx][ny] = dist[x][y] + 1
                return dist[nx][ny]
            else:
                dist[nx][ny] = dist[x][y] + 1
                que.append((nx, ny))
    return 0


def solve(n:int, m: int, city_map: list[list[str]]) -> int:
    ch_coord = find_location(n, city_map, '2')
    ho_coord = find_location(n, city_map, '1')
    min_dist = 2*n
    for close_coord in combinations(ch_coord, len(ch_coord) - m):
        new_map = [row[:] for row in city_map]
        if close_coord:
            for x, y in close_coord:
                new_map[x][y] = '0'
        dist = 0
        for start in ho_coord:
            dist += find_dist(n, new_map, start)
        min_dist = min(dist, min_dist)
    return min_dist


def main() -> None:
    n, m = map(int, sys_input().split())
    city_map = [sys_input().split() for _ in range(n)]

    answer: int = solve(n, m, city_map)
    print(answer)


if __name__ == "__main__":
    main()