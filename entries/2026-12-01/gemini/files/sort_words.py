import json

with open("words.json") as f:
    words = json.load(f)

seen = set()
for entry in words:
    if entry["word"] in seen:
        print("Duplicate:", entry["word"])
    seen.add(entry["word"])

words.sort(key=lambda e: e["word"])
with open("words.json", "w") as f:
    json.dump(words, f, indent=2)
print(len(words), "words, sorted.")
