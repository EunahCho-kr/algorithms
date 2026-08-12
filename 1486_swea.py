from itertools import combinations

T = int(input())
for test_case in range(1, T + 1):
    n, b = map(int, input().split())
    h = list(map(int, input().split()))

    best = float('inf')
    for i in range(1, n + 1):
        for case in combinations(h, i):
            total = sum(case)
            if total >= b:
                best = min(best, total)

    print(f"#{test_case} {best - b}")


"""T = int(input())
for test_case in range(1, T+1):
    n, b = map(int, input().split())
    h = list(map(int, input().split()))

    best = float('inf')
    for case in range(1 << n):
        total = 0
        for i in range(n):
            if case & (1 << i):
                total += h[i]
        if total >= b:
            best = min(best, total)

    print(f"#{test_case} {best - b}")

"""

