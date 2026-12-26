data = list(map(int, input().split()))
target = int(input())

data.sort()
start = 0
end = len(data) - 1

while start <= end:
    med = (start + end) // 2
    if data[med] == target:
        print(med)
        break

    if data[med] > target:
        end = med - 1
    else:
        start = med + 1