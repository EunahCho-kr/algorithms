# 좌표 정렬
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def merge(a: list[tuple[int, ...]], b: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    merged = []
    a_i = b_i = 0
    while a_i < len(a) and b_i < len(b):
        if a[a_i][0] < b[b_i][0]:
            merged.append(a[a_i])
            a_i += 1
        elif a[a_i][0] == b[b_i][0]:
            if a[a_i][1] < b[b_i][1]:
                merged.append(a[a_i])
                a_i += 1
            else:
                merged.append(b[b_i])
                b_i += 1
        else:
            merged.append(b[b_i])
            b_i += 1

    merged.extend(a[a_i:])
    merged.extend(b[b_i:])
    return merged


def solve(coord_comb: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    n = len(coord_comb)
    if n <= 1:
        return coord_comb

    mid = n // 2
    left = solve(coord_comb[mid:])
    right = solve(coord_comb[:mid])

    merged = merge(left, right)
    return merged

"""
STL 사용
def solve(coords: list[tuple[int, int]]) -> list[str]:
    return [f"{x} {y}" for x, y in sorted(coords)]
"""

def main() -> None:
    n = int(sys_input())
    coord_comb = [tuple(map(int, sys_input().split())) for _ in range(n)]

    answer: list[tuple[int, ...]] = solve(coord_comb)
    for coord in answer:
        print(*coord)


if __name__ == "__main__":
    main()