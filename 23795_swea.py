DIRECTION = [(1,0), (0,1), (-1,0), (0,-1)]

T = int(input())
for test_case in range(1, T + 1):

    def find_monster(n, board): # 괴물 위치 찾기 -> 좌표 반환
        for x in range(n):
            for y in range(n):
                if board[x][y] == 2:
                    return x, y
                

    def solve(n, board):
        start_x, start_y = find_monster(n, board) # 괴물 위치 초기 좌표로 설정
        for dx, dy in DIRECTION:
            nx, ny = start_x + dx, start_y + dy # 초기 좌표에서 이동한 위치 nx, ny로 설정
            while 0 <= nx < n and 0 <= ny < n: # 이동한 좌표가 board 안에 있는 동안만
                if board[nx][ny] != 0: # 벽 만나면 종료
                    break
                else: # 아니면 1로 바꾸기 
                    board[nx][ny] = 1
                nx += dx
                ny += dy # 같은 방향으로 계속 이동

        cnt = n ** 2 - sum([sum(r) for r in board]) + 1 # 최종 0인 개수 = 전체 칸 - board에 있는 숫자 합 + 1 (괴물은 2이므로)  

        return cnt


    def main():
        n = int(input())
        board = [list(map(int, input().strip().split())) for _ in range(n)]
        ans = solve(n, board)
        print(f"#{test_case} {ans}")


    if __name__ == "__main__":
        main()
