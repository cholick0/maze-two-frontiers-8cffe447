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
    # Mark cells reached from S with 1 and from E with 2, in the grid
    # itself; dist[] remembers how far each reached cell is from its end,
    # so a meeting of the two searches gives the exact path length.
    g[start] = 1
    g[goal] = 2
    dist = [0] * len(g)

    def expand(front, mark, other, nd, best, g=g, dist=dist, stride=stride):
        nxt = []
        append = nxt.append
        for i in front:
            n = i - 1
            c = g[n]
            if c == 46:  # .
                g[n] = mark
                dist[n] = nd
                append(n)
            elif c == other:
                cand = nd + dist[n]
                if cand < best:
                    best = cand
            n = i + 1
            c = g[n]
            if c == 46:
                g[n] = mark
                dist[n] = nd
                append(n)
            elif c == other:
                cand = nd + dist[n]
                if cand < best:
                    best = cand
            n = i - stride
            c = g[n]
            if c == 46:
                g[n] = mark
                dist[n] = nd
                append(n)
            elif c == other:
                cand = nd + dist[n]
                if cand < best:
                    best = cand
            n = i + stride
            c = g[n]
            if c == 46:
                g[n] = mark
                dist[n] = nd
                append(n)
            elif c == other:
                cand = nd + dist[n]
                if cand < best:
                    best = cand
        return nxt, best

    fa = [start]
    fb = [goal]
    da = db = 0
    best = 1 << 30
    while fa and fb and da + db < best:
        if len(fa) <= len(fb):
            da += 1
            fa, best = expand(fa, 1, 2, da, best)
        else:
            db += 1
            fb, best = expand(fb, 2, 1, db, best)
    return best if best < (1 << 30) else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
