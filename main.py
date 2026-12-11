import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    # nums layout: n, m, then m triples (u, v, w).
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    # Kruskal: process edges lightest-first, union by size.

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, a, b in edges:
        if a == b:
            continue
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        ra = a
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        rb = b
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            total += w
            taken += 1
            if taken == need:
                break

    ans = str(total) if taken == need else "-1"
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(ans + "\n")

main()
