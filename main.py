import os

def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    # (weight, u, v) tuples sort by weight with no key function calls.
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    if edges:
        w_max = max(edges)[0]
        if w_max <= 4096 and len(edges) > 20000:
            # Tiny repeated weights (the 1/2/3 case): counting sort beats
            # comparison sort and touches each edge once.
            buckets = [[] for _ in range(w_max + 1)]
            for e in edges:
                buckets[e[0]].append(e)
            edges = [e for bucket in buckets for e in bucket]
        else:
            edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    par = parent
    siz = size
    for w, u, v in edges:
        # Find with path halving, inlined for both endpoints.
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru == rv:
            continue
        if siz[ru] < siz[rv]:
            ru, rv = rv, ru
        par[rv] = ru
        siz[ru] += siz[rv]
        total += w
        taken += 1
        if taken == need:
            break
    answer = total if taken == need else -1
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")

if __name__ == "__main__":
    solve()
