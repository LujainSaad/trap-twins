Here's a complete Python program that solves the parking meter problem as described. The program uses a list to keep track of the parking meter values and processes the events accordingly.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and q
    n, q = map(int, data[0].split())
    
    # Initialize parking meters
    meters = [0] * (n + 1)  # We use 1-based indexing, so meters[0] is unused
    
    results = []
    
    # Process each event
    for i in range(1, q + 1):
        event = data[i].split()
        if event[0] == '1':
            # Add x coins to meter p
            p = int(event[1])
            x = int(event[2])
            meters[p] += x
        elif event[0] == '2':
            # Query total from l to r
            l = int(event[1])
            r = int(event[2])
            total = sum(meters[l:r + 1])  # Sum from l to r (inclusive)
            results.append(total)
    
    # Print all results for the queries
    print('\n'.join(map(str, results)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once for efficiency, especially given the constraints. It splits the input into lines for processing.
2. **Initialization**: It initializes a list `meters` of size `n + 1` to store the coin values for each parking spot. The index `0` is unused since parking spots are 1-indexed.
3. **Event Processing**:
   - For an event of type `1 p x`, it updates the meter for spot `p` by adding `x` coins.
   - For an event of type `2 l r`, it calculates the total coins in meters from spot `l` to `r` and stores the result.
4. **Output**: Finally, it prints all results for the queries in one go, which is more efficient than printing line by line.

### Complexity:
- The time complexity for processing all events is O(q) for the updates and O(n) for each query, leading to a worst-case scenario of O(q * n) if many queries are made. However, this can be optimized further using data structures like Fenwick Trees or Segment Trees for better performance with range queries.