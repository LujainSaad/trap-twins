Here's a complete Python program that solves the parking meter problem as described. The program uses a list to keep track of the coins in each parking spot and processes the events accordingly.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and q
    n, q = map(int, data[0].split())
    
    # Initialize the parking meters
    meters = [0] * (n + 1)  # We use 1-based indexing, so meters[0] is unused
    
    results = []
    
    # Process each event
    for i in range(1, q + 1):
        event = data[i].split()
        if event[0] == '1':
            # Event type 1: "1 p x"
            p = int(event[1])
            x = int(event[2])
            meters[p] += x
        elif event[0] == '2':
            # Event type 2: "2 l r"
            l = int(event[1])
            r = int(event[2])
            total = sum(meters[l:r + 1])
            results.append(total)
    
    # Print all results for event type 2
    print('\n'.join(map(str, results)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once for efficiency, especially given the constraints. It splits the input into lines for processing.

2. **Initialization**: 
   - `n` is the number of parking spots, and `q` is the number of events.
   - A list `meters` is initialized with `n + 1` elements (to use 1-based indexing).

3. **Event Processing**:
   - For each event, it checks the type:
     - If it's of type "1 p x", it updates the meter for spot `p` by adding `x` coins.
     - If it's of type "2 l r", it calculates the total coins in meters from spot `l` to `r` and stores the result.

4. **Output**: After processing all events, it prints the results for all type "2" events.

### Complexity:
- The program runs in O(q + n) time, where `q` is the number of events and `n` is the number of parking spots. The sum operation for each query could be optimized further using prefix sums or a segment tree if necessary, but given the constraints, this straightforward approach is sufficient.