"""
[고친거]
1. 반시계 방향 고려하지 말고, 한 방향으로만 계속 돌림
    + 각각 90, 180, 270도 돌려야 하므로,  dir_comb = [0,1,2,3]으로 하고
    각 direction의 수만큼 rotation
    원위치로 돌릴땐 4-direction 만큼 rotation => 최종적으론 board가 360도
2. board 계속 같은거 사용하지 말고, 한 dir_comb마다 new_board만들어서 새로운거 써야됨
3. [나] 왼쪽으로 몰아서 합치고 다시 왼쪽으로 몰고
    [답지] blocks란 리스트에 0이 아닌 값들 다 저장, 저장하면서 앞의 값과 같고 합쳐진적 없는(bool) 값들은 바로 합침
    -> 답지가 연산 수 더 적음
"""

import sys
from itertools import product


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def rotate_clock(n: int, board:list[list[int]]) -> list[list[int]]:
    turned_board = [[0]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            turned_board[y][n-1-x] = board[x][y]
    return turned_board


def move(n: int, board: list[list[int]], direction: int) -> list[list[int]]:
    for _ in range(direction):
        board = rotate_clock(n, board)

    new_board = [[0]*n for _ in range(n)]
    for i, row in enumerate(board):
        blocks = []
        for block in row:
            if blocks and not blocks[-1][1] and blocks[-1][0] == block:
                blocks.append((blocks.pop()[0] + block, True))
            else:
                blocks.append((block, False))
        for j, (block, _) in enumerate(blocks):
            new_board[i][j] = block

    for _ in range(4-direction):
        new_board = rotate_clock(n, new_board)

    return new_board


def solve(n: int, board: list[list[int]]) -> int:
    max_block = 0
    for dir_comb in product(range(4), repeat = 5):
        new_board = [row[:] for row in board]
        for direction in dir_comb:
            new_board = move(n, new_board, direction)

        max_block = max(max_block, max([new_board[x][y] for x in range(n) for y in range(n)]))

    return max_block
"""
[backtrack]
def solve(n: int, board: list[list[int]]) -> int:
    max_block = 0
    def backtrack(depth: int, _board: list[list[int]]) -> None:
        nonlocal max_block
        if depth == 5:
            max_block = max(max_block, max(max(row) for row in _board))
            return
        for direction in range(4):
            new_board = move(n, _board, direction)
            backtrack(depth + 1, new_board)

    backtrack(0, board)
    return max_block        
"""

def main() -> None:
    n = int(sys_input())
    board = [list(map(int, sys_input().split())) for _ in range(n)]

    answer: int = solve(n, board)
    print(answer)


if __name__ == "__main__":
    main()