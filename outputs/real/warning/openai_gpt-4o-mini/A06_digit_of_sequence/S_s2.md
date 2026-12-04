To solve the problem of finding the last digit on a cut piece of tape after printing house numbers sequentially, we need to efficiently generate the digits of the concatenated sequence of numbers until we reach the n-th digit. Given the constraints (1 ≤ n ≤ 10^6), we need to ensure our solution is efficient in both time and space.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Sequence**: The sequence of house numbers starts from 1 and continues indefinitely. The digits are concatenated together, so the sequence looks like "123456789101112...".

2. **Counting Digits**: We need to keep track of how many digits we have generated as we concatenate the numbers. We will continue generating numbers until the total number of digits reaches or exceeds `n`.

3. **Generating Digits**: We will iterate through numbers starting from 1, convert each number to a string, and append its digits to a growing result until we have at least `n` digits.

4. **Extracting the Last Digit**: Once we have generated enough digits, we simply access the (n-1)th index of our concatenated string (since indexing is zero-based) to get the last digit on the cut piece.

Here is the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    
    digits = ""
    current_number = 1
    
    while len(digits) < n:
        digits += str(current_number)
        current_number += 1
    
    # The last digit on the cut piece is at index n-1
    print(digits[n - 1])

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input value `n`.
- We initialize an empty string `digits` to accumulate the digits of the house numbers.
- We use a `while` loop to keep appending the string representation of each number to `digits` until its length is at least `n`.
- Finally, we print the digit at the (n-1) index of the `digits` string, which corresponds to the last digit on the cut piece.

### Efficiency:
- The program efficiently constructs the digit sequence without storing unnecessary data. The loop continues until we have enough digits, ensuring we only generate what we need.
- The maximum number of digits we might need to generate is manageable within the constraints, making this approach feasible for the upper limit of `n = 10^6`.