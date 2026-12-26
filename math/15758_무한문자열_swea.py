import math
T = int(input())
for test_case in range(1, T+1):
    s, t = input().split()
    lcm = len(s) * len(t) // math.gcd(len(s), len(t))

    s = s * (lcm // len(s))
    t = t * (lcm // len(t))

    ans = 'yes' if s == t else 'no'

    print(f"#{test_case} {ans}")

