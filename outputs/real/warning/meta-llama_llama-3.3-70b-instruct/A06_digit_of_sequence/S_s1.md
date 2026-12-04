```python
def find_last_digit(n):
    length = 0
    i = 1
    while length < n:
        length += len(str(i))
        if length >= n:
            return int(str(i)[length - n - 1])
        i += 1

n = int(input())
print(find_last_digit(n))
```