```python
import sys

def max_payment(requests):
    # Sort the requests by their end time
    requests.sort(key=lambda x: x[1])
    
    # Initialize a list to store the maximum payment for each request
    max_payments = [0] * len(requests)
    
    # The maximum payment for the first request is the payment of the first request
    max_payments[0] = requests[0][2]
    
    # For each request, find the maximum payment of the previous requests that do not conflict with it
    for i in range(1, len(requests)):
        max_prev_payment = 0
        for j in range(i):
            if requests[j][1] <= requests[i][0]:
                max_prev_payment = max(max_prev_payment, max_payments[j])
        max_payments[i] = max(max_payments[i-1], max_prev_payment + requests[i][2])
    
    # The maximum total payment is the maximum payment of the last request
    return max_payments[-1]

def main():
    n = int(sys.stdin.readline())
    requests = []
    for _ in range(n):
        si, ei, vi = map(int, sys.stdin.readline().split())
        requests.append((si, ei, vi))
    
    print(max_payment(requests))

if __name__ == "__main__":
    main()
```