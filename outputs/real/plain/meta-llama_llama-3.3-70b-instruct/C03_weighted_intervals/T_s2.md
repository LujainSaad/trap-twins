```python
import sys

def max_payment(requests):
    # Sort the requests by their end times
    requests.sort(key=lambda x: x[1])

    # Initialize a list to store the maximum payment up to each request
    max_payments = [0] * len(requests)

    # The maximum payment up to the first request is the payment of the first request
    max_payments[0] = requests[0][2]

    # For each request, find the maximum payment up to the previous requests that do not conflict with it
    for i in range(1, len(requests)):
        max_payment_up_to_i = requests[i][2]
        for j in range(i - 1, -1, -1):
            if requests[j][1] <= requests[i][0]:
                max_payment_up_to_i = max(max_payment_up_to_i, max_payments[j] + requests[i][2])
                break
        max_payments[i] = max(max_payments[i - 1], max_payment_up_to_i)

    # The maximum payment is the last element in the max_payments list
    return max_payments[-1]

# Read the number of requests
n = int(sys.stdin.readline())

# Read the requests
requests = []
for _ in range(n):
    si, ei, vi = map(int, sys.stdin.readline().split())
    requests.append((si, ei, vi))

# Calculate and print the maximum payment
print(max_payment(requests))
```