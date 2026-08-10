# 1475
# 맞음, 더 간략 버전 아래에 (math모듈, count없이 더 빠르게 푸는 방법)
import sys
import math

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def get_list(s: str) -> list[int]:
    list_nums = [s.count(f'{i}') for i in range(10)] # count 함수는 호출마다 문자열을 다 읽음 -> 시간복잡도 올라감
    list_nums[6] = list_nums[9] = math.ceil((list_nums[6] + list_nums[9]) / 2) # 복잡한 계산은 밖으로 한 번 빼주기

    return list_nums


def find_max(list_nums: list[int]) -> int:
    result = max(list_nums)
    return result   # 위에 함수랑 합치기


def main() -> None:
    s = sys_input()
    list_nums = get_list(s)
    result = find_max(list_nums)
    print(result)

if __name__ == "__main__":
    main()

"""
정돈된 코드

import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()
    
    
def solve(s: str) -> int:
    num = [0] * 10
    for num in s:
        num_list[int(s)] += 1 # count 보다 시간 복잡도가 작은 방식

    duplicated_cnt = (num_list[6] + num_list[9] + 1) // 2
    num_list[6] = num_list[9] = duplicated_cnt    # math 모듈 불러오는 시간도 아껴보기
    
    return max(num_list) ### 여기 이렇게 합칠 수 있음!!!
    
    
def main() -> None:
    s = sys_input()
    answer: int = solve(s)
    
    print(answer)
    
    
if __name__ == "__main__":
    main()

"""
