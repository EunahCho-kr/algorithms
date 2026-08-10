"""
내 풀이 - 오름차순 수열을 nums란 리스트로 지정
[for] nums에 1부터 오름차순으로 붙이면서 결과에는 + 입력
[while] '입력받은 리스트의 j번째 요소 = nums 마지막 요소'인 경우 nums 마지막 제거, 결과엔 - 입력
- 마지막에 nums가 다 쓰이지 않았다면 NO => 직관적이지만 시간 손해

게시된 풀이 - 오름차순 수열의 당시 요소를 curr란 수치형으로 지정 -> stack이란 리스트에 저장
[for] 입력받은 리스트에서 한 요소씩 뽑아서 while에 사용
      curr가 당시 리스트 요소보다 크면 stack에서 pop, 결과에 -
[while] curr가 당시 리스트 요소보다 작거나 같으면 stack 리스트에 쌓고 결과에는 +
- 중간에 stack에 값이 없거나, stack 마지막 숫자가 target과 같으면 NO => 시간 아낄 수 있음

"""


import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(k: int, pmt: list[int]) -> list[int|str]:

    nums = []
    cmd = []
    j = 0
    for i in range(1,k+1):
        nums.append(i)
        cmd.append('+')

        while nums[-1] == pmt[j]:
            nums.pop()
            cmd.append('-')
            j += 1

            if not nums: # -> 고칠 수 있을 거 같은디 -> while 조건 옆에 and nums 추가하기
                break

    if nums:
        return ['NO']

    return cmd


def main() -> None:
    k = int(sys_input())
    pmt = []
    for _ in range(k):
        pmt.append(int(sys_input()))

    answer: list[int|str] = solve(k, pmt)
    print(*answer, sep="\n")


if __name__ == "__main__":
    main()


""" 
게시된 풀이

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(sequence: list[int]) -> str:
    stack = []
    ops = []
    curr = 1

    for target in sequence:
        while curr <= target:
            stack.append(curr)
            ops.append("+")
            curr += 1

        if not (stack and stack[-1] == target):
            return "NO"

        stack.pop()
        ops.append("-")

    return "\n".join(ops)


def main() -> None:
    n = int(sys_input())
    sequence = [int(sys_input()) for _ in range(n)]

    answer: str = solve(sequence)
    print(answer)


if __name__ == "__main__":
    main()
"""