T = int(input())
for test_case in range(1, T + 1):

    def find_rotate(m: int, letters: str) -> str: 
        temp = []
        for l in letters: # temp에 한글자씩 추가하며, 조건 충족하는지 확인
            temp.append(l)
            if len(temp) % 2 == 1: # 길이가 홀수인 것만 검사 (짝수인 경우는 같다 해도 회문이 아님)
                if temp[0] == temp[-1]:
                    if len(temp) == m: # 앞 뒤가 같고, 길이가 m이면 출력
                        return ''.join(temp)
                    else: 
                        continue
                else: # 앞 뒤가 다른 경우 맨 앞 삭제
                    temp = temp[1:]

        return 'NONE'


    def main() -> None:
        _, m = map(int, input().rstrip().split())
        letters = input().rstrip()
        ans = find_rotate(m, letters)
        print(f"#{test_case} {ans}")


    if __name__ == "__main__":
        main()