import sys
from itertools import combinations


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def find_location(n: int, city_map: list[list[str]], what: str) -> list[tuple[int, int]]:
    """
    what : house '1' / chicken '2' 입력해서 지도 내 모든 좌표 한번에 받음
    """
    coord = []
    for x in range(n):
        for y in range(n):
            if city_map[x][y] == what:
                coord.append((x, y))
    return coord


def get_dist(house: tuple[int, int], chickens: tuple[tuple[int, int], ...]) -> int:
    """
    모든 치킨 가게와 한 집의 거리 중 최소값 출력
    """
    return min((abs(house[0] - chicken[0]) + abs(house[1] - chicken[1])) for chicken in chickens)


def solve(n:int, m: int, city_map: list[list[str]]) -> int:
    chickens = find_location(n, city_map, '2')
    houses = find_location(n, city_map, '1')

    min_dist = float('inf')
    for survive_chickens in combinations(chickens, m):
        dist = sum(get_dist(house, survive_chickens) for house in houses)
        # get_dist에서 한 집에서 어느 치킨집의 최소 거리 출력
        # -> 이를 모든 house에 대해 실행 -> 그 중 최소값 출력
        min_dist = min(min_dist, dist)
    return min_dist


def main() -> None:
    n, m = map(int, sys_input().split())
    city_map = [sys_input().split() for _ in range(n)]

    answer: int = solve(n, m, city_map)
    print(answer)


if __name__ == "__main__":
    main()