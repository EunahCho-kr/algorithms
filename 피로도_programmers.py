def solution(k, dungeons):
    n = len(dungeons)

    path = []
    seq = []
    is_used = [False] * (n+1)
    def backtrack(depth: int): # 백트랙킹 -> 순열로 가능한 경우들 seq에 저장
        if depth == n:
            seq.append("".join(map(str, path)))
            return

        for i in range(n):
            if not is_used[i]:
                is_used[i] = True
                path.append(i)
                backtrack(depth + 1)
                path.pop()
                is_used[i] = False

    backtrack(0)

    answer = explore_dungeons(k, seq, dungeons)
    return answer


def explore_dungeons(k: int, seq: list[str], dungeons: list[list[int]]) -> int:

    max_cnt = 0
    for s in seq: # 가능한 경우 중 하나 꺼냄 ex. '012'
        cnt = 0 # cnt, tired 초기화 위치 주의 !!
        tired = k
        for i in s: # '012' -> '0', '1', '2'로 탐색
            i = int(i)
            if tired >= dungeons[i][0]:
                tired -= dungeons[i][1]
                cnt += 1 # 하나 지날때마다 cnt += 1
            else:
                break

        max_cnt = max(cnt, max_cnt) # 최대값

    return max_cnt


# 테스트용
# if __name__ == "__main__":
#     solution(80, [[80,20],[50,40],[30,10]])