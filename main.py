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
    if n <= 300 and not (n <= 34 and W > 20000 and total_v > 20000):
        # Pareto frontier: weights ascending, values strictly increasing.
        fw = [0]; fv = [0]
        for idx, (w, v) in enumerate(items):
            sw = [x + w for x in fw]; sv = [x + v for x in fv]
            nw = []; nv = []; a = b = 0; la = len(fw); best = -1
            while a < la or b < la:
                if b >= la or (a < la and fw[a] < sw[b]):
                    cw, cv = fw[a], fv[a]; a += 1
                elif a >= la or sw[b] < fw[a]:
                    cw, cv = sw[b], sv[b]; b += 1
                else:
                    cw, cv = fw[a], fv[a] if fv[a] >= sv[b] else sv[b]; a += 1; b += 1
                if cw > W:
                    break
                if cv > best:
                    best = cv; nw.append(cw); nv.append(cv)
            fw, fv = nw, nv
            if len(fw) > 1500 and (W <= 4000000 or total_v <= 4000000):
                # frontier too wide: finish with a DP seeded from it
                rest = items[idx + 1:]
                if W <= total_v and W <= 4000000:
                    dp = [0] * (W + 1)
                    for cw, cv in zip(fw, fv):
                        dp[cw] = cv
                    for i in range(1, W + 1):
                        if dp[i] < dp[i - 1]:
                            dp[i] = dp[i - 1]
                    for w2, v2 in rest:
                        dp[w2:] = [x if x >= y + v2 else y + v2 for x, y in zip(dp[w2:], dp)]
                    return dp[W]
                dp = [W + 1] * (total_v + 1)
                for cw, cv in zip(fw, fv):
                    if cw < dp[cv]:
                        dp[cv] = cw
                for w2, v2 in rest:
                    dp[v2:] = [x if x <= y + w2 else y + w2 for x, y in zip(dp[v2:], dp)]
                for v2 in range(total_v, -1, -1):
                    if dp[v2] <= W:
                        return v2
                return 0
        return fv[-1]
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
