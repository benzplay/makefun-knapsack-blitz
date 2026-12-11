import os
from bisect import bisect_right

def solve_case(items, W):
    # items: usable (weight<=W), value>0
    total_w = 0; total_v = 0
    for w, v in items:
        total_w += w; total_v += v
    if total_w <= W:
        return total_v
    n = len(items)
    # cost estimates for the three exact methods
    cap_cost = n * W if W <= 4000000 else 1 << 62
    val_cost = n * total_v if total_v <= 4000000 else 1 << 62
    mitm_cost = (1 << ((n + 1) // 2)) * 4 if n <= 40 else 1 << 62
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        dp = [0] * (W + 1)
        for w, v in items:
            dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
        return dp[W]
    if val_cost <= mitm_cost:
        INF = W + 1
        dp = [INF] * (total_v + 1); dp[0] = 0
        for w, v in items:
            dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
        for v in range(total_v, -1, -1):
            if dp[v] <= W:
                return v
        return 0
    # meet in the middle
    h = n // 2
    left = [(0, 0)]
    for w, v in items[:h]:
        left += [(a + w, b + v) for a, b in left if a + w <= W]
    right = [(0, 0)]
    for w, v in items[h:]:
        right += [(a + w, b + v) for a, b in right if a + w <= W]
    right.sort()
    rw = []; rv = []; best = -1
    for w, v in right:
        if v > best:
            best = v; rw.append(w); rv.append(v)
    ans = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans

def main():
    name = os.listdir('/input')[0]
    data = list(map(int, open('/input/' + name, 'rb').read().split()))
    it = iter(data)
    t = next(it, 0)
    out = []
    for _ in range(t):
        n = next(it); W = next(it)
        items = []
        for _ in range(n):
            w = next(it); v = next(it)
            if w <= W and v:
                items.append((w, v))
        out.append(str(solve_case(items, W)) if items else '0')
    open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(out) + '\n')

main()
