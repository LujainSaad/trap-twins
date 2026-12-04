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

This Python program reads the input from the standard input, counts the pairs of indices (i, j) with i < j such that ai + aj is divisible by k, and prints the result to the standard output.

However, the above solution has a time complexity of O(n^2) due to the nested loops. For large inputs, this can be inefficient. We can improve the solution by using a hashmap to store the frequency of each remainder when divided by k.

Here's an optimized solution:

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
    remainder_count = {}
    for num in a:
        remainder = num % k
        if remainder in remainder_count:
            remainder_count[remainder] += 1
        else:
            remainder_count[remainder] = 1

    count = 0
    for remainder in remainder_count:
        complement = (k - remainder) % k
        if remainder == complement:
            count += remainder_count[remainder] * (remainder_count[remainder] - 1) // 2
        elif complement in remainder_count:
            count += remainder_count[remainder] * remainder_count[complement]

    return count

def main():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print(count_divisible_pairs(n, k, a))

if __name__ == "__main__":
    main()
```

This optimized solution has a time complexity of O(n), making it more efficient for large inputs. It uses a hashmap to store the frequency of each remainder when divided by k and then calculates the number of pairs of indices (i, j) with i < j such that ai + aj is divisible by k.