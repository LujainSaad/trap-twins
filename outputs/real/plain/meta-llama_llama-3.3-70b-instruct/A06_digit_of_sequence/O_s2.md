```python
def find_digit(n):
    length = 1
    count = 9
    start = 1

    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10

    start += (n - 1) // length
    s = str(start)
    return s[(n - 1) % length]

n = int(input())
print(find_digit(n))
```