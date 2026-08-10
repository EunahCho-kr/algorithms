from collections import deque


def bfs(board: list[list[int]], start: tuple[int, int]) -> None:
    """
    Perform BFS on a 2D board starting from a given coordinate.

    Args:
        board (list): The 2D board (1: passable cells, 0: represents obstacles).
        start (tuple): Starting coordinate for BFS.
    """
    n = len(board)
    m = len(board[0])
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    start_x, start_y = start

    visited = [[False]*m for _ in range(n)]
    que = deque([(start_x, start_y)])
    visited[start_x][start_y] = True


    while que:
        x, y = que.popleft()
        print(f'({x}, {y}) ->', end ='')

        for dx, dy in directions:
            nx, ny = dx + x, dy + y
            if 0<=nx<n and 0<=ny<m and not visited[nx][ny] and board[nx][ny]:
                visited[nx][ny] = True
                que.append((nx, ny))

    print('')



def main() -> None:
    board = [
        [1, 1, 1, 0, 1, 0, 0, 0, 0, 0],
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [1, 1, 1, 0, 1, 0, 0, 0, 0, 0],
        [1, 1, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]

    start = (0,0)

    bfs(board, start)



if __name__ == "__main__":
    main()