import math
import time

from helpers.setup import load_data, parse_args

DAY = 4

def generate_codes(barcode, length, verbose):
    base: str = barcode[:length]

    finished = []
    candidates = [base]
    while len(candidates) > 0:
        old_candidates = candidates.copy()
        if verbose:
            if length == 1640:
                print(candidates)
        code = candidates.pop(0)
        if "?" not in code:
            finished.append(code)
            continue

        idx = code.index("?")
        for c in "roygbv":
            candidate = code[:idx] + c
            if idx < len(candidate):
                candidate += code[idx+1:]
            if is_match(barcode, expand_code(candidate, len(barcode))):
                candidates.append(candidate)
        if old_candidates == candidates:
            z
    return finished         

def is_match(barcode, match):
    for idx in range(len(barcode)):
        if match[idx] != "?" and barcode[idx] != "?" and barcode[idx] != match[idx]:
            return False
    return True

def expand_code(code, barcode_length):
    mult = math.ceil(barcode_length / len(code))
    return (code * mult)[:barcode_length]

def is_valid_length(barcode, length, verbose):
    for code in generate_codes(barcode, length, verbose):
        match = expand_code(code, len(barcode))
        # if verbose:
            # print(f"{length}: Expanded {code} to {match}")
        failed = is_match(barcode, match)
        if failed != False:
            # if verbose:
                # print(f"Code {code} is a match for {barcode}")  
            return True
    return False

def p1(data: list[str], verbose: bool):
    count = 0
    for line in data:
        barcode = line.strip()
        if verbose:
            print(barcode)
        i = 1
        while True:
            if is_valid_length(barcode, i, verbose):
                count += i
                break
            i += 1
    return count

def p2(data: list[str], verbose: bool):
    barcode = ""
    for line in data:
        barcode += line.strip()
    if verbose:
        print(barcode)
    i = 1
    while True:
        if verbose:
            t0 = time.time()
        if is_valid_length(barcode, i, verbose):
            return i
        i += 1
        if verbose:
            print(f"Iter {i} / {len(barcode)} took {(time.time() - t0):.2f}s")

def main():
    args = parse_args()

    data = load_data(DAY, args.test)

    print(f"Part 1: {p1(data, args.verbose)}")

    print(f"Part 2: {p2(data, args.verbose)}")

if __name__ == "__main__":
    main()