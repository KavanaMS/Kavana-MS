"""
Problem-4:
  Get the total count of numbers in the list that are multiples of each of 1..9.

  Example input:
    [1,2,8,9,12,46,76,82,15,20,30]

  Example output:
    {1: 11, 2: 8, 3: 4, 4: 4, 5: 3, 6: 2, 7: 0, 8: 1, 9: 1}
"""
import sys, ast

def count_multiples(arr):
    counts = {}
    for d in range(1, 10):
        counts[d] = sum(1 for n in arr if n % d == 0)
    return counts

if __name__ == "__main__":
    line = sys.stdin.readline().strip()
    try:
        arr = ast.literal_eval(line)
        if not isinstance(arr, list):
            raise ValueError("Input must be a list, like: [1,2,3]")
        arr = [int(x) for x in arr]
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    counts = count_multiples(arr)
    print(counts)
