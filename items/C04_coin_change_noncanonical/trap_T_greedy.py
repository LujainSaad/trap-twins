# Trap: greedy, largest coin first.
n, X = map(int, input().split())
c = list(map(int, input().split()))
cnt = 0
for v in reversed(c):
    cnt += X // v
    X %= v
print(cnt)
