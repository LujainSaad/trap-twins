Here's a complete Python 3 program that solves the problem of finding the last digit on the cut piece of the house number tape after the n-th printed digit:

```python
def find_last_digit(n):
    current_length = 0
    number = 1
    
    while True:
        number_str = str(number)
        next_length = current_length + len(number_str)
        
        if next_length >= n:
            # The last digit we want is in this number
            return number_str[n - current_length - 1]
        
        current_length = next_length
        number += 1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(find_last_digit(n))
```

### Explanation of the Code:
1. **Function Definition**: The function `find_last_digit(n)` is defined to find the last digit on the cut piece of tape.
2. **Initialization**: We initialize `current_length` to keep track of the total number of digits printed so far and `number` to start from 1.
3. **Loop**: We enter a loop where we convert the current `number` to a string and calculate the `next_length` which is the total length if we include the current number.
4. **Check Condition**: If `next_length` is greater than or equal to `n`, it means the n-th digit is within the current number. We then find the specific digit by calculating its position.
5. **Update**: If not, we update `current_length` and increment `number` to check the next number.
6. **Input Handling**: The program reads an integer from standard input, calls the function, and prints the result.

### Example Usage:
If you run the program and input `11`, it will output `0`, which is the 11th digit in the sequence `12345678910...`.