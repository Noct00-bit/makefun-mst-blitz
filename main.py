import heapq
import os
import sys


def solve(data):
    it = list(map(int, data.split()))
    if len(it) < 2:
        return -1
    n = it[0]
    m = it[1]
    if n <= 1:
        return 0
    need = n - 1
    m = min(m, (len(it) - 2) // 3)
    if m < need:
        return -1
    stop = 2 + 3 * m
    us = it[2:stop:3]
    vs = it[3:stop:3]
    ws = it[4:stop:3]

    # A vertex on no edge at all disconnects the graph; two C-speed set
    # passes settle that case without any sorting.
    seen = set(us)
    seen.update(vs)
    if len(seen) < n:
        return -1

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0

    if m > 24 * n:
        # Dense graph: heapify packed edges and pop lazily, so the run
        # stops as soon as the tree is complete instead of sorting every
        # edge. Packing is (w | u | v) in one int; the weight is unpacked
        # only for edges that join the tree.
        shift = 16 if n <= 65536 else (n - 1).bit_length()
        mask = (1 << shift) - 1
        pairmask = (1 << (2 * shift)) - 1
        packed = [(w << (2 * shift)) | (u << shift) | v
                  for u, v, w in zip(us, vs, ws) if u != v]
        if len(packed) < need:
            return -1
        heapq.heapify(packed)
        pop = heapq.heappop
        while packed:
            e = pop(packed)
            code = e & pairmask
            u = code >> shift
            v = code & mask
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> (2 * shift)
                taken += 1
                if taken == need:
                    return total
        return -1

    # General case: sort edge indices by weight. The key is the weight
    # list's own __getitem__, so key extraction and comparisons run in C;
    # loops are skipped in the Kruskal pass itself.
    idx = list(range(m))
    idx.sort(key=ws.__getitem__)
    for i in idx:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    name = None
    for x in names:
        if x.endswith(".in"):
            name = x
            break
    if name is None and names:
        name = names[0]
    if name is None:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open(out, "w") as f:
        f.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
