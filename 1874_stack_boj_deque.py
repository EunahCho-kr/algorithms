# deque는 호출 오버헤드가 조금 더 크지만 가독성이 더 좋고 pythonic한 코드
import sys
from collections import deque


def sys_input():
    return sys.stdin.readline().rstrip()


def solve(k: int, seq: list[int]) -> str:

    stack = []
    cmd = []
    seq = deque(seq)
    for i in range(1, k+1):
        stack.append(i)
        cmd.append('+')
        while stack and stack[-1] == seq[0]:
            stack.pop()
            seq.popleft()
            cmd.append('-')

    if seq:
        return "NO"

    return '\n'.join(cmd)


def main() -> None:
    k = int(sys_input())
    seq = [int(sys_input()) for _ in range(k)]
    answer: str = solve(k, seq)

    print(answer)


if __name__ == "__main__":
    main()