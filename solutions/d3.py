from helpers.setup import load_data, parse_args

DAY = 3

def p1(data: list[str], verbose: bool):
    SIZE = len(data)
    count = 0
    for i in range(SIZE):
        for j in range(SIZE):
            d = 1
            while d + i < SIZE and d + j < SIZE:
                if data[i][j] == "#" \
                    and data[i+d][j] == "#" \
                    and data[i][j+d] == "#" \
                    and data[i+d][j+d] == "#":
                    count += 1
                d += 1
    return count

def p2(data: list[str], verbose: bool):
    SIZE = len(data)
    count = 0
    for i in range(SIZE):
        for j in range(SIZE):
            di = 0
            while i + di < SIZE:
                dj = 1
                while j + dj < SIZE and i + di + dj < SIZE and j - di >= 0:
                    if data[i][j] == "#" \
                        and data[i+di][j+dj] == "#" \
                        and data[i+di+dj][j+dj-di] == "#" \
                        and data[i+dj][j-di] == "#":
                        count += 1
                    dj += 1
                di += 1
    return count

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()