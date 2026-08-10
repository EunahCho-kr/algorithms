T = 10
for test_case in range(1, T+1):
    n = int(input())
    bs = list(map(int, input().split()))

    ans = 0
    for b in range(2, n - 2):
        if bs[b] == max(bs[b-2 : b+3]):
           ans += bs[b] - max(bs[b-2], bs[b-1], bs[b+1], bs[b+2])

    print(f"#{test_case} {ans}")
