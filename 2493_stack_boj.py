# 탑 풀이 시작 4:00
# 1차 풀이 5:30 -> 출력 초과
# 2차 풀이 -> 포기 어려움
# https://github.com/hanXen/basic-algo-lecture-python/blob/main/0x05.%20stack/2493번.%20탑/solve.py
# 위 링크 보고 다시 고쳐보고 있었음 ~ -> 백준엔 업로드 하지 말기 (나중에 다시 풀 용)
"""
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, heights: list[int]) -> list[int]:
    stack = []
    receivers = [0]*n

    for idx in range(n-1, -1, -1):
        while stack and heights[idx] > heights[stack[-1]]:
            prev_idx = stack.pop()
            receivers[prev_idx] = idx+1
        stack.append(idx)

    return receivers


def main() -> None:
    n = int(sys_input())
    heights = list(map(int, sys_input().split()))
    answer: list[int] = solve(n, heights)
    print(*answer)


if __name__ == "__main__":
    main()



"""





# 시간 복잡도 O(N^2)
n = int(input().rstrip())
buildings = list(map(int, input().rstrip().split()))
received = [0] * n

for i in range(n - 1, -1, -1):
    for j in range(i - 1, -1, -1):
        if buildings[i] < buildings[j]:
            received[i] = j + 1
            break

print(*received)
