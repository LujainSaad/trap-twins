```python
import sys

def max_payment(requests):
    """
    This function calculates the maximum total payment that can be achieved by choosing a set of non-conflicting requests.

    :param requests: A list of requests, where each request is a tuple of (start_time, end_time, payment)
    :return: The maximum total payment
    """
    # Sort the requests by their end times
    requests.sort(key=lambda x: x[1])

    # Initialize a list to store the maximum total payment up to each request
    max_payments = [0] * len(requests)

    # The maximum total payment up to the first request is the payment of the first request
    max_payments[0] = requests[0][2]

    # For each request, calculate the maximum total payment up to this request
    for i in range(1, len(requests)):
        # Initialize the maximum total payment up to this request to be the payment of this request
        max_payments[i] = requests[i][2]

        # For each previous request, check if it conflicts with the current request
        for j in range(i):
            # If the previous request does not conflict with the current request, update the maximum total payment
            if requests[j][1] <= requests[i][0]:
                max_payments[i] = max(max_payments[i], max_payments[j] + requests[i][2])

    # The maximum total payment is the maximum of the maximum total payments up to each request
    return max(max_payments)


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