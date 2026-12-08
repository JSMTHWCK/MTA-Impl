import numpy as np
from structs import OPS

def holds(c, eta):
    return OPS[c.op](eta[c.clock], c.const)

def max_reach(mta, T, N):
    clk = mta.clocks[0]
    h = 1.0 / N
    try:
         c = max(k.const for es in mta.edges.values() for e in es for k in e.guard)
    except:
        c = 0
    K, M = c * N, T * N
    L = {l : i for i, l in enumerate(mta.locations)}

    def enabled(l,r):
        eta = {clk : r + 0.5}
        return [e for e in mta.edges.get(l, [])
                if all(holds(g, eta) for g in e.guard)]

    en = {(l, r): enabled(l, r) for l in mta.locations for r in range(c + 1)}
    Y = np.zeros((len(L), K + 1, M + 1))
    for n in range(M - 1, -1, -1):
        base = np.zeros((len(L), K + 1))
        jumpers = []
        for l in mta.locations:
            li = L[l]
            if l in mta.goal:
                continue
            for k in range(K + 1):
                r = min(k // N, c)
                b = (r + 1) * N - k if r < c else 10**9   # steps to boundary
                b = min(b, M - n)                         # deadline caps it
                lam = mta.rate[l] if en[(l, r)] else 0.0  # Lambda(v)
                base[li, k] = np.exp(-lam * h) * Y[li, min(k + 1, K), n + 1]
                if b > 1 and en[(l, r)]:                  # case (i): jump possible
                    jumpers.append((li, k, r, lam))
                # b <= 1: case (iii), delay only; base already holds it
        layer = base.copy()
        for g in mta.goal:
            layer[L[g], :] = 1.0

        # jumps keep t fixed, so each layer is a least-fixpoint problem
        for _ in range(100000):
            delta = 0.0
            for li, k, r, lam in jumpers:
                l = mta.locations[li]
                best = max(
                    sum(br.prob * layer[L[br.target], 0 if clk in br.resets else k]
                        for br in e.branches)
                    for e in en[(l, r)])
                new = base[li, k] + (1 - np.exp(-lam * h)) * best
                delta = max(delta, abs(new - layer[li, k]))
                layer[li, k] = new
            if delta < 1e-13:
                break
        Y[:, :, n] = layer

    return Y[L[mta.init], 0, 0]