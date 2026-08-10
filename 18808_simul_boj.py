"""
오답1. 코드 내에서 계속 같은 r,c 사용
스티커를 돌린 후에는 r,c가 계속 바뀌므로,
rotate, put_sticker, solve에서 새로운 r, c를 지정해야함

오답2.
for x in range(r):
    for y in range(c):
        if sticker[x][y] == '1':
            if board[x][y] == '0':
                    put_sticker(~)
-> 이 방식은 하나씩만 확인해서 안됨. 스티커 내 모든 셀 확인 필요
-> all 사용해봤지만, 그건 조건 걸기에 제약이 있었음
    -> all(sticker[x][y] == '1' and board[x][y] == '0' for ~ for~)
        -> 스티커 내 모든 셀이 1이어야 함
====
for x in range(r):
    for y in range(c):
        if sticker[x][y] == '1' and board[x][y] == '1':
            sticker_exist = True  # 표시하는 방식으로 바꿈 -> 뒤에는 함수 쓰는거로 바뀌었으나, 어쨋든 if와 bool 활용

if not sticker_exist:
    put_sticker(board,sticker)
    ...


오답3. 스티커가 board 내부를 다 탐색해야 하는데 그러지 못함 ((0,0) 시작점에만 머물러 있었음)
try_stick이라는 함수 새로 생성 -> n-r+1, m-c+1의 범위를 bx, by로 돌아다니며 탐색 _ 실제 stick시도
"""

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def rotate_90(sticker: list[list[str]]) -> list[list[str]]:
    r = len(sticker)
    c = len(sticker[0])

    turned_sticker = [['0']*r for _ in range(c)]
    for x in range(r):
        for y in range(c):
            turned_sticker[y][r-1-x] = sticker[x][y]
    return turned_sticker


def try_sticker(n: int, m: int, board:list[list[str]], sticker: list[list[str]]) -> bool:
    r, c = len(sticker), len(sticker[0])
    for bx in range(n - r + 1):
        for by in range(m - c + 1):
            if put_sticker(board, sticker, bx, by):
                return True
    return False


def put_sticker(board: list[list[str]], sticker: list[list[str]], bx: int, by: int) -> bool:
    r, c = len(sticker), len(sticker[0])
    for x in range(r):
        for y in range(c):
            if sticker[x][y] == '1' and board[x + bx][y + by] == '1':
                return False

    for x in range(r):
        for y in range(c):
            if sticker[x][y] == '1':
                board[x + bx][y + by] = '1'
    return True


def count_sticker_spot(board: list[list[str]]) -> int:
    return sum(1 if val == '1' else 0 for row in board for val in row)


def solve(n: int, m: int, sticker: list[list[str]], board: list[list[str]]) -> None:
    for _ in range(4):
        r, c = len(sticker), len(sticker[0])

        if not (0 <= r <= n and 0 <= c <= m):
            sticker = rotate_90(sticker)
            continue

        if try_sticker(n, m, board, sticker):
            break
        sticker = rotate_90(sticker)


def main() -> None:
    n, m, k = map(int, sys_input().split())
    board = [['0'] * m for _ in range(n)]

    for _ in range(k):
        r, c = map(int, sys_input().split())
        sticker = [sys_input().split() for _ in range(r)] #'~~'.split()하면 결과물이 ['','',..]
        solve(n, m, sticker, board)

    answer: int = count_sticker_spot(board)
    print(answer)


if __name__ == "__main__":
    main()