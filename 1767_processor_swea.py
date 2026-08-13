DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def find_cores(n, board):
    cores = []
    for x in range(n):
        for y in range(n):
            if board[x][y] == 1:
                cores.append((x, y))
    # print("core 위치 파악 : ", cores)
    return cores


def backtrack(depth, cnt, length, n, cores, board): # cnt : 지금 코어 개수, length: 누적 전선길이
    # print("=" * 10, "depth : ", depth , "=" * 10)
    # print("현재 코어 개수:", cnt, ", 현재 전선 길이:", length)
    global answer, max_core # 최종 전선 길이 (cores 개수 최대인 것 중 최소 길이), 지금까지 core 개수 중 최대

    # 가지치기
    rest = len(cores) - depth  # rest는 이제 연결할 수 있는 코어의 수임

    if cnt + rest < max_core: # 지금 코어 + 더 연결할 수 있는 코어 < 지금까지 코어 개수 중 최대
        return

    
    # 백트래킹 종료 조건
    if depth == len(cores):
        if cnt > max_core:
            max_core = cnt
            answer = length
        elif cnt == max_core:
            answer = min(answer, length)
        return
    
    for dx, dy in DIRECTIONS:
        # print(f"{dx}, {dy} 방향 탐색 시작")
        nx, ny = cores[depth] # 깊이 = 탐색 중인 코어 번호
        flag = False
        tmp = []
        tmp_len = 0
        while -1 <= nx <= n and -1 <= ny <= n:
            nx += dx
            ny += dy
            if nx < 0 or nx >= n or ny < 0 or ny >= n: # 범위 벗어나면 연결 성공된거 
                flag = True
                break
            if board[nx][ny] == 1: # 다른 코어나 전선 있으면 못감
                # print(nx, ny, "충돌")
                break
            
            tmp.append((nx, ny))
        if flag:
            for tx, ty in tmp:
                board[tx][ty] = 1
                tmp_len += 1
                # print(tx, ty, "전선을 연결합니다")
            backtrack(depth + 1, cnt + 1, length + tmp_len,  n, cores, board)
        else:
            backtrack(depth + 1, cnt, length, n, cores, board)
        for tx, ty in tmp: # backtrack에서 나오면서 연결 초기화하기
            board[tx][ty] = 0


def main(test_case):
    global answer, max_core
    answer = 10 ** 9
    max_core = 0
    n = int(input().strip())
    board = [list(map(int, input().strip().split())) for _ in range(n)]

    cores = find_cores(n, board)
    backtrack(0, 0, 0, n, cores, board)
    print(f"#{test_case} {answer}")


if __name__ == "__main__":
    T = int(input())
    for test_case in range(1, T+1):
       main(test_case)


"""
depth=0
├─ 방향1 시도 → depth=1
│   ├─ 방향1 시도 → depth=2
│   │   ├─ 방향1 → depth=3 → ... (계속 내려감)
│   │   ├─ 방향2 → depth=3 → ... (또 내려감)
│   │   ├─ 방향3 → depth=3 → ...
│   │   └─ 방향4 → depth=3 → ...
│   ├─ 방향2 시도 → depth=2
│   │   └─ (또 그 안에서 4방향 × depth=3...)
│   ├─ 방향3 시도 → depth=2 ...
│   └─ 방향4 시도 → depth=2 ...
├─ 방향2 시도 → depth=1 ...
├─ 방향3 시도 → depth=1 ...
└─ 방향4 시도 → depth=1 ...

트리구조
"""