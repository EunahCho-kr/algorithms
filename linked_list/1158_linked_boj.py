# 다른풀이 1: Recursion(재귀) : 자기 자신을 다시 참조하고 호출함 ex.재귀함수(함수 내 자기 자신 호출)
# overhead가 상당함 : 본래 작업 말고 추가로 드는 비용이 상당함
# 다른 풀이 2 : linked list 파이썬 level에서 구현 : O(n^k)
# 다른 풀이 3 : deque.rotate C로 구현된 메소드 실행 : O(n^k) -> 더 효율적임

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(n: int, k: int) -> list[int]:
    nums = [i for i in range(1, n + 1)]
    pmt = []
    idx = k-1

    for i in range(n):
        pmt.append(nums.pop(idx))
        idx += k - 1
        if len(nums) > 0:
            idx = idx % len(nums)
    return pmt


def main() -> None:
    n, k = map(int, sys_input().split())

    answer: list[int] = solve(n, k)
    print("<", end = '')
    print(*answer, sep = ', ', end = '')
    print(">", end = '')




if __name__ == "__main__":
    main()
