"""Replay the forbidden-displacement method on two short released blocks."""
from verify import witnesses, valid

def join(a,b):
    a = tuple(x-1 for x in a)
    b = tuple(x-1 for x in b)
    # Bit i marks a forbidden shift D=i. Negative D is irrelevant.
    bits = sum(1 << x for x in a)
    rev = sum(1 << (b[-1]-x) for x in b)
    # Use masks for A+B and -(A+B), then shift by the doubled midpoint.
    plus = minus = 0
    m = a[-1]+b[-1]
    for z in b:
        plus |= bits << z
    for x in a:
        minus |= rev << (a[-1]-x)
    bad = 0
    for y in a:
        bad |= (minus << (2*y)) >> m
    for y in b:
        bad |= plus >> (2*y)
    d = a[-1]+1
    while (bad >> d) & 1:
        d += 1
    return tuple(x+1 for x in a)+tuple(d+x+1 for x in b)

if __name__ == '__main__':
    a = witnesses()
    for i in sorted(a)[:4]:
        for j in sorted(a)[:4]:
            b = join(a[i],a[j])
            if not valid(b):raise ValueError((i,j))
            print(f'{i}+{j}: {len(b)} elements through {b[-1]}')
