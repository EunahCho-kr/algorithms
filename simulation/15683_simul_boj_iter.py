import sys
from itertools import product

# itertools product는 데카르트의 곱을 계산
# 두 개 이상의 리스트를 조합해 가능한 모든 경우의 수를 반환함


DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

CCTV_MODES = {
    "1": [[0], [1], [2], [3]],
    "2" : [[0, 2], [1, 3]],
    "3" : [[0, 1], [1, 2], [2, 3], [0, 3]],
    "4" : [[0, 1, 2], [1, 2, 3], [2, 3, 0], [3, 0, 1]]
}

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def mark(x: int, y: int, board: list[list[str]], dir_comb: list[int]) -> list[int]:
    n, m = len(board), len(board[0])
    modified = []

    for d in dir_comb:
        dx, dy = DIRECTIONS[d]
        nx, ny = x, y
        while 0 <= nx < n and 0 <= ny < m and board[nx][ny] != '6':
            if board[nx][ny] == '0':
                board[nx][ny] = '#'
                modified.append((nx, ny))
            nx, ny = nx + dx, ny + dy

    return modified


def unmark(modified: list[int], board: list[list[str]]) -> None:
    for x, y in modified:
        board[x][y] = '0'


def count_blind_spot(board: list[list[str]]) -> int:
    return sum(1 if val == '0' else 0 for row in board for val in row)


def solve(n: int, m: int, board: list[list[str]]) -> int:
    ans = float("int")
    cctv = []
    for x in range(n):
        for y in range(m):
            cctv_mode = board[x][y]
            if cctv_mode == '5':
                _ = mark(x, y, board, CCTV_MODES['5'][0])
            elif cctv_mode in ('1','2','3','4'):
                cctv.append((x, y, cctv_mode))

    mode_lists = [CCTV_MODES[mode] for _, _, mode in cctv]

    for dir_comb in product(*mode_lists):
        modified = []
        for (x, y, _), dirs in zip(cctv, dir_comb):
            modified.extend(mark(x, y, board, dirs))
        ans = min(ans, count_blind_spot(board))
        unmark(modified, board)

    return ans


def main() -> None:
    n, m = map(int, sys_input())
    board = [sys_input().split() for _ in range (n)]

    answer: int = solve(n, m, board)
    print(answer)

if __name__ == "__main__":
    main()