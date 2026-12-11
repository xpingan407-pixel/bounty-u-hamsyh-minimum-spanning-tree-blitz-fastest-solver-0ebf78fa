import os


def main():
    input_dir = "/input"
    output_dir = "/output"
    files = [name for name in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, name))]
    if len(files) != 1:
        raise RuntimeError("/input must contain exactly one file")

    input_path = os.path.join(input_dir, files[0])
    output_path = os.path.join(output_dir, os.path.splitext(files[0])[0] + ".out")

    with open(input_path, "r", encoding="utf-8") as f:
        data = list(map(int, f.read().split()))

    if not data:
        result = "-1\n"
    else:
        n, m = data[0], data[1]
        edges = []
        pos = 2
        for _ in range(m):
            u, v, w = data[pos], data[pos + 1], data[pos + 2]
            edges.append((w, u, v))
            pos += 3

        parent = list(range(n + 1))
        rank = [0] * (n + 1)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total = 0
        used = 0
        for w, u, v in sorted(edges):
            ru, rv = find(u), find(v)
            if ru == rv:
                continue
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            used += 1
            if used == n - 1:
                break

        result = f"{total}\n" if n <= 1 or used == n - 1 else "-1\n"

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result)


if __name__ == "__main__":
    main()
#kruskal
