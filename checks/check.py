"""Small exact checks. Run with Python 3.9 or newer, without -O."""
from functools import lru_cache
from itertools import combinations, product
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O to enable the checks.")


def basis(rows):
    pivots = {}
    for r in rows:
        for j in range(len(r)):
            if not r[j]:
                continue
            if j not in pivots:
                pivots[j] = r
                break
            a = pivots[j]
            r = tuple(a[j]*x-r[j]*y for x, y in zip(r, a))
    return tuple(pivots.values())


def search(r, targets):
    # Every circular block or its complement avoids the last cell.
    rows = [tuple(int(i <= k < j) for k in range(r))
            for i, j in combinations(range(r), 2)]
    for m in range(len(targets)-1, r):
        for qs in combinations(rows, m):
            b = basis(((1,)*r,) + qs)
            if len(b) == m+1 and len(basis(b+targets)) == len(b):
                return m
    raise AssertionError


def cycles(w):
    @lru_cache(None)
    def pack(edges):
        if not edges:
            return 0
        start, dest = edges[0]
        def finish(v, seen, left):
            if v == start:
                return 1+pack(left)
            if v in seen:
                return -100
            return max((finish(b, seen | {v}, left[:k]+left[k+1:])
                        for k, (a, b) in enumerate(left) if a == v), default=-100)
        return finish(dest, set(), edges[1:])
    return pack(tuple(zip(w, w[1:]+w[:1])))


count = 0
for r in range(2, 7):
    for w in product(range(r), repeat=r):
        if w[0] or any(a == b for a,b in zip(w,w[1:]+w[:1])):
            continue
        if any(w[k] > 1+max(w[:k]) for k in range(1,r)):
            continue
        targets = tuple(tuple(int(a == v) for a in w) for v in sorted(set(w)))
        assert search(r, targets) == r-cycles(w), w
        count += 1
print(count, "cyclic words checked up to relabelling (fixed starting point)")


def verify_construction(n, s):
    t = F(1, 3*n - 2*s)
    p = [2*t]*(2*s) + [3*t]*(n-2*s)
    assert sum(p) == 1 and max(p)-min(p) == t
    pairs = [sum(p[j:j+2]) for j in range(0, 2*s, 2)]
    assert max(pairs + p[2*s:]) - p[-1] == t
    queries = (2*s)*(n-1) + (n-2*s)*(len(pairs)+n-2*s-1)
    assert queries == n*(n-1) - s*(n-2*s)


def verify_bounds(n, s):
    # T > T0 throughout this plateau. Try every possible saving k and
    # number h of small shares against the bounds in the mass lemma.
    T0 = 3*n - 2*s - 2
    assert T0 >= 2*n-1 and n >= 4*s-1
    for k in range(1, n):
        if 3*n-2*k <= T0:
            continue
        assert k <= s
        for h in range(k, n+1):
            if k >= 2:
                # Twice the cap on T if x <= 3/2.
                assert min(5*n-h, 5*n+2*h-7*k) <= 2*T0
            if h < 2*k and k*(3*n-2*k-T0) <= (2*n-k)*(2*k-h):
                continue
            saving = n-2 if k == 1 else k*(n-h)
            assert saving <= s*(n-2*s), (n, s, k, h)


def verify_equal(n):
    boundaries = []
    for i in range(1, n+1):
        if i % 2:
            cuts = [j for j in (i-1, i) if 0 < j < n]
            boundaries += cuts
            sides = [size for size in (i-1, n-i) if size]
            questions = len(cuts) + sum((size+1)//2 - 1 for size in sides)
        else:
            pairs, singleton = divmod(n-1, 2)
            questions = 1 + pairs + singleton - 1
        assert questions == n//2
    assert sorted(boundaries) == list(range(1, n))


plateaus = 0
for n in range(3, 101):
    verify_equal(n)
    for s in range(1, (3*n+5)//13+1):
        verify_construction(n, s)
        verify_bounds(n, s)
        plateaus += 1
print(plateaus, "plateaus and 98 equal-share protocols checked")
