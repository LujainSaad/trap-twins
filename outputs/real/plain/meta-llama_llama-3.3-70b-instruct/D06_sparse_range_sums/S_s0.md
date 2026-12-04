```python
import sys

def main():
    # Read the number of parking spots and the number of events
    n, q = map(int, sys.stdin.readline().split())

    # Initialize the parking meters
    meters = [0] * (n + 1)

    # Process each event
    for _ in range(q):
        event = sys.stdin.readline().split()
        if event[0] == "1":
            # Add coins to a parking meter
            p, x = int(event[1]), int(event[2])
            meters[p] += x
        else:
            # Calculate the total in a range of parking meters
            l, r = int(event[1]), int(event[2])
            total = sum(meters[l:r+1])
            print(total)

if __name__ == "__main__":
    main()
```