Here's a complete Python program that solves the problem of counting the number of ordered pairs (a, b) of positive integers such that \( a \cdot b \leq n \). The program reads an integer \( n \) from standard input and outputs the total count of valid pairs.

```python
def count_rectangles(n):
    count = 0
    for a in range(1, n + 1):
        # For each a, find the maximum b such that a * b <= n
        max_b = n // a
        count += max_b
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = count_rectangles(n)
    print(result)
```

### Explanation:
1. **Function Definition**: The function `count_rectangles(n)` calculates the number of valid pairs (a, b).
2. **Loop through a**: We iterate over all possible values of \( a \) from 1 to \( n \).
3. **Calculate max_b**: For each \( a \), we determine the maximum value of \( b \) such that \( a \cdot b \leq n \). This is done using integer division \( n // a \).
4. **Count pairs**: We add the number of valid \( b \) values (which is \( max_b \)) to our total count.
5. **Input Handling**: The program reads the input value of \( n \) and calls the counting function.
6. **Output**: Finally, it prints the result.

### Complexity:
- The time complexity of this solution is \( O(n) \), which is efficient enough given the constraints \( 1 \leq n \leq 10^6 \).