"""Simulation of the range of the walk M(2,1,1).

First departure from a site: fair horizontal step. Later departures: fair vertical step.
Prints t = 2^j, the mean of R_t over the runs, its standard error, and the slope log2(mean R_{2t} / mean R_t).

    python range_simulation.py [J] [RUNS] [SEED]
"""
import math
import random
import sys


def run(J, rng):
    """Range at the times 2^0, ..., 2^J. The grid is a torus; the walk is checked not to leave it."""
    steps = 1 << J
    W, H = 4096, 16384
    seen = bytearray(W * H)          # 1 = the first departure has taken place
    x = y = 0
    n = 0                            # number of first departures
    out = []
    target = 1
    bits, left = 0, 0
    mx = my = 0
    pos = 0
    for t in range(1, steps + 1):
        if left == 0:
            bits, left = rng.getrandbits(4096), 4096
        e = 1 if bits & 1 else -1
        bits >>= 1
        left -= 1
        if seen[pos]:
            y += e
            if abs(y) > my:
                my = abs(y)
        else:
            seen[pos] = 1
            n += 1
            x += e
            if abs(x) > mx:
                mx = abs(x)
        pos = (x % W) * H + (y % H)
        if t == target:
            out.append(n + (0 if seen[pos] else 1))
            target *= 2
    assert mx < W // 2 and my < H // 2, (mx, my)
    return out


def main():
    J = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    runs = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed)
    data = [run(J, rng) for _ in range(runs)]
    mean = [sum(d[j] for d in data) / runs for j in range(J + 1)]
    sd = [math.sqrt(sum((d[j] - mean[j]) ** 2 for d in data) / max(1, runs - 1) / runs) for j in range(J + 1)]
    print("j  mean_R  std_error  slope")
    for j in range(J + 1):
        s = math.log2(mean[j + 1] / mean[j]) if j < J else float("nan")
        print(j, round(mean[j], 1), round(sd[j], 1), round(s, 4), flush=True)


main()
