"""
Problem-3:
  With a single integer a as input, print odd numbers up to length = largest odd <= a.

  Pattern from examples:
    a=1 -> 1
    a=2 -> 1
    a=3 -> 1, 3, 5
    a=4 -> 1, 3, 5
    a=5 -> 1, 3, 5, 7, 9
    a=6 -> 1, 3, 5, 7, 9

  In other words, if a is odd, print first a odd numbers;
  if a is even, print the first (a-1) odd numbers.
"""
import sys

def odd_series_upto_largest_odd_leq_a(a: int):
    if a <= 0:
        return []
    k = a if (a % 2 == 1) else (a - 1)
    if k <= 0:
        return []
    # first k odd numbers
    return [2*i + 1 for i in range(k)]

if __name__ == "__main__":
    line = sys.stdin.readline().strip()
    try:
        a = int(line)
    except:
        a = 0

    nums = odd_series_upto_largest_odd_leq_a(a)
    if nums:
        print(", ".join(str(x) for x in nums))
    else:
        print("")
