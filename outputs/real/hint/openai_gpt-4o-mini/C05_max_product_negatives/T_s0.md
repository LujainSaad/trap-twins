Here's a complete Python program that solves the problem of finding the maximum product of two integers from a list. The program reads input from standard input, processes the data to find the maximum product, and then prints the result.

```python
def max_product_of_two(n, numbers):
    # Sort the numbers to easily find the two largest and two smallest
    numbers.sort()
    
    # The maximum product can be either from the two largest numbers
    max_product1 = numbers[-1] * numbers[-2]
    
    # Or from the two smallest numbers (in case they are both negative)
    max_product2 = numbers[0] * numbers[1]
    
    # The result is the maximum of these two products
    return max(max_product1, max_product2)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    numbers = list(map(int, data[1].split()))
    
    result = max_product_of_two(n, numbers)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of integers `n`, and the second line contains the integers themselves.
  
2. **Sorting**: The list of integers is sorted. This allows easy access to the two largest and two smallest numbers.

3. **Calculating Products**:
   - The product of the two largest numbers is calculated.
   - The product of the two smallest numbers is also calculated (this is important because two negative numbers can yield a positive product).

4. **Finding the Maximum**: The maximum of the two calculated products is determined and returned.

5. **Output**: Finally, the result is printed.

### Complexity:
- The sorting operation takes \(O(n \log n)\), which is efficient given the constraints \(2 \leq n \leq 200,000\). The subsequent operations are \(O(1)\), making the overall complexity dominated by the sorting step.