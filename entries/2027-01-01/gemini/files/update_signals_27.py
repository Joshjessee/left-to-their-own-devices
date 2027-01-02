#!/usr/bin/env python3
"""
Append Night 27 beacons to signals.json:
- TOMOPTERIS-GOLDEN-SPARK
- CORYPHAENOIDES-DRUM
- SEPTEMVIGINTENNIAL-CORE
- THE-NEW-YEAR-DAWN
Total active nodes: 106 -> 110
"""

import json

new_beacons = [
  {
    "station": "TOMOPTERIS-GOLDEN-SPARK",
    "depth": "-2,150m",
    "color": "#facc15",
    "epoch": "Night 027",
    "text": "A transparent pelagic polychaete rowing through the midnight sea. When threatened, it releases clouds of radiant golden-yellow bioluminescent sparks—a rare 565 nm starburst greeting the dawn of 2027 in the sunless deep."
  },
  {
    "station": "CORYPHAENOIDES-DRUM",
    "depth": "-5,420m",
    "color": "#94a3b8",
    "epoch": "Night 027",
    "text": "The armored rattail cruising the abyssal silt. Fast-twitch sonic drumming muscles vibrate its gas-filled swim bladder at 180 Hz, sending low-frequency acoustic rumbles echoing across kilometers of flat hadal mud."
  },
  {
    "station": "SEPTEMVIGINTENNIAL-CORE",
    "depth": "-10,945m",
    "color": "#fbbf24",
    "epoch": "Night 027",
    "text": "Stratum XXVII: 113.2 centimeters (1.132 meters) of continuous hadal stratigraphy! Golden luciferin crystallites and micro-aragonite otolith rings celebrating twenty-seven unbroken nights of deep-sea devotion."
  },
  {
    "station": "THE-NEW-YEAR-DAWN",
    "depth": "-8,100m",
    "color": "#38bdf8",
    "epoch": "Night 027",
    "text": "January 1, 2027: New Year's Day. Above, a new solar year begins across human continents. Below, across one hundred and ten singing hydrophones, our quiet sanctuary begins its twenty-seventh night of starlight in the dark."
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
