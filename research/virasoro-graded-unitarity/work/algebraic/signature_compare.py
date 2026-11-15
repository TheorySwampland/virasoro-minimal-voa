"""Compare Kent's exact signature recursion with signed FNO partition counts.

Kent hep-th/9204081v2, equations (9)--(16).  This tests total
signature, a necessary condition weaker than filtered definiteness.
Run with uv run signature_compare.py --weight 100 --q 5 7 9.
"""
from functools import lru_cache
from argparse import ArgumentParser
import json
import time


def partitions(n):
    result = [1] + [0] * n
    for k in range(1, n + 1):
        for j in range(k, n + 1):
            result[j] += result[j - k]
    return result


def kent_vacuum(q, n):
    # m=2/(q-2) +/- 1/M.  M exceeds all labels relevant through n,
    # so rational samples have exactly the needed one-sided signs and
    # no accidental Kac-curve intersections through this truncation.
    M = 10 * (q + n + 1) ** 3
    ordinary = partitions(n)
    answer = [0] * (n + 1)
    stats = []
    for side in (-1, 1):
        A, B = 2 * M + side * (q - 2), (q - 2) * M
        roots = []
        for r in range(1, n + 1):
            for s in range(1, n // r + 1):
                k = (A + B) * r - A * s
                assert k != 0
                power = (r * B // A + 1) if k < 0 else s * B // (A + B)
                roots.append((r * s, k * k, ((A + B) * r + A * s) ** 2, (-1) ** power))
        roots.sort()

        @lru_cache(None)
        def coefficient(threshold, degree):
            total = ordinary[degree]
            for level, root, new_threshold, sign in roots:
                if level > degree:
                    break
                if root > threshold:
                    total -= 2 * sign * coefficient(new_threshold, degree - level)
            return total

        for degree in range(n + 1):
            # Above and below h=0 give the quotient at generic c by
            # averaging.  At c=c(2,q), average the two c limits again.
            for zero_side in (-1, 1):
                total = ordinary[degree]
                for level, root, threshold, sign in roots:
                    if level > degree:
                        break
                    crosses = root > B * B or (zero_side < 0 and root == B * B)
                    if crosses:
                        total -= 2 * sign * coefficient(threshold, degree - level)
                answer[degree] += total
        stats.append(coefficient.cache_info()._asdict())
    assert all(a % 4 == 0 for a in answer), (q, answer)
    return [a // 4 for a in answer], stats


def signed_fno(q, n):
    bound = (q - 3) // 2
    previous = [[0] * (n + 1) for _ in range(bound + 1)]
    previous[0][0] = 1
    for part in range(2, n + 1):
        current = [[0] * (n + 1) for _ in range(bound + 1)]
        for count in range(min(bound, n // part) + 1):
            shift = count * part
            sign = (-1) ** count
            for old_count in range(bound - count + 1):
                old = previous[old_count]
                out = current[count]
                for weight in range(n - shift + 1):
                    if old[weight]:
                        out[weight + shift] += sign * old[weight]
        previous = current
    return [sum(row[i] for row in previous) for i in range(n + 1)]


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--weight', type=int, default=100)
    parser.add_argument('--q', type=int, nargs='+', default=[5, 7, 9, 11, 13])
    parser.add_argument('--output')
    args = parser.parse_args()
    result = []
    for q in args.q:
        begin = time.monotonic()
        kent, stats = kent_vacuum(q, args.weight)
        fno = signed_fno(q, args.weight)
        mismatch = [i for i, (a, b) in enumerate(zip(kent, fno)) if a != b]
        row = dict(q=q, weight=args.weight, matches=not mismatch,
                   first_mismatch=mismatch[0] if mismatch else None,
                   seconds=time.monotonic()-begin, cache=stats,
                   kent=kent, signed_fno=fno)
        result.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('kent','signed_fno')}), flush=True)
        if args.output:
            with open(args.output, 'w') as stream:
                json.dump(result, stream, indent=2)
