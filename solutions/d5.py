import math

from helpers.setup import load_data, parse_args

DAY = 5

def register_append(A):
    def m_apnd(input):
        return input * 10 + A
    return m_apnd

def register_mult(A):
    def m_mult(input):
        return input * A
    return m_mult

def register_divd(A):
    def m_divd(input):
        return input // A
    return m_divd

def register_override(A, B):
    def m_ovrd(input):
        output = [char for char in str(input)]
        for idx, char in enumerate(str(input)):
            if char == str(A):
                output[idx] = str(B)

        return int(''.join(output))
    return m_ovrd

def m_octl(input):
    if input == 0:
        return 0
    k = math.floor(math.log(input, 8))
    output = []
    while k >= 0:
        base = 8 ** k
        output.append(input // base)
        input -= output[-1] * base
        if input < 0:
            raise ArithmeticError
        k-=1
    return int(''.join([str(i) for i in output]))

def m_bksp(input):
    return input // 10


def p1(data: list[str], verbose: bool):
    actions = []
    for func in data[0].split(" "):
        info = func[1:-1]
        if len(info) == 1:
            actions.append(register_append(int(info)))
        elif info[0] == "*":
            actions.append(register_mult(int(info[1])))
        elif info[0] == "/":
            actions.append(register_divd(int(info[1])))
        elif info[1:-1] == "->":
            actions.append(register_override(int(info[0]), int(info[-1])))
        elif info == "oct":
            actions.append(m_octl)
        elif info == "bksp":
            actions.append(m_bksp)
        else:
            print(f"func {info} is unknown")

    results = set()

    for i in range(len(actions)):
        for j in range(len(actions)):
            for k in range(len(actions)):
                result = actions[k](actions[j](actions[i](0)))
                results.add(result)

    return sum(results)

def p2(data: list[str], verbose: bool):
    actions = []
    for func in data[0].split(" "):
        info = func[1:-1]
        if len(info) == 1:
            actions.append(register_append(int(info)))
        elif info[0] == "*":
            actions.append(register_mult(int(info[1])))
        elif info[0] == "/":
            actions.append(register_divd(int(info[1])))
        elif info[1:-1] == "->":
            actions.append(register_override(int(info[0]), int(info[-1])))
        elif info == "oct":
            actions.append(m_octl)
        elif info == "bksp":
            actions.append(m_bksp)
        else:
            print(f"func {info} is unknown")

    reachable = {}

    for i in range(10000):
        reachable[i] = []
        for action in actions:
            result = action(i)
            if result < 10000:
                reachable[i].append(result)

    closed_reachable = set()
    frontier = {0}

    while len(frontier) > 0:
        curr = frontier.pop()
        if curr not in closed_reachable:
            closed_reachable.add(curr)
            frontier.update(reachable[curr])

    return sum(closed_reachable)

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()