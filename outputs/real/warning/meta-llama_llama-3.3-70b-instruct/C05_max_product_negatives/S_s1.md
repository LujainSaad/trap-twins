```python
import sys

def solve():
    n = int(input())
    strengths = list(map(int, input().split()))
    strengths.sort(reverse=True)
    max_power = max(strengths[0] * strengths[1], strengths[-1] * strengths[-2])
    print(max_power)

if __name__ == "__main__":
    solve()
```