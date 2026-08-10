T = int(input())
for test_case in range(1, T + 1):
    def find_boundaries(n, weights): # 앞 뒤가 다른건 다 경계값 후보
        boundaries = []
        i = 0
        while i < n:
            j = i
            while j < n and weights[i] == weights[j]:
                j += 1
            boundaries.append(j)
            i = j
        return boundaries[:-1]

    
    def solve(n, weights, lo, hi):
        boundaries = find_boundaries(n, weights)
        diff_min = diff = n + 1 # 초기값 설정 (if에 안걸릴 수 있으니 diff 초기값도 설정)
        for i, v_1 in enumerate(boundaries): # 바운더리 중 idx1 후보
            for v_2 in boundaries[i+1:]: # 바운더리[idx1 ~ n] 중 idx2 후보
                n_low = v_1
                n_med = v_2 - v_1
                n_high = n - v_2
                if lo <= n_low <= hi and lo <= n_med <= hi and lo <= n_high <= hi: # 개수 조건 충족 시, diff 구할 수 있음
                    diff = max(n_low, n_med, n_high) - min(n_low, n_med, n_high)
                diff_min = min(diff, diff_min)

        return diff_min


    def main():
        n, lo, hi = map(int, input().strip().split())
        weights = list(map(int, input().strip().split()))
        weights.sort()  
        ans = solve(n, weights, lo, hi) 

        if ans < n + 1: # diff가 변했다(초기값인 n+1이 아니다) = if 문을 거쳤다 = 조건에 맞는 분류가 있었다
            print(f"#{test_case} {ans}")
        else:
            print(f"#{test_case} -1")   

    if __name__ == "__main__":
        main()