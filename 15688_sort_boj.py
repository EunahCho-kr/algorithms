import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(get: list[int]) -> list[int]:
    limit = 2 * (10 ** 6) + 2
    count = [0]*limit
    for num in get:
        count[num] += 1

    final = []
    for num, cnt in enumerate(count[limit//2:]):
        for _ in range(cnt):
            num_minus = num - (limit // 2)
            final.append(num_minus)

    for num, cnt in enumerate(count[:limit//2]):
        for _ in range(cnt):
            final.append(num)

    return final

"""
for i in range(1000001):
    for _ in range(answer[i]):
        print(i)
"""

def main() -> None:
    n = int(sys_input())
    get = [int(sys_input()) for _ in range(n)]

    answer: list[int] = solve(get)
    print(*answer, sep = "\n")


if __name__ == "__main__":
    main()