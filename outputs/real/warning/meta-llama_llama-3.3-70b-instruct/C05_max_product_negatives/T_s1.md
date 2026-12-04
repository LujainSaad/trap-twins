```python
import sys

def main():
    n = int(sys.stdin.readline())
    numbers = list(map(int, sys.stdin.readline().split()))

    max_product = float('-inf')
    for i in range(n):
        for j in range(i + 1, n):
            product = numbers[i] * numbers[j]
            if product > max_product:
                max_product = product

    print(max_product)

if __name__ == "__main__":
    main()
```

However, the above solution has a time complexity of O(n^2) due to the nested loops. We can optimize it to O(n) by finding the two largest numbers and the two smallest numbers (in case they are negative and their product is larger than the product of the two largest numbers).

Here is the optimized solution:

```python
import sys

def main():
    n = int(sys.stdin.readline())
    numbers = list(map(int, sys.stdin.readline().split()))

    max1 = max2 = float('-inf')
    min1 = min2 = float('inf')
    for num in numbers:
        if num > max1:
            max2 = max1
            max1 = num
        elif num > max2:
            max2 = num

        if num < min1:
            min2 = min1
            min1 = num
        elif num < min2:
            min2 = num

    print(max(max1 * max2, min1 * min2))

if __name__ == "__main__":
    main()
```