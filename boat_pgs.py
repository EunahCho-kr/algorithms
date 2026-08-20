# programmers 구명보트
# https://school.programmers.co.kr/learn/courses/30/lessons/42885
# 시간 : 1h 15m / 시도 : 5

def solution(people, limit):
    people.sort()
    left = 0
    right = len(people) - 1
    boat = 0
    while left <= right:
        if people[left] + people[right] <= limit:
            left += 1
            right -= 1
            boat += 1
        elif people[right] <= limit:
            right -= 1
            boat += 1
        ## 여기부터 필요없음 -> 몸무게가 더 작은 사람이 보트에 탈 일은 없음 -> 항상 더 무거운 사람한테 우선권
        # elif people[left] <= limit: 
        #     left += 1
        #     boat += 1

    return boat


""" test case 16부터 실패 -> 두 명까지인거 안읽음
def solution(people, limit):
    people.sort()
    n = len(people)
    survived = [False] * n
    boat = 0
    for i in range(n):
        if not survived[i]:
            survived[i] = True
            remain = limit - people[i]
            for j in range(n - 1, i, -1):
                if people[j] <= remain and not survived[j]:
                    survived[j] = True
                    remain -= people[j]
            boat += 1

    return boat
"""