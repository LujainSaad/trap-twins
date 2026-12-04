Here's a complete Python program that solves the problem of counting the ordered pairs (a, b) of positive integers such that \( a \cdot b \leq n \). The program reads an integer \( n \) from standard input and outputs the total number of valid pairs.

```python
def count_pairs(n):
    count = 0
    for a in range(1, n + 1):
        count += n // a
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = count_pairs(n)
    print(result)
```

### Explanation:
1. **Function `count_pairs(n)`**:
   - This function calculates the number of ordered pairs (a, b) such that \( a \cdot b \leq n \).
   - It iterates over all possible values of \( a \) from 1 to \( n \).
   - For each \( a \), it calculates how many values of \( b \) satisfy \( b \leq \frac{n}{a} \). This is done using integer division \( n // a \).
   - The total count of valid pairs is accumulated in the `count` variable.

2. **Main block**:
   - The program reads the input value \( n \) from standard input.
   - It calls the `count_pairs` function and prints the result.

### Complexity:
- The time complexity of this solution is \( O(n) \), which is efficient enough given the constraints \( 1 \leq n \leq 10^6 \). 

You can run this program in an environment that supports Python 3, and it will correctly compute the number of ordered pairs for any valid input \( n \).