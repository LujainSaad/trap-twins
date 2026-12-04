# Trap solution: Kadane's idea carried over to xor (wrong).
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    cur = best = a[0]
    for v in a[1:]:
        cur = max(v, cur ^ v)
        best = max(best, cur)
    print(best)

main()
