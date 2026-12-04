```python
import sys

def main():
    # Read the number of integers
    n = int(sys.stdin.readline())

    # Read the integers
    numbers = list(map(int, sys.stdin.readline().split()))

    # Sort the numbers in ascending order
    numbers.sort()

    # Calculate the product of the two largest numbers and the product of the two smallest numbers
    product1 = numbers[-1] * numbers[-2]
    product2 = numbers[0] * numbers[1]

    # Print the maximum product
    print(max(product1, product2))

if __name__ == "__main__":
    main()
```