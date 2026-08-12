def solution(numbers):

    n = len(numbers)
    seq = set() # 가능한 숫자 저장용 / 집합 -> 중복으로 카운트 되는 것 막음
    path = [] # backtrack이 이동하고 있는 인덱스 번호 추적용 ex. 1, 2, 3 ..
    is_used = [False] * (n+1) # backtrack이 지나고 있는 위치 추적 ex. true, false, ..

    def backtrack(depth: int, k:int) -> str: # 백트래킹
        if depth == k: # 지정한 깊이 도달 -> return
            tmp = ""
            for p in path: 
                tmp += numbers[p]
            seq.add(int(tmp)) # 숫자로 변환해서 저장 (문자로 저장 시 '11', '011'가 중복 저장)
            return
        
        for i in range(n):
            if not is_used[i]: # 백트랙킹은 지나고 있는 곳을 다시 지날 수 없음
                is_used[i] = True
                path.append(i)
                backtrack(depth + 1, k) # 깊이 + 1
                path.pop()
                is_used[i] = False

    for k in range(1, n + 1): # 길이가 1 ~ k 인 숫자 조합 만들기
        backtrack(0, k)

    cnt = 0
    for num in seq: # 집합에 있는 숫자들 소수면 +1, 아니면 +0
        cnt += find_pn(num)

    return cnt


def find_pn(num: int) -> int:
    if num <= 1: # 0 or 1 -> 소수 아님
        return 0
    
    for d in range(2, num): # 2 ~ (자기자신 - 1) 중 나눠지는 값 있으면 0, 아니면 1 => root(num)까지만 나눠봐도됨 // num ** 0.5
        if num % d == 0:
            return 0
    return 1
                
"""
테스트용
if __name__ == "__main__":
    solution("011")
"""