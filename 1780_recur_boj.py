# divide 함수 코드 어려웠음

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def divide(n:int, paper:list[list[int]]) -> list[list[list[int]]]:
    sub_papers = [[] for _ in range(9)]
    sub_n = n // 3
    for i, row in enumerate(paper):
        base_idx = (i // sub_n) * 3
        sub_papers[base_idx].append(row[:sub_n])
        sub_papers[base_idx + 1].append(row[sub_n:2*sub_n])
        sub_papers[base_idx + 2].append(row[2*sub_n:])
    return sub_papers


def solve(n: int, paper:list[list[int]], cnt: list[int]) -> None:
    now_color = paper[0][0]
    if n == 1:
        cnt[now_color] += 1
        return

    all_same = all(paper[i][j] == now_color for i in range(n) for j in range(n))

    if all_same:
        cnt[now_color] += n*n
        return
    else:
        for sub_paper in divide(n, paper):
            solve(n//3, sub_paper, cnt)


def main() -> None:
    n = int(sys_input())
    paper = []
    for _ in range(n):
        paper.append(list(map(int, sys_input().split())))

    cnt = [0, 0, 0]
    solve(n, paper, cnt)
    print(cnt[-1])
    print(cnt[0])
    print(cnt[1])


if __name__ == "__main__":
    main()