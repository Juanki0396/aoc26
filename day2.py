import sys

from pathlib import Path
from aoc26.args import load_args

WAYPOINTS="roygbv"

def compute_distance(current: str, order: str) -> int:
    current_idx = WAYPOINTS.index(current)
    order_idx = WAYPOINTS.index(order)

    distance = order_idx - current_idx

    if distance <= 0 :
        distance += len(WAYPOINTS)

    return distance

def reorder_input(input: str) -> str:
    reordered_waypoints = WAYPOINTS[1:] + WAYPOINTS[0]
    return "".join(
        sorted(input, key=lambda c: reordered_waypoints.index(c), reverse=True)
    )


def main():

    args = load_args("Day2")

    path : Path = args["input"]

    if not (path.info.exists() and path.is_file()) :
        print(f"ERROR: You neet to pass a file path. CURRENT_INPUT: {path}")
        sys.exit(1)

    orders = ""

    with open(path,"r") as file:
        orders = file.read().strip()

    if orders == "":
        print("The input is empty")
        sys.exit(1)

    position = WAYPOINTS[0]
    total_distance = 0

    if not args["second"]:
        for order in orders:
            new_distance = compute_distance(position,order)
            position = order
            total_distance += new_distance

    else:
        for order in reorder_input(orders):
            new_distance = compute_distance(position,order)
            position = order
            total_distance += new_distance

    print(f"Total distance covered: {total_distance}")

if __name__ == "__main__":
    main()
