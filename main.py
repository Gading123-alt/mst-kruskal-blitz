import glob
import json


def main():
    path = glob.glob("/i*/*")[0]
    with open(path, "rb") as fh:
        raw = fh.read()
    nums = json.loads(b"[" + raw.replace(b"\n", b",").replace(b" ", b",")[:-1] + b"]")
    n = nums[0]
    if nums[1] < n - 1:
        with open(path.replace("in", "out"), "w") as fh:
            fh.write("-1\n")
        return
    left = nums[2::3]
    right = nums[3::3]
    weight = nums[4::3]
    order = sorted(range(len(weight)), key=weight.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        x = left[i]
        y = right[i]
        if x == y:
            continue
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        while parent[y] != y:
            parent[y] = parent[parent[y]]
            y = parent[y]
        if x == y:
            continue
        if size[x] < size[y]:
            x, y = y, x
        parent[y] = x
        size[x] += size[y]
        total += weight[i]
        taken += 1
        if taken == need:
            break
    answer = total if taken == need else -1
    with open(path.replace("in", "out"), "w") as fh:
        fh.write(str(answer) + "\n")


main()
