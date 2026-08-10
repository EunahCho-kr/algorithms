# 1차 : 6:40pm ~ 7:37 시간초과 ㅜ
# 2차: ~ 8:17pm 골드는 어려움 ;;;; 답지 봤
# 나중에 다시 풀어보기 ~~

import sys
from collections import deque


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(funct: str, arr: deque[str]) -> list[str]|str:
    reversed_flag = False

    for func in funct:
        if func == 'R':
            reversed_flag = not reversed_flag
        elif func == 'D':
            if not arr:
                return 'error' # 리턴하면 그냥 끝임 -> 이거 잘 활용해보기
            else:
                if reversed_flag:
                    arr.pop()
                else:
                    arr.popleft()

    if reversed_flag:
        arr.reverse()

    return list(arr)



def main() -> None:
    t = int(sys_input())
    answer = []
    for _ in range(t):
        funct = sys_input()
        _ = sys_input()
        arr_s = sys_input()[1:-1]
        arr = deque(arr_s.split(',')) if arr_s else deque()
        answer.append(solve(funct, arr))

    print(*answer, sep="\n")


if __name__ == "__main__":
    main()