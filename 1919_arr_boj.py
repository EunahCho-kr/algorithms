# 1919 애너그램 만들기
import sys
from collections import Counter

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(w1: str, w2: str) -> int:
    w1_c = Counter(w1)
    w2_c = Counter(w2)

    count = 0
    w1_w2_comp = list(set(w1 + w2))

    for i in w1_w2_comp:
        val1 = w1_c.get(i, 0)
        val2 = w2_c.get(i, 0)
        if val1 == val2:
            count += val1
        elif (val1 > 0) and (val2 > 0):
            count += min(val1, val2)

    result = len(w1+w2) - (2 * count)
    return result


def main() -> None:
    w1 = sys_input()
    w2 = sys_input()
    result = solve(w1, w2)

    print(result)


if __name__ == "__main__":
    main()

"""
import sys
from collections import Counter


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(s1: str, s2: str) -> int:
    s1_count = Counter(s1)
    s2_count = Counter(s2)
    return sum((s1_count - s2_count).values()) + sum((s2_count - s1_count).values())
    # 원래의 dict는 사칙연산이 안되지만 counter로 생성된 객체에선 됨


def main() -> None:
    s1 = sys_input()
    s2 = sys_input()

    answer: int = solve(s1, s2)
    print(answer)


if __name__ == "__main__":
    main()
"""

"""
Counter 없는 ver
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(s1: str, s2: str) -> int:
    s1_dict, s2_dict = {}, {}

    for ch in s1:
        s1_dict[ch] = s1_dict.get(ch, 0) + 1
    for ch in s2:
        s2_dict[ch] = s2_dict.get(ch, 0) + 1

    keys = set(s1_dict) | set(s2_dict)
    return sum(abs(s1_dict.get(ch, 0) - s2_dict.get(ch, 0)) for ch in keys)


def main() -> None:
    s1 = sys_input()
    s2 = sys_input()

    answer: int = solve(s1, s2)
    print(answer)


if __name__ == "__main__":
    main()
"""

"""
word1 = input().rstrip()
word2 = input().rstrip()

a = [0] * 26
b = a[:]

for i in word1:
    a[ord[i] - 97] += 1

for j in word2:
    b[ord[j] - 97] += 1

ans = 0
for k in range(26):
    ans += abs(a[k] - b[k])

print(ans)
"""