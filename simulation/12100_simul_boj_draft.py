### 왼쪽으로 이동하는 거만 구현하고 판 돌려가며 연산하기
# 이야호 성공!
# -> 맞긴한데, 비효율적인 동작들 답지보고 수정 -> 12100_simul_baek_modified.py 파일 확인
# + solve에 그냥 board를 쓴 게 문제가 될 수도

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


def rotate_counter_clock(n: int, board:list[list[int]]) -> list[list[int]]:
    turned_board = [[0]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            turned_board[n-1-y][x] = board[x][y]
    return turned_board


def move_left_end(n: int, board: list[list[int]]) -> None:
    for x in range(n):
        for y in range(n-1):
            if board[x][y] == 0:
                board[x][y], board[x][y+1] = board[x][y+1], board[x][y]


def combine(n: int, board: list[list[int]]) -> None:
    for x in range(n):
        for y in range(n-1):
            if board[x][y] == board[x][y+1]:
                board[x][y] *= 2
                board[x][y+1] = 0


def solve(n:int, board: list[list[int]]) -> int:
    max_block = 0
    # 여기가 좀 문제였음, new_board로 복사한 후 실행해야 매 실행에서 처음의 보드로 실행할 수 있는데, 난 걍 똑같은 board를 써버림
    for case in product(['up','down','left','right'], repeat = 5):
        for way in case:
            if way == 'up':
                board = rotate_clock(n, board)
                move_left_end(n, board)
                combine(n, board)
                move_left_end(n, board)
                board = rotate_counter_clock(n, board)

            if way == 'down':
                board = rotate_counter_clock(n, board)
                move_left_end(n, board)
                combine(n, board)
                move_left_end(n, board)
                board = rotate_clock(n, board)

            if way == 'right':
                board = rotate_counter_clock(n, rotate_counter_clock(n, board))
                move_left_end(n, board)
                combine(n, board)
                move_left_end(n, board)
                board = rotate_clock(n, rotate_clock(n, board))

            if way == 'left':
                move_left_end(n, board)
                combine(n, board)
                move_left_end(n, board)

        for x in range(n):
            for y in range(n):
                max_block = max(max_block, board[x][y])

    return max_block


def main() -> None:
    n = int(sys_input())
    board = [list(map(int, sys_input().split())) for _ in range(n)]

    answer: int = solve(n, board)
    print(answer)


if __name__ == "__main__":
    main()