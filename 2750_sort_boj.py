# 수 정렬하기

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def merge(left: list[int], right: list[int]) -> list[int]:
    merged = []
    l = r = 0
    while l < len(left) and r < len(right):
        if left[l] < right[r]:
            merged.append(left[l])
            l += 1
        else:
            merged.append(right[r])
            r += 1
    merged.extend(left[l:])
    merged.extend(right[r:]) # 슬라이싱 할 때는 값이 있는 범위를 벗어날 수 있음
    return merged

def solve(in_list: list[int]) -> list[int]:
    n = len(in_list)
    if n <= 1:
        return in_list

    mid = n // 2
    left = solve(in_list[:mid])
    right = solve(in_list[mid:])
    merged = merge(left, right)
    return merged


def main() -> None:
    n = int(sys_input())
    in_list = [int(sys_input()) for _ in range(n)]
    answer: list[int] = solve(in_list)
    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()