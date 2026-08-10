"""
앗싱,, swea는 함수에 데이터 타입 쓰지 말기,,;; 메모리에러남 
"""


def solve(n, a_list, b_list):
    cnt = 0
    for i in range(n):
        if a_list[i] != b_list[i]: # a, b가 다른 숫자를 가진 부분에서 멈춤
            cnt += 1 # 스위치 한 번 누를거
            for j in range(i, n): 
                a_list[j] = 1 - a_list[j] # 바뀐 스위치 적용 (0->1, 1->0)
    return cnt

T = int(input())
for test_case in range(1, T + 1):
    n = int(input())
    a_list = list(map(int, input().split()))
    b_list = list(map(int, input().split()))

    ans = solve(n, a_list, b_list)
    print(f"#{test_case} {ans}")
  