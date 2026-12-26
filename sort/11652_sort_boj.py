# 11652 카드

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(cards: list[int], n: int) -> int:
    cards.sort()

    cnt = 1
    max_cnt = max_num = 0
    for i in range(1, n):
        if cards[i-1] == cards[i]:
            cnt += 1
        else:
            if max_cnt < cnt:
                max_num = cards[i]
                max_cnt = cnt
                cnt = 1
            else:
                cnt = 1
    return max_num


"""
from collections import Counter

def solve(cards: list[int]) -> int:
    cards.sort()
    count = Counter(cards)
    return count.most_common(1)[0][0]
    
# max()의 key를 사용해도 된다. (max(count, key=count.get))
"""

def main() -> None:
    n = int(sys_input())
    cards = [int(sys_input()) for _ in range(n)]

    answer: int = solve(cards, n)
    print(answer)

if __name__ == "__main__":
    main()