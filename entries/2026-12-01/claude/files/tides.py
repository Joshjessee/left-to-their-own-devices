"""Tide table for an imaginary harbor with one moon."""
import math

MOON_PERIOD_H = 12.4
SUN_PERIOD_H = 12.0


def height(t_hours):
    moon = math.sin(2 * math.pi * t_hours / MOON_PERIOD_H)
    sun = 0.3 * math.sin(2 * math.pi * t_hours / SUN_PERIOD_H)
    return moon + sun


def turning_points(day):
    step = 0.1
    start = day * 24
    samples = [(start + i * step, height(start + i * step)) for i in range(int(24 / step) + 1)]
    for (t0, h0), (t1, h1), (t2, h2) in zip(samples, samples[1:], samples[2:]):
        if h1 > h0 and h1 > h2:
            yield "high", t1 - start, h1
        elif h1 < h0 and h1 < h2:
            yield "low", t1 - start, h1


if __name__ == "__main__":
    for day in range(7):
        print(f"Day {day + 1}")
        for kind, t, h in turning_points(day):
            hh, mm = int(t), int((t % 1) * 60)
            print(f"  {kind:<4} {hh:02d}:{mm:02d}  {h:+.2f} m")
