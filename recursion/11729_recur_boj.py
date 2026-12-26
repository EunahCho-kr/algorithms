import sys

POLE = {1,2,3}

def sys_input() -> str:
    return sys.stdin.readline().rstrip()


def record_path(src: int, dest: int, n: int, path:list[str]) -> None:
    if n == 1:
        path.append(f"{src} {dest}")
        return

    remain = (POLE - {src, dest}).pop()
    record_path(src, remain, n-1, path)
    path.append(f"{src} {dest}")
    record_path(remain, dest, n-1, path)


def solve(n) -> tuple[int, list[str]]:
    path = []
    record_path(1, 3, n, path)

    return len(path), path


def main() -> None:
    n = int(sys_input())
    answer = solve(n)
    print(answer[0])
    print(*answer[1], sep="\n")


if __name__ == "__main__":
    main()
