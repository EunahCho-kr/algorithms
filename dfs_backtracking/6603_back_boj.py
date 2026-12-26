# 백준 6603 로또
"""
고친거 1.
if not is_used[idx] and now and num < now[-1]: (틀린)
--> 맨 뒤 조건만 넣었을때 index error여서 now도 넣었는데, 이러면 초기 now=[]일때 반복문에 진입 못함

if not is_used[idx]: (맞은)
    if now and num < now[-1]:
        continue

고친거 2.
result = []
    def backtrack():
        if ~~
            result.append(now)
            --> result.append(' '.join(map(str,now)))
            now가 pop될 때 result 속 append했던 now도 같이 사라짐


고치면 좋을거?
탐색을 앞 뒤로 돌아가며 해야할땐 is_used가 필요했지만, 지금은 뒤로 더 붙을지 말지만 궁금함
-> 뒤에 있는 애들은 어쩌피 쓰였던 애들이 아니라서 다 False임
-> is_used 있을 필요 없다!
"""

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(k: int, lotto_nums: list[int]) -> list[str]:
    result = []
    now = []
    is_used = [False] * k # 헉 짜피 뒤로만 탐색하니까 이거 필요 없음!!!

    def backtrack(depth: int) -> None:
        if depth == 6:
            result.append(' '.join(map(str,now))) # !! 출력 방식 유념
            return

        for idx, num in enumerate(lotto_nums):
            if not is_used[idx]:
                if now and num < now[-1]:
                    continue
                now.append(num)
                is_used[idx] = True
                backtrack(depth + 1)
                now.pop()
                is_used[idx] = False

    backtrack(0)

    return result


def main() -> None:
    answer_arr = []
    while True:
        lotto = list(map(int, sys_input().split()))

        if lotto == [0]:
            break

        k = lotto[0]
        lotto_nums = lotto[1:]
        answer_arr.append(solve(k, lotto_nums))

    for answer_list in answer_arr:
        print(*answer_list, sep = "\n")
        print()


if __name__ == "__main__":
    main()

