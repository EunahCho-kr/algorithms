## 어렵다....
def solve(lst, N):
    time = 0
    # {'로봇 이름' : [로봇 위치, 최근 버튼 누르기까지 시간] ...
    robots = {'B': [1, 0], 'O': [1, 0]}
    for i in range(1, len(lst) - 1, 2):
        time_gap = abs(time - robots[lst[i]][1])
        location_gap = abs(int(lst[i+1]) - robots[lst[i]][0])
        if time_gap >= location_gap: # time gap이 더 큰 경우, 다른 로봇이 움직이는 동안 움직일 수 있음 (주어진 시간 내에 이동해 있음)
            time += 1 # 누르는 시간만
        else: # location gap이 더 크면, 다른 로봇이 움직인 후에도 또 움직여야됨
            time += (location_gap - time_gap) + 1
        robots[lst[i]] = [int(lst[i+1]), time] # 딕셔너리 업뎃
    return time


def main(test_case):
    lst = list(input().strip().split())
    N = int(lst[0])
    ans = solve(lst, N)
    print(f"#{test_case} {ans}")


if __name__ == "__main__":
    T = int(input())
    for test_case in range(1, T+1):
        main(test_case)

