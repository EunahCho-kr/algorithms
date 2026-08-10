import sys
from collections import deque


MAX_POSITION = 100000
# 두 명의 자리는 0~100000이고, 그 밖으로도 dx가 나갈 수 있지만,
# 어짜피 그 범위를 넘으면 -1로 하나씩 내려와야함
# 그럴바에 -1을 먼저 여러번 하고 *2를 하는 것이 더 짧은 거리
# -> 바깥 범위는 신경쓰지 말자


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(n: int, k: int) -> int|None:
    dist = [-1]* (MAX_POSITION+1)
    dist[n] = 0
    que = deque([n])

    while que:
        x = que.popleft()
        if x == k:
            return dist[x]

        for nx in (x+1, x-1, x*2):
            if 0 <= nx <= MAX_POSITION and dist[nx] == -1:
                dist[nx] = dist[x] + 1
                que.append(nx)

    return None


def main() -> None:
    n, k = map(int, sys_input().split())
    answer = bfs(n, k)

    print(answer)


if __name__ == "__main__":
    main()
