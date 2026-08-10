# 10808
# 맞음, 아래 더 간결버전 / 시간 줄이기 위해 for문 내 s.count대신 인덱스 활용법 참고
s = input().strip()

len_alp = ord('z')-ord('a')+1
list_r = [0]*len_alp

order = ord('a')
for i in range(len_alp):
    list_r[i] = s.count(chr(order))
    order += 1

for j in list_r:
    print(j, end = ' ')

"""
import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(s: str) -> list[int]:
    alp_lower = [0] * (ord('z') - ord('a') + 1)
    for ch in s:
        alp_lower[ord(ch) - ord('a')] += 1
    return alp_lower # 값을 다른 곳 (호출한 곳)으로 전달


def main() -> None:
    s = sys_input()

    answer: list[int] = solve(s)
    print(*answer) # 전달은 안함. 그냥 화면에 출력하는거임


if __name__ == "__main__":
    main()
"""