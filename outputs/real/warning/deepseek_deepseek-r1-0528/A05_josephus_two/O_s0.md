To solve this problem, we need to determine the last person remaining in a circle of `n` people where every second person is eliminated in a clockwise manner, starting from person 1. This is a classic Josephus problem with step 2. The solution leverages a mathematical insight to efficiently compute the result without simulation, which is crucial given the constraint \(1 \leq n \leq 10^6\).

### Approach
1. **Problem Analysis**: The problem involves eliminating every second person in a circle until only one person remains. The challenge is to find this last person efficiently without simulating each step, especially for large values of \(n\).
2. **Key Insight**: The solution can be derived using a known mathematical formula for the Josephus problem with step 2. The formula states that if \(n\) is expressed as \(2^m + l\) (where \(2^m\) is the largest power of two less than or equal to \(n\) and \(l = n - 2^m\)), then the last remaining person is \(2l + 1\).
3. **Algorithm Selection**: 
   - Compute the largest power of two less than or equal to \(n\). This can be efficiently found using bit manipulation: \(2^m = 1 \ll (\text{bit_length of } n - 1)\).
   - Calculate \(l = n - 2^m\).
   - The result is \(2l + 1\).

### Solution Code
```python
def main():
    n = int(input().strip())
    high_power = 1 << (n.bit_length() - 1)
    remaining = n - high_power
    print(2 * remaining + 1)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of a single integer \(n\) representing the number of people in the circle.
2. **Finding Largest Power of Two**: The largest power of two less than or equal to \(n\) is found using bit manipulation. Specifically, `n.bit_length()` gives the number of bits required to represent \(n\) in binary. Subtracting 1 from this length and shifting 1 left by that amount yields \(2^m\).
3. **Calculating Remaining People**: The value \(l\) is computed as \(n - 2^m\), representing the number of people left after forming the largest possible power of two.
4. **Computing Result**: The last remaining person is given by \(2l + 1\), which directly follows from the Josephus problem formula for step 2.

This approach efficiently computes the result in logarithmic time relative to \(n\), making it suitable for large inputs up to \(10^6\). The use of bit manipulation ensures optimal performance without the overhead of recursion or simulation.