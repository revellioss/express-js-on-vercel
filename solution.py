import sys

def solve():
    data = sys.stdin.read().split('\n')
    idx = 0

    n = int(data[idx]); idx += 1
    q = int(data[idx]); idx += 1

    table = [[] for _ in range(n)]

    _X = 263
    _MOD = 1000000007

    def poly_hash(s):
        h, power = 0, 1
        for c in s:
            h = (h + ord(c) * power) % _MOD
            power = power * _X % _MOD
        return h % n

    out = []
    for _ in range(q):
        line = data[idx].strip(); idx += 1
        op, s = line.split(maxsplit=1)

        if op == 'add':
            h = poly_hash(s)
            if s not in table[h]:
                table[h].insert(0, s)
        elif op == 'del':
            h = poly_hash(s)
            if s in table[h]:
                table[h].remove(s)
        elif op == 'find':
            h = poly_hash(s)
            out.append('yes' if s in table[h] else 'no')
        elif op == 'check':
            i = int(s)
            out.append(' '.join(table[i]))

    print('\n'.join(out))

solve()
