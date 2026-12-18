import os


def solve(chunk):
    if chunk[-1:] == b"\n":
        chunk = chunk[:-1]
    w = chunk.find(b"\n")
    if w < 0:
        w = len(chunk)
    stride = w + 1
    # Pad with a wall row above and below; the newline at each row end
    # already blocks moves off the left and right edges.
    g = bytearray(b"#" * stride + chunk + b"\n" + b"#" * stride)
    start = g.find(83)  # S
    goal = g.find(69)  # E
    g[start] = 35
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for i in frontier:
            for n in (i - 1, i + 1, i - stride, i + stride):
                c = g[n]
                if c == 46:  # .
                    g[n] = 35
                    append(n)
                elif n == goal:
                    return dist
        frontier = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
