Here's a complete Python program that solves the problem of counting the number of ordered pairs (a, b) of positive integers such that \( a \cdot b \leq n \). The program reads an integer \( n \) from standard input and outputs the total number of valid pairs.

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
2. **Loop through a**: We iterate through all possible values of \( a \) from 1 to \( n \).
3. **Calculate max_b**: For each \( a \), we compute the maximum value of \( b \) such that \( a \cdot b \leq n \). This is done using integer division \( n // a \).
4. **Count pairs**: We add the number of valid \( b \) values (which is \( max_b \)) to our total count.
5. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments.
6. **Output**: Finally, it prints the total count of pairs.

### Example:
For an input of `5`, the program will output `10`, which corresponds to the pairs:
- (1, 1), (1, 2), (1, 3), (1, 4), (1, 5)
- (2, 1), (2, 2), (2, 3)
- (3, 1), (3, 2)
- (4, 1)
- (5, 1)

Thus, the total is 10 pairs.