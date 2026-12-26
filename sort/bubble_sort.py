#bubble_sort


def solve(arr: list[int]) -> list[int]:
    n = len(arr)
    for i in range(n):
        for j in range(n - 1 - i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
"""
for j in range(n-1): -> n개 중 앞에서부터 비교하면서 큰 값을 뒤로 보내면 가장 큰 값이 맨 뒤에 있는 것만 확실
for j in range(n-2): -> n-1개 중 큰 값이 맨 뒤
...
for j in range(1): -> 2개 중 큰 값이 맨 뒤 
for j in range(0): 
"""


def main() -> None:
    arr = [13, 2, 7, 116, 62, 235, 1, 23, 55, 77]

    answer: list[int] = solve(arr)
    print(answer)


if __name__ == "__main__":
    main()