# 곱셈

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(a: int, b: int, c: int) -> int:
    if b == 0:
        return 1
    half = solve(a, b//2, c)
    remain = (half * half) % c # solve에서 지수를 2로 나누갔으므로 (나머지*나머지)%2로 해당 나머지 확인
    if b % 2 == 0: # 지수가 짝수면 그냥 출력 (a^2n = a^n * a^n)
        return remain
    return (remain * a) % c # 지수가 홀수면 남은 a도 곱해서 나머지 확인 (a^2n+1 = a^n * a^n * a)


def main() -> None:
    a, b, c = map(int, sys_input().split())
    answer: int = solve(a,b,c)
    print(answer)


if __name__ == "__main__":
    main()