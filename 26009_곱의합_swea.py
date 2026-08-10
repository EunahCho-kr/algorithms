MOD = 998244353
T = int(input())
for test_case in range(1, T+1):
    a, b, c = map(int, input().split())

    A = a * (a + 1) // 2
    B = b * (b + 1) // 2
    C = c * (c + 1) // 2
    ans = (C * (A * B) % MOD) % MOD

    print(ans)