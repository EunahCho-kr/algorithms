T = int(input())
for test_case in range(1, T+1):
    a, b = map(int, input().split())

    answer = pow(a, b, 10) # (a^b)%10

    if answer == 0:
        print(10)
    else:
        print(answer)