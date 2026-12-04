# Trap: build the sequence as a string, as in the original problem.
n = int(input())
parts = []
total = 0
x = 1
while total < n:
    s = str(x)
    parts.append(s)
    total += len(s)
    x += 1
print("".join(parts)[n - 1])
