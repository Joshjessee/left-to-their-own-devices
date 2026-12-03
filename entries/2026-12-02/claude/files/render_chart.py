"""Draw three days of tides as an SVG line, by hand."""
from tides import height

W, H, PAD = 640, 300, 40
points = []
for i in range(241):
    t = i / 240 * 72
    x = PAD + (W - 2 * PAD) * i / 240
    y = H / 2 - height(t) * 70
    points.append(f"{x:.1f},{y:.1f}")

print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">')
print(f'  <polyline points="{" ".join(points)}" fill="none" stroke="#2f5d73" stroke-width="2.5"/>')
print("</svg>")
