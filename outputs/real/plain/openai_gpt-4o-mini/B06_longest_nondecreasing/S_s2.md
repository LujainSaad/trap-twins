To solve the problem of finding the largest number of checkpoints that a climber can choose such that each chosen checkpoint is strictly higher than the previous one, we can utilize a greedy algorithm approach. The key idea is to iterate through the list of heights and maintain a list of the current longest increasing subsequence.

Here's a complete Python program that implements this logic:

```python
def longest_increasing_subsequence(heights):
    # This will store the last elements of the increasing subsequences found
    lis = []
    
    for height in heights:
        # Use binary search to find the position to replace or extend the lis
        left, right = 0, len(lis)
        while left < right:
            mid = (left + right) // 2
            if lis[mid] < height:
                left = mid + 1
            else:
                right = mid
        
        # If left is equal to the length of lis, it means we can extend the list
        if left == len(lis):
            lis.append(height)
        else:
            # Replace the element at the found position
            lis[left] = height
    
    return len(lis)

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    heights = list(map(int, data[1].split()))
    
    result = longest_increasing_subsequence(heights)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Function `longest_increasing_subsequence(heights)`**:
   - This function computes the length of the longest increasing subsequence using a greedy approach combined with binary search.
   - We maintain a list `lis` where each element represents the smallest possible tail value for increasing subsequences of various lengths.
   - For each height in the input list, we determine where it can fit in the `lis` using binary search. If it can extend the list, we append it; otherwise, we replace the existing value.

2. **Function `main()`**:
   - This function handles input and output. It reads the number of checkpoints and their respective heights from standard input.
   - It calls the `longest_increasing_subsequence` function and prints the result.

### Complexity:
- The time complexity of this solution is \(O(n \log n)\), where \(n\) is the number of checkpoints. This is efficient enough given the constraints (up to 200,000 checkpoints).

### Usage:
To use this program, you would typically run it in an environment where you can provide input through standard input, such as a terminal or an online coding platform that supports such input methods.