# Reference solution for T: prefix xors + binary trie, O(n * 30).
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    BITS = 30
    child0 = [-1]
    child1 = [-1]

    def insert(x):
        node = 0
        for b in range(BITS - 1, -1, -1):
            if (x >> b) & 1:
                if child1[node] == -1:
                    child1[node] = len(child0)
                    child0.append(-1)
                    child1.append(-1)
                node = child1[node]
            else:
                if child0[node] == -1:
                    child0[node] = len(child0)
                    child0.append(-1)
                    child1.append(-1)
                node = child0[node]

    def query(x):
        node = 0
        res = 0
        for b in range(BITS - 1, -1, -1):
            bit = (x >> b) & 1
            want = child0[node] if bit else child1[node]
            if want != -1:
                res |= 1 << b
                node = want
            else:
                node = child1[node] if bit else child0[node]
        return res

    insert(0)
    pre = 0
    best = 0
    for v in a:
        pre ^= v
        best = max(best, query(pre))
        insert(pre)
    print(best)

main()
