# Minimum spanning tree, fastest solver.
# Reads /input/<id>.in, writes the MST total weight (or -1) to /output/<id>.out.
# Kruskal: parse all ints with map over split, sort edges by weight,
# union-find with path halving and union by size. Stdlib only.
import os
import sys


def solve() -> None:
    name = os.listdir("/input")[0]
    data = open("/input/" + name, "rb").read().split()
    if not data:
        answer = -1
    else:
        nums = list(map(int, data))
        n, m = nums[0], nums[1]
        edges = []
        append = edges.append
        i = 2
        for _ in range(m):
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            i += 3
            if u != v:
                append((w, u, v))
        edges.sort()
        parent = list(range(n))
        size = [1] * n

        total = 0
        taken = 0
        need = n - 1
        par = parent
        for w, u, v in edges:
            # inline find with path halving: avoids two calls per edge
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-2] + "out", "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(1000000)
    solve()
