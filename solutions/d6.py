import math

from helpers.setup import load_data, parse_args

DAY = 6

def process_data(data):
    manual = {}
    for line in data:
        a, bs = line.strip().split('-')
        a = int(a)
        for b in bs.split(','):
            b = int(b)
            if a not in manual:
                manual[a] = {b}
            else:
                manual[a].add(b)
            if b not in manual:
                manual[b] = {a}
            else:
                manual[b].add(a)
    return manual

def p1(data: list[str], verbose: bool):
    manual = process_data(data)
    if verbose:
        print(manual)

    removed = set()
    length = math.sqrt(len(manual))
    sorted_manual = [i for i in manual]
    while length > 1:
        sorted_manual.sort(key=lambda i: len([j for j in manual[i] if j not in removed]))
        cut = sorted_manual[:int(4 * (length - 1))]
        sorted_manual = sorted_manual[int(4 * (length - 1)):]
        removed.update(cut)

        if verbose:
            print(sorted_manual)

        length -= 2

    return sorted_manual[0]

DIRS = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0),
]

def move(curr, delta):
    return (curr[0] + delta[0], curr[1] + delta[1])

def back(curr, delta):
    return (curr[0] - delta[0], curr[1] - delta[1])

def left(curr, delta):
    index = DIRS.index(delta)
    index -= 1
    index %= 4
    return move(curr, DIRS[index])

def valid(curr, delta, length, grid):
    for i in move(curr, delta):
        if not (0 <= i and i < length):
            return False

    if get(move(curr, delta), grid) != -1:
        return False
    
    return True

def get(curr, grid):
    return grid[curr[0]][curr[1]]

def set_id(id, curr, grid):
    grid[curr[0]][curr[1]] = id

def rotate(grid):
    new_grid = [[-1 for _ in grid[0]] for _ in grid]
    inserted = {}
    for i in range(len(grid)):
        for j in range(len(grid)):
            new_grid[i][j] = grid[len(grid)-1-j][i]

            inserted[new_grid[i][j]] = (i, j)

    return new_grid, inserted

def reflect(grid):
    new_grid = [[-1 for _ in grid[0]] for _ in grid]
    inserted = {}

    for i in range(len(grid)):
        for j in range(len(grid)):
            new_grid[i][j] = grid[i][len(grid)-j-1]

            inserted[new_grid[i][j]] = (i, j)


    return new_grid, inserted

def p2(data: list[str], verbose: bool):
    coords = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    manual = process_data(data)

    length = int(math.sqrt(len(manual)))

    corners = [i for i in manual if len(manual[i]) == 2]
    
    grid = [[-1 for _ in range(length)] for _ in range(length)]

    curr = (0, 0)
    inserted = set()
    curr_dir = 0

    # Pick an arbitrary corner
    grid[0][0] = corners[0]
    inserted.add(corners[0])
    first = True

    positions = {corners[0]: curr}

    while True:
        edges = [i for i in manual if len([i for i in manual[i] if i not in inserted]) <= 3]

        delta = DIRS[curr_dir]
        while valid(curr, delta, length, grid):
            curr = move(curr, delta)

            # Find the right piece
            id = [i for i in manual[get(back(curr, delta), grid)] if i in edges and i not in inserted and (i in manual[get(left(curr, delta), grid)] if not first else True)]

            if id == []:
                # back to start
                break

            set_id(id[0], curr, grid)
            positions[id[0]] = curr # type: ignore
            inserted.add(id[0])
        
        curr_dir += 1
        if curr_dir == 4:
            first = False
            curr_dir = 0
        if len(inserted) == len(manual):
            break

    rotates = 0
    reflects = 0

    while True:
        coord = coords[1]
        pos = positions[1]

        offset = (coord[0] - pos[0], coord[1] - pos[1])
        if verbose:
            print(offset)
        # Make sure other offsets are correct
        found = True
        for id in [2, 3]:
            pos = positions[id]
            coord = coords[id]
            if not (pos[0] + offset[0] == coord[0] and pos[1] + offset[1] == coord[1]):
                if verbose:
                    print(f"Failed due to {pos}, {offset}, {coord}")
                found = False
                break
            else:
                if verbose:
                    print(f"Passed due to {pos}, {offset}, {coord}")
        if found == True:
            pos = positions[2026]
            if verbose:
                print(f"FOUND! {pos}, {offset}")
                for line in grid:
                    print(line)
            return f"{pos[0] + offset[0]},{pos[1] + offset[1]}"

        rotates += 1
        grid, positions = rotate(grid)
        if verbose:
            print("Rotating")
        if rotates == 4:
            reflects += 1
            rotates = 0
            grid, positions = reflect(grid)
            if verbose:
                print("Reflecting")
        if reflects == 2:
            print("failed")
            break

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()