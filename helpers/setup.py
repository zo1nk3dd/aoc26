import argparse


def load_data(day: int, test: bool = False) -> list[str]:
    file = f"data/d{day}-t.txt" if test else f"data/d{day}.txt"
    data = open(file, "r")
    return data.readlines()

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-t", "--test", action="store_true")

    parser.add_argument("-v", "--verbose", action="store_true")

    return parser.parse_args()