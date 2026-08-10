## 답지 속 코드(맨 아래) : [start, end) 반개방 구간을 사용
## 내가 아래 쓴 코드 : [start, end] 닫힌 구간 사용

# quick_sort

def quick(arr: list[int], start:int, end: int):
    if end <= start: ## 원소의 길이가 0,1일때 멈춤
        return

    pivot = arr[start]
    l, r = start + 1, end

    while True: ## 여기를 l<=r로 두고 풀어도 되나?
        while l <= r and arr[l] < pivot:
            l += 1
        while l <= r and arr[r] > pivot:
            r -= 1
        if l > r: ## 이거 빼도 되지 않나 while l<=r:하면
            break
        arr[r], arr[l] = arr[l], arr[r]

    arr[start], arr[r] = arr[r], arr[start]
    quick(arr, start, r-1) # 여기 다시 생각해보기
    quick(arr, r+1, end)


def solve(arr: list[int]):
    quick(arr, 0, len(arr)-1)


def main() -> None:
    arr = [13, 2, 7, 116, 62, 235, 1, 23, 55, 77]

    solve(arr)
    print(arr)


if __name__ == "__main__":
    main()

"""

def quick_sort(arr: list[int], start: int, end: int):
    if end <= start + 1:
        return

    pivot = arr[start]
    l, r = start + 1, end - 1

    while True:
        while l <= r and arr[l] <= pivot:
            l += 1
        while l <= r and arr[r] >= pivot:
            r -= 1
        if l > r:
            break
        arr[l], arr[r] = arr[r], arr[l]

    arr[start], arr[r] = arr[r], arr[start]
    quick_sort(arr, start, r)
    quick_sort(arr, r + 1, end)


def solve(arr: list[int]) -> list[int]:
    quick_sort(arr, 0, len(arr))
    return arr


def main() -> None:
    arr = [13, 2, 7, 116, 62, 235, 1, 23, 55, 77]

    answer: list[int] = solve(arr)
    print(answer)


if __name__ == "__main__":
    main()
"""