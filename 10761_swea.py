T = int(input())
for test_case in range(1, T + 1):

    def solve(b_list, o_list):

        sec = 0

        b_accum =[]
        for i in range(len(b_list)):
            if i == 0:
                b_accum.append(abs(b_list[i] -1) + 1 + sum(b_accum))
            else:
                b_accum.append(abs(b_list[i] - b_list[i-1]) + 1 + sum(b_accum))

        o_accum =[]
        for i in range(len(o_list)):
            if i == 0:
                o_accum.append(abs(o_list[i] - 1) + 1 + sum(o_accum))
            else:
                o_accum.append(abs(o_list[i] - o_list[i-1]) + 1 + sum(o_accum))

        for i in b_accum:
            if i in o_accum:
                sec += 1

        for i in o_accum:
            if i in b_accum:
                sec += 1
                
        b_accum = b_accum if b_accum else [0]
        o_accum = o_accum if o_accum else [0]

        sec = sec + max(max(b_accum), max(o_accum))
     
        return sec


    def main():
        t = list(input().strip().split())
        _ = int(t[0])
        b_list = []
        o_list = []

        prev_i = 0
        for i in t[1:]:
            if prev_i == "B":
                b_list.append(int(i))
            elif prev_i == "O":
                o_list.append(int(i))
            prev_i = i

        ans = solve(b_list, o_list)
        print(f"#{test_case} {ans}")


    if __name__ == "__main__":
        main()

