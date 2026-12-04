```python
import sys

def max_payment(requests):
    # Sort the requests by their end time
    requests.sort(key=lambda x: x[1])

    # Initialize a list to store the maximum payment for each request
    max_payments = [0] * len(requests)

    # The maximum payment for the first request is the payment of the first request
    max_payments[0] = requests[0][2]

    # For each request
    for i in range(1, len(requests)):
        # Initialize the maximum payment for this request to be the payment of this request
        max_payment = requests[i][2]

        # For each previous request
        for j in range(i):
            # If the previous request does not conflict with this request
            if requests[j][1] <= requests[i][0]:
                # Update the maximum payment for this request
                max_payment = max(max_payment, max_payments[j] + requests[i][2])

        # Update the maximum payment for this request
        max_payments[i] = max(max_payments[i-1], max_payment)

    # Return the maximum payment for the last request
    return max_payments[-1]

# Read the number of requests
n = int(sys.stdin.readline())

# Read the requests
requests = []
for _ in range(n):
    si, ei, vi = map(int, sys.stdin.readline().split())
    requests.append((si, ei, vi))

# Print the maximum total payment
print(max_payment(requests))
```