import sys

def sys_input() -> str:
    return sys.stdin.readline().rstrip()

def main() -> None:
    print("수행하고 싶은 계산을 작성하세요. (작성 예시 : 4 * 5)\n사용 기호 : 덧셈 +, 뺄셈 -, 곱셈 *, 나눗셈 / \n* 작성 시 주의 사항 : 숫자와 기호 사이에 띄어쓰기 필수 ")
    x, op, y = sys_input().split()
    x, y = int(x), int(y)

    if op == '+':
        print(f'🧚🏻‍♀️ {x} ➕ {y} 🟰 {x+y} 🧚🏻‍♀️')
    elif op == '-':
        print(f'🧚🏻‍♀️ {x} ➖ {y} 🟰 {x-y} 🧚🏻‍♀️')
    elif op == '/':
        print(f'🧚🏻‍♀️ {x} ➗ {y} 🟰 {x/y} 🧚🏻‍♀️')
    else:
        print(f'🧚🏻‍♀️ {x} ✖️{y} 🟰 {x*y} 🧚🏻‍♀️')

if __name__ == "__main__":
    main()