"""Reproduce every worked example in "Latency vs. Jitter"
(H. H. Nuha and D. Adidrana, WSEAS Transactions on Signal Processing).

Run:  python latency_jitter_examples.py
"""
import math
import statistics

from scipy.stats import lognorm, norm


def case1():
    """Case 1: constant-delay fiber link (latency only, zero jitter)."""
    d, v, rate, bits = 1_000e3, 2e8, 1e9, 12_000
    d_prop = d / v * 1e3          # ms
    d_trans = bits / rate * 1e3   # ms
    print("Case 1")
    print(f"  d_prop  = {d_prop:.3f} ms")
    print(f"  d_trans = {d_trans:.3f} ms")
    print(f"  L       = {d_prop + d_trans:.3f} ms, jitter = 0 ms")


def case2():
    """Case 2: queuing-dominated link, IPDV vs. standard deviation."""
    delays = [22, 25, 21, 30, 24]
    ipdv = [b - a for a, b in zip(delays, delays[1:])]
    print("Case 2")
    print(f"  mean latency          = {statistics.mean(delays):.2f} ms")
    print(f"  IPDV (RFC 3393)       = {ipdv} ms")
    print(f"  mean |IPDV|           = {sum(map(abs, ipdv)) / len(ipdv):.2f} ms")
    print(f"  sample std (n-1)      = {statistics.stdev(delays):.2f} ms")


def case3():
    """Case 3: RFC 3550 smoothed interarrival jitter."""
    send = [0, 20, 40, 60]
    recv = [5, 28, 46, 72]
    j = 0.0
    print("Case 3")
    for i in range(1, len(send)):
        d = (recv[i] - recv[i - 1]) - (send[i] - send[i - 1])
        j += (abs(d) - j) / 16
        print(f"  D({i},{i + 1}) = {d:+d} ms -> J_{i + 1} = {j:.4f} ms")


def case4():
    """Case 4: terrestrial fiber vs. GEO satellite propagation."""
    l_fiber = 4_000e3 / 2e8 * 1e3
    l_geo = 2 * 35_786e3 / 3e8 * 1e3
    print("Case 4")
    print(f"  L_fiber = {l_fiber:.1f} ms, L_GEO = {l_geo:.1f} ms, ratio = {l_geo / l_fiber:.1f}x")


def case5():
    """Case 5: jitter-buffer sizing under Gaussian vs. lognormal delay."""
    mean, std, k = 40.0, 8.0, 3
    b = mean + k * std
    s2 = math.log(1 + (std / mean) ** 2)
    s, mu = math.sqrt(s2), math.log(mean) - s2 / 2
    ln = lognorm(s, scale=math.exp(mu))
    target = norm.sf(k)
    print("Case 5")
    print(f"  B = mean + 3*std = {b:.0f} ms")
    print(f"  lognormal parameters: s = {s:.4f}, mu = {mu:.4f}")
    print(f"  late-packet rate, Gaussian  = {100 * target:.3f} %")
    print(f"  late-packet rate, lognormal = {100 * ln.sf(b):.3f} %")
    print(f"  lognormal deadline for {100 * target:.3f} % late = {ln.isf(target):.1f} ms")
    return 100 * target, 100 * ln.sf(b)


def emodel(late_rates):
    """Section 4.2: E-model (Cole-Rosenbluth simplification, G.711 with PLC)."""
    def mos(r):
        return 1 + 0.035 * r + 7e-6 * r * (r - 60) * (100 - r)

    def i_d(d):
        return 0.024 * d + 0.11 * (d - 177.3) * (d > 177.3)

    print("E-model")
    for d in (150, 250):
        r = 94.2 - i_d(d)
        print(f"  one-way delay {d} ms: R = {r:.1f}, MOS = {mos(r):.2f}")
    for label, p in zip(("Gaussian", "lognormal"), late_rates):
        ie_eff = 95 * p / (p + 25.1)
        print(f"  {label:9s} late loss {p:.3f} % -> Ie,eff = {ie_eff:.2f}")


if __name__ == "__main__":
    case1()
    case2()
    case3()
    case4()
    emodel(case5())
