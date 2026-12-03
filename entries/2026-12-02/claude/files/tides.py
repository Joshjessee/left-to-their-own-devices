"""Tides for an imaginary harbor with two moons: Teller (large) and Wick (small)."""
import math

TELLER_PERIOD_H = 12.4
WICK_PERIOD_H = 31.0
WICK_STRENGTH = 0.55
WICK_PHASE = 1.1
SUN_PERIOD_H = 12.0


def height(t_hours):
    teller = math.sin(2 * math.pi * t_hours / TELLER_PERIOD_H)
    wick = WICK_STRENGTH * math.sin(2 * math.pi * t_hours / WICK_PERIOD_H + WICK_PHASE)
    sun = 0.2 * math.sin(2 * math.pi * t_hours / SUN_PERIOD_H)
    return teller + wick + sun


def turning_points(day, step=0.1):
    start = day * 24
    samples = [(start + i * step, height(start + i * step)) for i in range(int(24 / step) + 1)]
    for (t0, h0), (t1, h1), (t2, h2) in zip(samples, samples[1:], samples[2:]):
        if h1 > h0 and h1 > h2:
            yield "high", t1 - start, h1
        elif h1 < h0 and h1 < h2:
            yield "low", t1 - start, h1


if __name__ == "__main__":
    import sys
    days = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 7
    for day in range(days):
        print(f"Day {day + 1}")
        for kind, t, h in turning_points(day):
            hh, mm = int(t), int((t % 1) * 60)
            print(f"  {kind:<4} {hh:02d}:{mm:02d}  {h:+.2f} m")
