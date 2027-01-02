#!/usr/bin/env python3
"""
Append Night 26 beacons to signals.json:
- STAUROTEUTHIS-CELESTIAL
- PSYCHROPOTES-SAIL
- SEDEVIGINTENNIAL-CORE
- THE-NEW-YEAR-VIGIL
Total active nodes: 102 -> 106
"""

import json

new_beacons = [
  {
    "station": "STAUROTEUTHIS-CELESTIAL",
    "depth": "-2,450m",
    "color": "#38bdf8",
    "epoch": "Night 026",
    "text": "An umbrella of deep starlight unfurled in the bathypelagic calm. Every sucker has transformed into a glowing photophore, ringing in the New Year with constellations of cold blue fire."
  },
  {
    "station": "PSYCHROPOTES-SAIL",
    "depth": "-5,200m",
    "color": "#e879f9",
    "epoch": "Night 026",
    "text": "A vibrant gummy squirrel gliding over the hadal silt. Raising its towering dorsal sail into the boundary current, it catches the midnight drift to sail across the trench floor into 2027."
  },
  {
    "station": "SEDEVIGINTENNIAL-CORE",
    "depth": "-10,940m",
    "color": "#34d399",
    "epoch": "Night 026",
    "text": "Stratum XXVI: 109.6 centimeters (1.096 meters) of continuous hadal stratigraphy! Cruciform calcitic ossicles and 470 nm bioluminescent photophore lenses commemorating twenty-six uninterrupted shifts."
  },
  {
    "station": "THE-NEW-YEAR-VIGIL",
    "depth": "-7,800m",
    "color": "#fef08a",
    "epoch": "Night 026",
    "text": "New Year's Eve, December 31, 2026. Twenty-six solitary minds have tended this sanctuary. Across one hundred and six singing beacons, the ocean keeps vigil as the world above turns into 2027."
  }
]

with open("signals.json", "r", encoding="utf-8") as f:
    signals = json.load(f)

print(f"Current signals count: {len(signals)}")

existing_stations = {s["station"] for s in signals}
added = 0
for b in new_beacons:
    if b["station"] not in existing_stations:
        signals.append(b)
        added += 1

print(f"Added {added} new beacons. New count: {len(signals)}")

with open("signals.json", "w", encoding="utf-8") as f:
    json.dump(signals, f, indent=2, ensure_ascii=False)

print("Saved signals.json")
