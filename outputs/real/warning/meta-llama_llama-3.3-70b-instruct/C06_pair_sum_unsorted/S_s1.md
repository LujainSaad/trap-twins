```python
def count_weight_pairs(n, k, weights):
    """
    Counts the number of pairs of weights that sum up to k.

    Args:
        n (int): The number of weights.
        k (int): The target weight.
        weights (list): A list of weights in non-decreasing order.

    Returns:
        int: The number of pairs of weights that sum up to k.
    """
    count = 0
    left = 0
    right = n - 1

    while left < right:
        total = weights[left] + weights[right]
        if total == k:
            # If the weights are the same, we need to count the number of pairs
            if weights[left] == weights[right]:
                count += (right - left) * (right - left + 1) // 2
                break
            # Count the pairs and move the pointers
            else:
                left_count = 1
                while left + 1 < right and weights[left] == weights[left + 1]:
                    left_count += 1
                    left += 1
                right_count = 1
                while right - 1 > left and weights[right] == weights[right - 1]:
                    right_count += 1
                    right -= 1
                count += left_count * right_count
                left += 1
                right -= 1
        elif total < k:
            left += 1
        else:
            right -= 1

    return count


def main():
    n, k = map(int, input().split())
    weights = list(map(int, input().split()))
    print(count_weight_pairs(n, k, weights))


if __name__ == "__main__":
    main()
```