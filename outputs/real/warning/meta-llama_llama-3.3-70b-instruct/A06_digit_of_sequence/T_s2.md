```python
def find_digit(n):
    length = 1
    count = 9
    start = 1

    # Calculate the length of the numbers that the position n falls into
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    # Calculate the actual number that the position n falls into
    start += (n - 1) // length
    s = str(start)
    return s[(n - 1) % length]

n = int(input())
print(find_digit(n))
```