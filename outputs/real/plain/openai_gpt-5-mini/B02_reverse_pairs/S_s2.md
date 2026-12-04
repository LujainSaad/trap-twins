```python
#!/usr/bin/env python3
import sys

def sort_count(a, aux, left, right):
    # sort a[left:right] in place using aux as buffer, return inversion count
    if right - left <= 1:
        return 0
    mid = (left + right) // 2
    inv = sort_count(a, aux, left, mid) + sort_count(a, aux, mid, right)
    i, j, k = left, mid, left
    while i < mid and j < right:
        if a[i] <= a[j]:
            aux[k] = a[i]
            i += 1
        else:
            # a[i] > a[j] -> all remaining a[i..mid-1] are > a[j]
            aux[k] = a[j]
            inv += mid - i
            j += 1
        k += 1
    # copy leftovers
    while i < mid:
        aux[k] = a[i]
        i += 1; k += 1
    while j < right:
        aux[k] = a[j]
        j += 1; k += 1
    # write back
    a[left:right] = aux[left:right]
    return inv

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    aux = [0]*n
    ans = sort_count(arr, aux, 0, n)
    print(ans)

if __name__ == "__main__":
    main()
```