# Trap: ordinary inversion count.
import sys
sys.setrecursionlimit(10000)


def solve(a):
    # merge sort that returns (sorted list, count)
    if len(a) <= 1:
        return a, 0
    mid = len(a) // 2
    left, c1 = solve(a[:mid])
    right, c2 = solve(a[mid:])
    c = c1 + c2
    j = 0
    for x in left:
        while j < len(right) and right[j] < x:
            j += 1
        c += j
    merged = []
    i = k = 0
    while i < len(left) and k < len(right):
        if left[i] <= right[k]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[k]); k += 1
    merged += left[i:] + right[k:]
    return merged, c


data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
print(solve(a)[1])
