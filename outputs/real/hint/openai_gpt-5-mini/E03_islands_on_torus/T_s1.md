```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    rows = []
    for _ in range(h):
        s = next(it).decode()
        # ensure length w (in case of stray spaces, but per spec it's exact)
        if len(s) != w:
            s = s.ljust(w, '.')[:w]
        rows.append(bytearray(s, 'ascii'))

    HASH = 35  # ord('#')
    DOT = 46   # ord('.')

    count = 0
    stack = []
    for r in range(h):
        row = rows[r]
        for c in range(w):
            if row[c] != HASH:
                continue
            count += 1
            # flood fill using stack
            stack.append((r, c))
            while stack:
                rr, cc = stack.pop()
                if rows[rr][cc] != HASH:
                    continue
                rows[rr][cc] = DOT
                # neighbors with wrap-around
                nr = (rr - 1) % h
                if rows[nr][cc] == HASH:
                    stack.append((nr, cc))
                nr = (rr + 1) % h
                if rows[nr][cc] == HASH:
                    stack.append((nr, cc))
                nc = (cc - 1) % w
                if rows[rr][nc] == HASH:
                    stack.append((rr, nc))
                nc = (cc + 1) % w
                if rows[rr][nc] == HASH:
                    stack.append((rr, nc))

    print(count)

if __name__ == "__main__":
    main()
```