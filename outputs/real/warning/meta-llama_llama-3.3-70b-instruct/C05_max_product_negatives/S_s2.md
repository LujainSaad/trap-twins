```python
import sys

def main():
    # Read the number of heroes
    n = int(sys.stdin.readline().strip())

    # Read the strengths of the heroes
    strengths = list(map(int, sys.stdin.readline().strip().split()))

    # Sort the strengths in descending order
    strengths.sort(reverse=True)

    # Calculate the largest power
    largest_power = max(strengths[0] * strengths[1], strengths[-1] * strengths[-2])

    # Print the largest power
    print(largest_power)

if __name__ == "__main__":
    main()
```