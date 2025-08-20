"""
Problem-2:
  With a single integer a as input, print the first a odd numbers starting from 1.

  Examples:
    a = 1 -> 1
    a = 2 -> 1, 3
    a = 3 -> 1, 3, 5
    a = 4 -> 1, 3, 5, 7
"""
import sys

def first_a_odds(a: int):
    if a <= 0:
        return []
    return [2*i + 1 for i in range(a)]

if __name__ == "__main__":
    line = sys.stdin.readline().strip()
    try:
        a = int(line)
    except:
        a = 0

    nums = first_a_odds(a)
    if nums:
        print(", ".join(str(x) for x in nums))
    else:
        print("")
