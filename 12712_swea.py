DIRECTIONS_P = [(1, 0), (0, 1), (-1, 0), (0, -1)]
DIRECTIONS_X = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

T = int(input())
for test_case in range(1, T + 1):
    n, m = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(n)]

    def detect(start, directions):
        flies = 0
        x, y = start
        flies += board[x][y]
        for dx, dy in directions:
            x, y = start
            for _ in range(m - 1):
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < n:
                    flies += board[nx][ny]
                x, y = nx, ny
        return flies

    max_flies = 0
    for i in range(n):
        for j in range(n):
            max_flies = max(max_flies,
                            detect((i, j), DIRECTIONS_P),
                            detect((i, j), DIRECTIONS_X))


    print(f"#{test_case} {max_flies}")