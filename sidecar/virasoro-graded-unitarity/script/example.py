"""Exact small examples for Sections 1, 6, 7 and Appendix A. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def partitions(h, top):
    """Nonincreasing positive mode sizes, each at least two."""
    if h == 0:
        yield ()
    for n in range(min(h, top), 1, -1):
        for tail in partitions(h - n, n):
            yield (n,) + tail


def admissible(word, m):
    return all(a >= b + 2 for a, b in zip(word, word[m:]))


def shifted(word):
    """Action of L_1. Keep word order. A resulting L_{-1} acts on the suffix."""
    out = Counter()
    for i, n in enumerate(word):
        if n > 2:
            out[word[:i] + (n - 1,) + word[i + 1:]] += n + 1
        else:
            for j in range(i + 1, len(word)):
                t = word[j]
                out[word[:i] + word[i + 1:j] + (t + 1,) + word[j + 1:]] += 3 * (t - 1)
    return out


@lru_cache(None)
def tower(word):
    result = [{word: 1}]
    while result[-1]:
        step = Counter()
        for u, a in result[-1].items():
            for v, b in shifted(u).items():
                step[v] += a * b
        result.append(step)
    return result[:-1]


def forms(charge):
    @lru_cache(None)
    def moment(modes):
        if not modes:
            return F(1)
        r, rest = modes[0], modes[1:]
        if r < 0 or sum(modes):
            return F(0)
        value = F(0)
        for i, s in enumerate(rest):
            left, right = rest[:i], rest[i + 1:]
            value += (r - s) * moment(left + (r + s,) + right)
            if r + s == 0:
                value += charge * F(r ** 3 - r, 12) * moment(left + right)
        return value

    def radial(u, v):
        return moment(u[::-1] + tuple(-s for s in v))

    def plane(u, v):
        value = F(0)
        for j, (left, right) in enumerate(zip(tower(u), tower(v))):
            value += sum(a * b * radial(x, y)
                         for x, a in left.items() for y, b in right.items()) / F(factorial(j)**2)
        return value

    return radial, plane


def rank(matrix):
    rows = [list(row) for row in matrix]
    k = 0
    if not rows:
        return 0
    for col in range(len(rows[0])):
        i = next((idx for idx in range(k, len(rows)) if rows[idx][col]), None)
        if i is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        for j in range(k + 1, len(rows)):
            scale = rows[j][col] / rows[k][col]
            rows[j] = [x - scale * y for x, y in zip(rows[j], rows[k])]
        k += 1
    return k


def signed_pivots(matrix, words, m):
    """Orthogonalize admissible words in length order and test every skipped row."""
    g = [list(row) for row in matrix]
    pivots = []
    for i, word in enumerate(words):
        if not admissible(word, m):
            require(not any(g[i]), ('unexpected residual', word))
            continue
        pivot = g[i][i]
        require((-1)**len(word) * pivot > 0, ('wrong sign', word, pivot))
        pivots.append((-1)**len(word))
        row = g[i]
        g = [[x - row[a] * row[b] / pivot for b, x in enumerate(line)]
             for a, line in enumerate(g)]
    require(not any(any(row) for row in g), 'final residual')
    return sum(pivots)


def signature_coefficients(m, limit):
    """Truncate (7.1) independently by expanding each reciprocal product."""
    result = [0] * (limit + 1)
    for differences in product(range(limit // 2 + 1), repeat=m):
        tails = [sum(differences[i:]) for i in range(m)]
        energy = sum(n * n + n for n in tails)
        if energy > limit:
            continue
        poly = [0] * (limit + 1)
        poly[energy] = (-1)**sum(tails)
        for d in differences:
            for i in range(1, d + 1):
                for j in range(i, limit + 1):
                    poly[j] += poly[j - i]
        result = [x + y for x, y in zip(result, poly)]
    return result


def check(q, limit=10):
    c = 13 - F(12, q) - 3 * q
    m = (q - 3) // 2
    radial, plane = forms(c)
    require(plane((), ()) == 1, 'vacuum')
    require(plane((2,), (2,)) == radial((2,), (2,)) == c / 2, 'stress tensor')
    require(radial((3,), (3,)) == 2 * c and plane((3,), (3,)) == 10 * c, 'translation')
    v, w = (4,), (2, 2)
    u = c * (5 * c + 22) / 10
    for form in (radial, plane):
        require(form(w, v) == F(3, 5) * form(v, v), 'orthogonalization')
        require(form(w, w) - F(3, 5) * form(v, w) == u, 'weight four')
    expected = signature_coefficients(m, limit)
    count = 0
    for h in range(limit + 1):
        words = sorted(partitions(h, h), key=lambda x: (len(x), not admissible(x, m), x))
        s, b = ([[form(x, y) for y in words] for x in words] for form in (radial, plane))
        for matrix in (s, b):
            require(matrix == [list(row) for row in zip(*matrix)], ('symmetry', q, h))
            require(signed_pivots(matrix, words, m) == expected[h], ('signature', q, h))
        for p in range(h // 2 + 1):
            n = sum(len(wd) <= p for wd in words)
            block = [row[:n] for row in b[:n]]
            # The left kernels coincide exactly when all three ranks coincide.
            union = [x + y for x, y in zip(s[:n], block)]
            require(rank(s[:n]) == rank(block) == rank(union), ('radicals', q, h, p))
            count += 1
    print(f'Q={q}, c={c}, B4(u,u)={u}, signature[0..{limit}]={expected}, steps={count}')
    return count


if __name__ == '__main__':
    print('Total steps checked =', sum(check(q) for q in (5, 7, 9)))
