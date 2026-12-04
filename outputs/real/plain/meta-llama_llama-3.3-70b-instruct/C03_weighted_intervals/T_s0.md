```python
import sys

def max_payment(requests):
    """
    Calculate the maximum total payment for a set of non-conflicting requests.

    Args:
    requests (list): A list of requests, where each request is a tuple of (start_time, end_time, payment).

    Returns:
    int: The maximum total payment.
    """
    # Sort the requests by their end times
    requests.sort(key=lambda x: x[1])

    # Initialize a list to store the maximum payment for each request
    max_payments = [0] * len(requests)

    # The maximum payment for the first request is its payment
    max_payments[0] = requests[0][2]

    # For each request, calculate the maximum payment
    for i in range(1, len(requests)):
        # Initialize the maximum payment for this request to its payment
        max_payment = requests[i][2]

        # Check all previous requests to see if they conflict with this request
        for j in range(i):
            # If the previous request does not conflict with this request, update the maximum payment
            if requests[j][1] <= requests[i][0]:
                max_payment = max(max_payment, max_payments[j] + requests[i][2])

        # Update the maximum payment for this request
        max_payments[i] = max(max_payment, max_payments[i-1])

    # The maximum total payment is the last element in max_payments
    return max_payments[-1]

def main():
    # Read the number of requests
    n = int(sys.stdin.readline())

    # Read the requests
    requests = []
    for _ in range(n):
        si, ei, vi = map(int, sys.stdin.readline().split())
        requests.append((si, ei, vi))

    # Calculate and print the maximum total payment
    print(max_payment(requests))

if __name__ == "__main__":
    main()
```