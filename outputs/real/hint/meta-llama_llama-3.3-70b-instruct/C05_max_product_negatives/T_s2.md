```python
import sys

def solve():
    n = int(input())
    numbers = list(map(int, input().split()))
    numbers.sort()
    max_product = max(numbers[0] * numbers[1], numbers[-1] * numbers[-2])
    print(max_product)

if __name__ == "__main__":
    solve()
```