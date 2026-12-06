from helpers.setup import load_data, parse_args

DAY = 2

map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def p1(data: list[str], verbose: bool):
    instructions = data[0]

    curr = "r"
    moves = 0

    for next in instructions:
        delta = (map[next] - map[curr]) % 6
        if delta == 0:
            delta = 6
        moves += delta
        curr = next
        
    return moves

def p2(data: list[str], verbose: bool):
    counts = [0 for _ in map]
    for instruction in data[0]:
        counts[map[instruction]] += 1

    curr = 0
    moves = 0

    if verbose:
        print(counts)
    for _ in range(len(map)):
        moves += 6 * counts[curr]
        if verbose:
            print(counts, curr, moves)
        counts[curr] = 0

        # find next
        for i in range(len(map)):
            if counts[(curr - i) % 6] != 0:
                moves += 6 - i
                curr = (curr - i) % 6
                counts[curr] -= 1
                break
                
    return moves

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()