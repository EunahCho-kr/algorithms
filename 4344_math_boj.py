T = int(input())
for test_case in range(1, T + 1):
    data = list(map(int, input().split()))
    num = data[0]
    scores = data[1:]

    avg = sum(scores) / num

    c = 0
    for score in scores:
        if score > avg:
            c += 1

    print(f"{c / num * 100 : .3f}%")
