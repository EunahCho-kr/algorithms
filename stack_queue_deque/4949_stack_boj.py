# 11:05 ~ 12:03

import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(sen: str) -> list[str]:
    stack = []
    for letter in sen:
        if letter in ['(','[']:
            stack.append(letter)
        elif letter in [']', ')']:
            if letter == ')' and stack and stack[-1] == '(':
                stack.pop()
            elif letter == ']' and stack and stack[-1] == '[':
                stack.pop()
            else:
                return False

    return not stack


def main() -> None:
    while True:
        sen = sys_input()
        if sen == '.':
            break

        answer: bool = solve(sen)
        print('yes' if answer else 'no')


if __name__ == "__main__":
    main()


# bool 좀 잘 활용하기
# 되도록 받는건 main()으로 빼기
# main에서도 solve를 반복문에 넣어서 저장 없이 input을 넣고 바로 답변을 출력할 수 있음. 유의