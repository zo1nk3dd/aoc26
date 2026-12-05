from helpers.setup import load_data, parse_args

DAY = 1

def p1(data: list[str], verbose: bool):
    return

def p2(data: list[str], verbose: bool):
    return

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()