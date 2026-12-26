# 15683 감시 draft 수정 ver

import sys


DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)] # 상 우 하 좌 / 사실 깃에선 [(-1, 0), (0, 1), (1, 0), (0, -1)]를 상우하좌로 했는데 왜지

CCTV_MODES = {
    "1": [[0], [1], [2], [3]],
    "2": [[0, 2], [1, 3]],
    "3": [[0, 1], [1, 2], [2, 3], [3, 0]],
    "4": [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]],
    "5": [[0, 1, 2, 3]]
} # '상 우 하 좌'를 각각 0 1 2 3으로 생각


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def mark(board: list[list[str]], x:int, y:int, dir_comb:list[int]) -> list[tuple[int, int]]:
    """
    해당 좌표 (x, y)와 CCTV_MODES에서 각 cctv번호에 해당하는 key list 중 한 리스트를 dir_comb로 받음
    -> dir_comb에 있는 list값들 방향으로 색칠 (한 방향으로 다 색칠 -> 다음 방향으로 다 색칠...)
    -> 색칠하면서 지나간 모든 좌표 modified에 저장 -> return
    """
    n, m = len(board), len(board[0])
    modified = []
    for d in dir_comb:
        dx, dy = DIRECTIONS[d]
        nx, ny = x, y
        while 0 <= nx < n and 0 <= ny < m and board[nx][ny] != '6':
            if board[nx][ny] == "0":
                board[nx][ny] = "#"
                modified.append((nx, ny))
            nx, ny = nx + dx, ny + dy
    return modified


def unmark(board: list[list[str]], modified: list[tuple[int, int]]) -> None:
    """
    mark에서 지났던 모든 좌표 (modified)의 값 다시 0으로
    -> mark에서 지났던 모든 방향에 대해서 한번에만 돌릴 수 있음
    """
    for x,y in modified:
        board[x][y] = '0'


def count_blind_spots(board: list[list[str]]) -> int:
    """
    board에서 0인 구역 넓이 구함
    """
    return sum(1 if val == '0' else 0 for row in board for val in row)


def solve(n: int, m: int, board: list[list[str]]) -> int:
    """
    board 돌면서 cctv5는 미리 처리, 1-4는 cctv[]에 저장
    """
    ans = float("inf") # 무한대의 수라는 뜻
    cctv = []
    for x in range(n):
        for y in range(m):
            cctv_mode = board[x][y]
            if cctv_mode == '5':
                _ = mark(board, x, y, CCTV_MODES["5"][0])
            elif cctv_mode in ("1","2","3","4"):
                cctv.append((x, y, cctv_mode))

    def backtrack(i: int, _board: list[list[str]]) -> None:
        """
        backtracking으로 1,2,3,4 cctv의 경우를 모두 돌아보고 최소값 출력
        backtrack -> 재귀로 들어가기 전, 방향에 맞춰 색칠하고 나올 때 색칠한거 다시 지움
        """
        nonlocal ans
        if i == len(cctv):
            ans = min(ans, count_blind_spots(_board))
            return

        x, y, cctv_mode = cctv[i]
        for dir_comb in CCTV_MODES[cctv_mode]:
            modified = mark(_board, x, y, dir_comb)
            backtrack(i+1, _board)
            unmark(_board, modified) # backtracking 재귀에서 나올때 색칠한 값 지우기 / 이러면 매번 board를 copy하지 않아도됨

    backtrack(0, board)
    return ans


def main() -> None:
    n, m = map(int, sys_input().split())
    board = [sys_input.split() for _ in range(n)]

    answer: int = solve(n, m, board)
    print(answer)


if __name__ == "__main__":
    main()