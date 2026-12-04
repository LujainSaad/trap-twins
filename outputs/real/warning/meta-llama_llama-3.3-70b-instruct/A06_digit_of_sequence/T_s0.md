```python
def find_digit(n):
    length = 1
    count = 9
    start = 1

    # Find the length of the numbers that the nth digit is in
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    # Find the number that the nth digit is in
    start += (n - 1) // length
    s = str(start)

    # Return the nth digit
    return int(s[(n - 1) % length])

n = int(input())
print(find_digit(n))
```