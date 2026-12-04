Here's a complete Python program that solves the problem of finding the maximum product of two distinct integers from a list. The program reads input from standard input, processes the data, and outputs the maximum product.

```python
def max_product_of_two(n, numbers):
    # Sort the numbers in descending order
    numbers.sort(reverse=True)
    # The maximum product will be the product of the two largest numbers
    return numbers[0] * numbers[1]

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
1. **Input Handling**: The program reads all input at once using `sys.stdin.read()` and splits it into lines. The first line contains the number of integers `n`, and the second line contains the integers themselves.
  
2. **Sorting**: The list of integers is sorted in descending order. This allows us to easily access the two largest integers.

3. **Calculating the Product**: The maximum product is calculated by multiplying the first two elements of the sorted list (the two largest numbers).

4. **Output**: Finally, the result is printed.

### Complexity:
- The sorting operation has a time complexity of \(O(n \log n)\), which is efficient enough given the constraints \(2 \leq n \leq 200,000\). The space complexity is \(O(n)\) due to storing the list of integers. 

This solution efficiently finds the maximum product of two distinct integers from the input list.