from helpers.setup import load_data, parse_args

DAY = 3

def p1(data: list[str], verbose: bool):
    count = 0
    for i, line in enumerate(data):
        for j, char in enumerate(line):
            if char == "#":
                coord = (i, j)
                side = 1
                while i+side < len(line)-1 and j+side < len(line)-1:
                    if (data[i+side][j]) == "#" \
                        and (data[i][j+side]) == "#" \
                        and (data[i+side][j+side]) == "#":
                        count += 1
                    side += 1
    return count

def p2(data: list[str], verbose: bool):
        norm_count = 0
        diag_count = 0
        line_count = sum(1 for line in data)
        for i, line in enumerate(data):
            for j, char in enumerate(line):
                if char == "#":
                    # coord = (i, j)
                    side = 1
                    while i+side < len(line)-1 and j+side < len(line)-1:
                        if (data[i+side][j]) == "#" \
                            and (data[i][j+side]) == "#" \
                            and (data[i+side][j+side]) == "#":
                            norm_count += 1
                        if i+2*side < line_count and j-side >= 0 \
                            and (data[i+side][j-side]) == "#" \
                            and (data[i+side][j+side]) == "#" \
                            and (data[i+2*side][j]) == "#":
                            diag_count += 1
                        print("current #: ", i, j)
                        print("side length: ", side)
                        side += 1
        total_count = norm_count + diag_count
        print("norm", norm_count)
        print("diag", diag_count)
        return total_count

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()