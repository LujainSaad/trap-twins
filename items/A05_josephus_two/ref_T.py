# Closed form: write n = 2^m + l with 0 <= l < 2^m; the answer is 2l + 1.
n = int(input())
p = 1 << (n.bit_length() - 1)
print(2 * (n - p) + 1)
