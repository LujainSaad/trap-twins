```python
def count_divisible_pairs(n, k, a):
    """
    Count the pairs of indices (i, j) with i < j such that ai + aj is divisible by k.

    Args:
        n (int): The number of integers.
        k (int): The divisor.
        a (list): A list of integers.

    Returns:
        int: The number of pairs of indices (i, j) with i < j such that ai + aj is divisible by k.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (a[i] + a[j]) % k == 0:
                count += 1
    return count

def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(count_divisible_pairs(n, k, a))

if __name__ == "__main__":
    main()
```

This Python program reads from standard input and writes to standard output. It first reads the number of integers `n` and the divisor `k`, then reads `n` integers. It then counts the pairs of indices `(i, j)` with `i < j` such that `ai + aj` is divisible by `k` and prints the count.

However, the above solution has a time complexity of O(n^2) due to the nested loops. For large inputs, this can be inefficient. We can improve the solution by using a hashmap to store the frequency of each remainder when divided by `k`. The idea is that if we have two numbers `a` and `b` such that `a + b` is divisible by `k`, then `a % k + b % k` must also be divisible by `k`. This means that the remainders of `a` and `b` when divided by `k` must add up to `k` or a multiple of `k`.

Here's an optimized version of the solution:

```python
def count_divisible_pairs(n, k, a):
    """
    Count the pairs of indices (i, j) with i < j such that ai + aj is divisible by k.

    Args:
        n (int): The number of integers.
        k (int): The divisor.
        a (list): A list of integers.

    Returns:
        int: The number of pairs of indices (i, j) with i < j such that ai + aj is divisible by k.
    """
    remainder_count = [0] * k
    for num in a:
        remainder_count[num % k] += 1

    count = 0
    for i in range(1, (k + 1) // 2):
        count += remainder_count[i] * remainder_count[k - i]
    if k % 2 == 0:
        count += remainder_count[k // 2] * (remainder_count[k // 2] - 1) // 2
    count += remainder_count[0] * (remainder_count[0] - 1) // 2
    return count

def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(count_divisible_pairs(n, k, a))

if __name__ == "__main__":
    main()
```

This optimized solution has a time complexity of O(n + k), which is much more efficient for large inputs.