import os
import heapq
from collections import defaultdict


def main() -> None:
    script_dir = os.path.dirname(__file__)
    filename = "input.txt"
    filename = os.path.join(script_dir, filename)

    vals = readInput(filename)

    counts = defaultdict(int)
    min_counts = defaultdict(int)

    for val in vals:
        counts[val] -= 1
        min_counts[val] += 1

    heap = [(count, val) for val, count in counts.items()]
    heap2 = [(count, val) for val, count in min_counts.items()]
    heapq.heapify(heap)
    heapq.heapify(heap2)

    print(heap2)

    first_count, first_val = heapq.heappop(heap)
    second_count, second_val = heapq.heappop(heap)
    third_count, third_val = heapq.heappop(heap)

    print(f"{first_val} : {-first_count}\n" + 
        f"{second_val} : {-second_count}\n" + 
        f"{second_val} : {-third_count}\n")
    print(f"{int(first_val) * int(second_val) * int(third_val)}")

    first_count, first_val = heapq.heappop(heap2)
    second_count, second_val = heapq.heappop(heap2)
    third_count, third_val = heapq.heappop(heap2)

    print(f"{first_val} : {-first_count}\n" + 
        f"{second_val} : {-second_count}\n" + 
        f"{second_val} : {-third_count}\n")
    print(f"{int(first_val) * int(second_val) * int(third_val)}")








def readInput(filename):
    inputList = []

    try:
        with open(filename, "r") as f:
            lines = f.readlines()
            for line in lines:
                inputList.append(line.strip())
    except FileNotFoundError:
        print(f"Error the file '{filename}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    return inputList


if __name__ == "__main__":
    main()
