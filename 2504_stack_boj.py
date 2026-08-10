# 개어려움
import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def solve(string: str) -> int:
    stack = []
    pairs = {
        ')': ('(', 2),
        ']': ('[', 3)
    }

    for ch in string:
        if ch in "([":
            stack.append(ch)

        else:
            if ch not in pairs:
                return 0

            to_be_sum = 0  # 바로 앞에 숫자가 쌓여 있으면 다 합산
            while stack and isinstance(stack[-1], int):
                to_be_sum += stack.pop()

            ch_open, val = pairs[ch] # 현재 닫힌 괄호의 대응되는 열린 괄호 찾음

            if not stack or stack[-1] != ch_open: # 괄호의 타입이 다르거나, 앞에 괄호가 없다면 0
                return 0

            stack.pop() # 열린 괄호 제거

            stack.append(val if not to_be_sum else val*to_be_sum)
            # to_be_sum == 0 이면 단일 괄호 () or [] 이므로 val,
            # 아니면 중첩 괄호로 val * to_be_sum

    # 스택에 문자열 하나라도 포함되어 있으면 0
    if any(isinstance(v, str) for v in stack):
        return 0

    return sum(stack)


def main() -> None:
    string = sys_input()
    answer: int = solve(string)
    print(answer)


if __name__ == "__main__":
    main()


"""
# 틀린거긴 한데,,, 담에 시간 나면 고쳐보기
brackets = input().rstrip()
stack = []
result = 0
tmp = 0

prev_b = ""
for b in brackets:
    if b in "([":
        stack.append(b)
    elif b == ")":
        if prev_b == "(":
            tmp += 2
            stack.pop()
        elif stack[-1] == "(":
            if tmp:
                result += 2 * tmp
                tmp = 0
            else:
                result *= 2
            stack.pop()
    else:
        if prev_b == "[":
            tmp += 3
            stack.pop()
        elif stack[-1] == "[":
            if tmp:
                result += 3 * tmp
                tmp = 0
            else:
                result *= 3
            stack.pop()
    prev_b = b

if stack:
    print(0)
else:
    print(result)

"""