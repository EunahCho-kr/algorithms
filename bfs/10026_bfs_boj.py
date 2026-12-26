# 적록색약
# 6:25 - 7:20
"""
오답 수정
1. =이어야 하는데 == 사용
2.
    w_board = []
    w_board_lines = ''
    for row in n_board:
        for ch in row:
            if ch == 'G':
                w_board_lines += 'R'
            else:
                w_board_lines += ch
        w_board.append(w_board_lines)
    -> lines가 끝도 없이 길어짐

    w_board = []
    for row in n_board:
        w_board_lines = '' # 여기서 초기화
        for ch in row:
"""
"""
정답코드 : 맨 아래 넣음

def sys_input()
def flood_fill() -> visited 초기값, start값 찾는 이중 for -> cnt += 1
    def bfs() -> (감싸진 함수)flood_fill 내 설정한 값, 변수들 받아서 쓸 수 있음
def solve() -> normal, weak에 대해 각각 flood_fill 실행
def main()

- colors는 flood_fill에서 한번만 실행
- ⭐️⭐️ weak, normal을 bool로 구분 -> weak이라면 bfs에 RG를 set으로 묶어 넣음, normal이면 그냥 따로 (내 코드에선 리스트 내 R을 모두 G로 바꿨는데, 여기선 조건문 하나로 처리 가능)
- 이중 for문을 solve에서 안하고 flood fill에서 실행 -> solve()에서 실행시 중복과 분기가 많아짐 like my code?ㅎ
"""

import sys
from collections import deque


DIRECTIONS = [(0,1),(1,0),(-1,0),(0,-1)]


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def bfs(n: int, start: tuple[int, int], colors: list[list[int]], board: list[str]) -> None:
    que = deque([start])
    colors[start[0]][start[1]] = 1
    cur_color = board[start[0]][start[1]]

    while que:
        x, y = que.popleft()

        for dx, dy in DIRECTIONS:
            nx, ny = x+dx, y+dy
            if not (0 <= nx < n and 0 <= ny < n):
                continue
            if not (colors[nx][ny] == 0 and board[nx][ny] == cur_color):
                continue

            colors[nx][ny] = 1
            que.append((nx, ny))


def solve_normal(n: int, n_board: list[str]) -> int:

    n_colors = [[0]*n for _ in range(n)]
    n_cnt = 0
    for x in range(n):
        for y in range(n):
            if n_colors[x][y] == 0:
                bfs(n, (x,y), n_colors, n_board)
                n_cnt += 1

    return n_cnt


def solve_weak(n: int, n_board: list[str]) -> int:
    w_board = []
    for row in n_board:
        w_board_lines = ''
        for ch in row:
            if ch == 'G':
                w_board_lines += 'R'
            else:
                w_board_lines += ch
        w_board.append(w_board_lines)

    w_colors = [[0] * n for _ in range(n)]

    w_cnt = 0
    for x in range(n):
        for y in range(n):
            if w_colors[x][y] == 0:
                bfs(n, (x, y), w_colors, w_board)
                w_cnt += 1

    return w_cnt


def main() -> None:
    n = int(sys_input())
    n_board = [sys_input() for _ in range(n)]

    normal = solve_normal(n, n_board)
    weak = solve_weak(n, n_board)

    print(normal, weak)


if __name__ == "__main__":
    main()


"""
import sys
from collections import deque


DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def flood_fill(paint: list[str], is_color_blind: bool = False) -> int:
    n = len(paint)
    m = len(paint[0])
    visited = [[False] * m for _ in range(n)]
    cnt = 0

    # 포함 검사시 set의 연산 비용이 가장 적음 -> in 사용시 set이랑 쓰기!
    def bfs(start: tuple[int, int], colors: set[str]) -> None:
        queue = deque([start])
        visited[start[0]][start[1]] = True
        while queue:
            x, y = queue.popleft()
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <=ny < m and paint[nx][ny] in colors and not visited[nx][ny]:
                    visited[nx][ny] = True
                    queue.append((nx, ny))

    for x in range(n):
        for y in range(m):
            if not visited[x][y]:
                curr_color = paint[x][y]
                if is_color_blind and curr_color in "RG":
                    bfs((x, y), {"R", "G"})
                else:
                    bfs((x, y), {curr_color})
                cnt += 1
    return cnt


def solve(paint: list[str]) -> tuple[int, int]:
    normal_cnt = flood_fill(paint)
    color_blind_cnt = flood_fill(paint, is_color_blind=True)
    return normal_cnt, color_blind_cnt


def main() -> None:
    n = int(sys_input())
    paint = [sys_input() for _ in range(n)]

    answer: tuple[int, int] = solve(paint)
    print(f"{answer[0]} {answer[1]}")


if __name__ == "__main__":
    main()
"""