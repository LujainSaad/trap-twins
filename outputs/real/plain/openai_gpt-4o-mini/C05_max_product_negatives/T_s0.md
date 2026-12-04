Here's a complete Python program that solves the problem of finding the maximum product of two integers from a list. The program reads from standard input and outputs the maximum product. 

```python
def max_product_of_two(n, numbers):
    # Sort the numbers to easily find the two largest and two smallest
    numbers.sort()
    
    # The maximum product can be from either the two largest or the two smallest numbers
    max_product = max(numbers[-1] * numbers[-2], numbers[0] * numbers[1])
    
    return max_product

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
2. **Sorting**: The list of integers is sorted. This allows us to easily access the two largest and two smallest numbers.
3. **Calculating Maximum Product**: The maximum product can be derived from either:
   - The product of the two largest numbers (which are at the end of the sorted list).
   - The product of the two smallest numbers (which could be negative and yield a positive product).
4. **Output**: Finally, the program prints the maximum product.

### Complexity:
- The time complexity of this solution is O(n log n) due to the sorting step, which is efficient given the constraints. The space complexity is O(1) if we ignore the input storage.