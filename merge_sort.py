# merge_sort


def merge(left: list[int], right: list[int]) -> list[int]:

    merged = []
    l = r = 0
    while l < len(left) and r < len(right):
        if left[l] < right[r]:
            merged.append(left[l])
            l += 1
        else:
            merged.append(right[r])
            r += 1

    merged.extend(left[l:]) # 여기 헷갈렸음
    merged.extend(right[r:])
    return merged


def solve(arr: list[int]) -> list[int]:
    n = len(arr)
    if n == 1:
        return arr

    div = n // 2
    left_list = solve(arr[:div])
    right_list = solve(arr[div:])

    merged_list = merge(left_list, right_list)

    return merged_list


def main() -> None:
    arr = [13, 2, 7, 116, 62, 235, 1, 23, 55, 77]

    answer: list[int] = solve(arr)
    print(answer)


if __name__ == "__main__":
    main()