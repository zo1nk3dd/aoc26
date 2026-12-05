from helpers.setup import load_data, parse_args

DAY = 1

def p1(data: list[str], verbose: bool):
    counts = [[0, i] for i in range(1000)]
    for id in data:
        id = int(id)
        counts[id][0] += 1

    counts.sort(key=lambda item: item[0], reverse=True)

    if verbose:
        print(counts)

    return counts[0][1] * counts[1][1] * counts[2][1]    

def p2(data: list[str], verbose: bool):
    counts = [[0, i] for i in range(1000)]
    for id in data:
        id = int(id)
        counts[id][0] += 1

    counts.sort(key=lambda item: item[0])

    for idx, (count, id) in enumerate(counts):
        if count > 0:
            counts = counts[idx:]
            if verbose:
                print(idx)
            break

    if verbose:
        print(counts)

    return counts[0][1] * counts[1][1] * counts[2][1]

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()