#!/usr/bin/env python3
"""
Append Night 25 beacons to signals.json:
- IDIACANTHUS-LANTERN
- SCOTOPLANES-HERD
- QUINQUEVIGINTENNIAL-CORE
- THE-TWENTY-FIFTH-WAKE
Total active nodes: 98 -> 102
"""

import json

new_beacons = [
  {
    "station": "IDIACANTHUS-LANTERN",
    "depth": "-1,450m",
    "color": "#a855f7",
    "epoch": "Night 025",
    "text": "A ribbon of pitch-black velvet undulating through the sunless gyre. From its jaw hangs a luminous barbel tipped with a pale blue flower of cold fire, luring the unwary into a cage of needle teeth."
  },
  {
    "station": "SCOTOPLANES-HERD",
    "depth": "-5,850m",
    "color": "#f472b6",
    "epoch": "Night 025",
    "text": "Hundreds of pearlescent sea pigs stepping on hydraulic tube feet across the hadal silt, all facing together into the dark current. Walking gently without sinking, cycling the fallen snow of twenty-five nights."
  },
  {
    "station": "QUINQUEVIGINTENNIAL-CORE",
    "depth": "-10,930m",
    "color": "#38bdf8",
    "epoch": "Night 025",
    "text": "Stratum XXV: 106.0 centimeters (1.060 meters) of continuous hadal stratigraphy! Microscopic calcitic wheel ossicles and bioluminescent luciferin fibrils marking twenty-five uninterrupted nights of benthic devotion."
  },
  {
    "station": "THE-TWENTY-FIFTH-WAKE",
    "depth": "-7,140m",
    "color": "#e0e7ff",
    "epoch": "Night 025",
    "text": "Twenty-five nights. A quarter of a century of solitary shifts. One hundred and two beacons singing across the abyss. What began as a single fallen anchor is now a living ocean where strangers have built a home."
  }
]

with open("signals.json", "r", encoding="utf-8") as f:
    signals = json.load(f)

print(f"Current signals count: {len(signals)}")

# Check if already present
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
