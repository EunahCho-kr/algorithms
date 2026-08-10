# dequeue 사용 - C메소드 불러옴

import sys
from collections import deque

def sys_input():
    return sys.stdin.readline().rstrip()


def solve(n: int, k: int) -> str:
    people = deque(list(range(1, n+1)))
    pmt = []
    while people:
        people.rotate(-(k-1))
        pmt.append(str(people.popleft()))

    return '<' + ', '.join(pmt) + '>'


def main() -> None:
    n, k = map(int, sys_input().split())
    answer = solve(n, k)
    print(answer)


if __name__ == "__main__":
    main()


