Here's a complete Python program that solves the "Lucky Stretch" problem. The program reads the number of tiles and their respective values, then calculates the maximum sum of a non-empty stretch of consecutive tiles, considering the wrap-around nature of the ring.

```python
def max_subarray_sum(arr):
    max_ending_here = max_so_far = arr[0]
    for x in arr[1:]:
        max_ending_here = max(x, max_ending_here + x)
        max_so_far = max(max_so_far, max_ending_here)
    return max_so_far

def max_circular_subarray_sum(arr):
    total_sum = sum(arr)
    max_kadane = max_subarray_sum(arr)
    
    # Invert the array and find the minimum subarray sum
    inverted_arr = [-x for x in arr]
    min_kadane = max_subarray_sum(inverted_arr)
    
    # Maximum circular sum is total_sum + min_kadane
    # But we need to check if all numbers are negative
    if total_sum + min_kadane == 0:
        return max_kadane
    
    return max(max_kadane, total_sum + min_kadane)

def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = max_circular_subarray_sum(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **max_subarray_sum**: This function implements Kadane's algorithm to find the maximum sum of a non-empty subarray. It iterates through the array, maintaining the maximum sum ending at each position.

2. **max_circular_subarray_sum**: This function calculates the maximum sum of a circular subarray. It first computes the maximum subarray sum using Kadane's algorithm. Then, it computes the minimum subarray sum by inverting the array and applying Kadane's algorithm again. The maximum circular sum is then the total sum of the array plus the minimum subarray sum. However, if all elements are negative, the maximum circular sum is simply the maximum subarray sum found earlier.

3. **main**: This function reads input, processes it, and prints the result. It uses `sys.stdin.read` to read all input at once, which is efficient for larger inputs.

### Usage:
To use this program, you would typically run it in an environment where you can provide input through standard input (like a terminal or a competitive programming platform). The program expects the first line to contain the number of tiles and the second line to contain the tile values.