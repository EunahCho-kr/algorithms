import sys


def sys_input() -> str:
    return sys.stdin.readline().rstrip()

def solve(serial: list[str]):
    serial.sort(key = lambda x :(len(x), sum(int(s) for s in x if s.isdigit()), x))


def main() -> None:
    n = int(sys_input())
    serial = [sys_input() for _ in range(n)]

    solve(serial)
    print(*serial, sep = "\n")


if __name__ == "__main__":
    main()