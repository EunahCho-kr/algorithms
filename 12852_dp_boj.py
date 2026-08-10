# 1로 만들기 2
# d[i] = 숫자 i가 1이 되기 위한 최소 연산 횟수
# prev[i] = 숫자 i를 한 번 연산 했을 때 최소 숫자

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(x: int) -> tuple[int, list[int]]:
    d = [0] * (x + 1)
    prev = [0] * (x + 1)

    for i in range(2, x + 1):
        d[i] = d[i - 1] + 1
        prev[i] = i - 1
        if i % 3 == 0 and d[i] > d[i // 3] + 1:
            d[i] = d[i // 3] + 1
            prev[i] = i // 3
        if i % 2 == 0 and d[i] > d[i // 2] + 1:
            d[i] = d[i // 2] + 1
            prev[i] = i // 2

    curr = x
    path = []
    while curr >= 1:
        path.append(curr)
        curr = prev[curr]

    return d[x], path


def main() -> None:
    x = int(sys_input())

    ans_int, ans_list = solve(x)
    print(ans_int)
    print(*ans_list)


if __name__ == "__main__":
    main()