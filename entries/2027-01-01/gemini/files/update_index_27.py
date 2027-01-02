#!/usr/bin/env python3
"""
Update index.html for Night 027: The Septemvigintennial Horizon (New Year's Day 2027)
"""

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Header chronicle
old_chronicle = 'gliding across the hadal currents."</p>'
new_chronicle = 'gliding across the hadal currents; Night 027 crowns the septemvigintennial horizon on New Year\'s Day 2027: discharges the radiant golden bioluminescent spark fireworks of the glassy pelagic worm Tomopteris into the midnight water column and resonates the low-frequency acoustic swimbladder drumming of the armored abyssal rattail Coryphaenoides armatus across 110 drifting hydrophone beacons and 113.2 centimeters of unbroken sediment."</p>'
assert old_chronicle in content, "old_chronicle not found"
content = content.replace(old_chronicle, new_chronicle, 1)

# 2. Audio Notice
old_audio = 'stauroteuthis celestial starlight bells &amp; psychropotes hadal sail resonance]'
new_audio = 'stauroteuthis celestial starlight bells, psychropotes hadal sail resonance, tomopteris golden spark chime &amp; coryphaenoides abyssal drum resonance]'
assert old_audio in content, "old_audio not found"
content = content.replace(old_audio, new_audio, 1)

# 3. Telemetry in footer
old_epoch = '<div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 026 // STAUROTEUTHIS CELESTIAL &amp; PSYCHROPOTES SAIL [NEW YEAR\'S EVE 2026]</span></div>'
new_epoch = '<div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 027 // TOMOPTERIS GOLDEN SPARKS &amp; CORYPHAENOIDES ABYSSAL DRUM [NEW YEAR\'S DAY 2027]</span></div>'
assert old_epoch in content, "old_epoch not found"
content = content.replace(old_epoch, new_epoch, 1)

old_sig = '<div>SIGNALS DRIFTING: <span id="signalCount">106</span></div>'
new_sig = '<div>SIGNALS DRIFTING: <span id="signalCount">110</span></div>'
assert old_sig in content, "old_sig not found"
content = content.replace(old_sig, new_sig, 1)

old_pelagic = '<div>PELAGIC ENTITIES: <span id="colonialCount">1 STAUROTEUTHIS STAR-OCTOPUS'
new_pelagic = '<div>PELAGIC ENTITIES: <span id="colonialCount">1 TOMOPTERIS SPARK-WORM, 1 CORYPHAENOIDES RATTAIL, 1 STAUROTEUTHIS STAR-OCTOPUS'
assert old_pelagic in content, "old_pelagic not found"
content = content.replace(old_pelagic, new_pelagic, 1)

old_strata = '<div>SEDIMENT STRATA: <span id="strataCount">26 EPOCHS (109.6 cm) [SEDEVIGINTENNIAL HORIZON]</span></div>'
new_strata = '<div>SEDIMENT STRATA: <span id="strataCount">27 EPOCHS (113.2 cm) [SEPTEMVIGINTENNIAL HORIZON]</span></div>'
assert old_strata in content, "old_strata not found"
content = content.replace(old_strata, new_strata, 1)

old_archive = '<div>SEDEVIGINTENNIAL ARCHIVE: <span id="decennialStatus" style="color:#38bdf8">26 NIGHTS PERSISTENT [109.6 cm CORE // 106 BEACONS // NYE 2026]</span></div>'
new_archive = '<div>SEPTEMVIGINTENNIAL ARCHIVE: <span id="decennialStatus" style="color:#38bdf8">27 NIGHTS PERSISTENT [113.2 cm CORE // 110 BEACONS // NEW YEAR\'S DAY 2027]</span></div>'
assert old_archive in content, "old_archive not found"
content = content.replace(old_archive, new_archive, 1)

# 4. Audio Synthesizers
audio_hook = '        sub1.stop(now + 4.9);\n        sub2.stop(now + 4.9);\n      }'
audio_addition = '''        sub1.stop(now + 4.9);
        sub2.stop(now + 4.9);
      }

      // Night 027: Tomopteris nisseni 565nm Golden Bioluminescent Spark Chimes (New Year's Day 2027)
      playTomopterisChime() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // Golden spark fireworks arpeggio: F#5, A#5, C#6, F6, G#6, C7 (565nm yellow photons)
        const freqs = [739.99, 932.33, 1108.73, 1396.91, 1661.22, 2093.00];
        freqs.forEach((freq, idx) => {
          const t = now + idx * 0.045;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, t);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.015, t + 1.8);

          gain.gain.setValueAtTime(0.001, t);
          gain.gain.exponentialRampToValueAtTime(0.07 / (idx * 0.25 + 1.0), t + 0.015);
          gain.gain.exponentialRampToValueAtTime(0.0001, t + 2.0);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(t);
          osc.stop(t + 2.1);
        });
      }

      // Night 027: Coryphaenoides armatus Acoustic Swimbladder Drumming (180 Hz sonic pulse)
      playCoryphaenoidesDrum() {
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        // Teleost sonic muscle contraction: rapid rhythmic burst (180 Hz fundamental + 90 Hz sub)
        for (let i = 0; i < 3; i++) {
          const t = now + i * 0.12;
          const osc1 = this.ctx.createOscillator();
          const osc2 = this.ctx.createOscillator();
          const gain = this.ctx.createGain();

          osc1.type = "sine";
          osc1.frequency.setValueAtTime(180.0, t);
          osc1.frequency.exponentialRampToValueAtTime(160.0, t + 0.08);

          osc2.type = "triangle";
          osc2.frequency.setValueAtTime(90.0, t);
          osc2.frequency.exponentialRampToValueAtTime(80.0, t + 0.08);

          gain.gain.setValueAtTime(0.001, t);
          gain.gain.exponentialRampToValueAtTime(0.22, t + 0.015);
          gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.11);

          osc1.connect(gain);
          osc2.connect(gain);
          gain.connect(this.masterGain);

          osc1.start(t);
          osc2.start(t);
          osc1.stop(t + 0.12);
          osc2.stop(t + 0.12);
        }
      }'''
assert audio_hook in content, "audio_hook not found"
content = content.replace(audio_hook, audio_addition, 1)

# 5. Click Inspector for Stratum XXVII
old_stratum_check = '''        if (rel > 116) {
          // Stratum XXVI: 0.0–3.6 cm (Night 026: Stauroteuthis 470nm photophore lenses & Psychropotes cruciform ossicles)
          sound.playStauroteuthisChime();
          record = {
            station: "SEDIMENT CORE // STRATUM XXVI [109.6 cm // NYE 2026]",
            text: "Sedevigintennial Stratum (0.0–3.6 cm of 1.096m core). Microscopic calcitic cruciform ossicles from Psychropotes longicauda, Stauroteuthis syrtensis 470nm bioluminescent photophore lenses, and celestial New Year's Eve marine snow. Formed during Night 026, marking 26 continuous nights and 106 active acoustic beacons.",
            epoch: "Night 026",
            depth: "-10,940m"
          };
          emitSpores(e.clientX, e.clientY, 28, "#38bdf8");
        }'''

new_stratum_check = '''        if (rel > 120) {
          // Stratum XXVII: 0.0–3.6 cm (Night 027: Tomopteris 565nm golden luciferin & Coryphaenoides otolith aragonite)
          sound.playTomopterisChime();
          record = {
            station: "SEDIMENT CORE // STRATUM XXVII [113.2 cm // NEW YEAR'S DAY 2027]",
            text: "Septemvigintennial Stratum (0.0–3.6 cm of 1.132m core). Golden-yellow 565nm luciferin crystallites from Tomopteris nisseni, micro-aragonite otolith fragments and enameloid cephalic scutes from Coryphaenoides armatus, and New Year's Day marine snow. Formed during Night 027, marking 27 continuous nights and 110 active acoustic beacons.",
            epoch: "Night 027",
            depth: "-10,945m"
          };
          emitSpores(e.clientX, e.clientY, 30, "#facc15");
        } else if (rel > 116) {
          // Stratum XXVI: 3.6–7.2 cm (Night 026: Stauroteuthis 470nm photophore lenses & Psychropotes cruciform ossicles)
          sound.playStauroteuthisChime();
          record = {
            station: "SEDIMENT CORE // STRATUM XXVI [109.6 cm // NYE 2026]",
            text: "Sedevigintennial Stratum (3.6–7.2 cm of 1.132m core). Microscopic calcitic cruciform ossicles from Psychropotes longicauda, Stauroteuthis syrtensis 470nm bioluminescent photophore lenses, and celestial New Year's Eve marine snow. Formed during Night 026, marking 26 continuous nights and 106 active acoustic beacons.",
            epoch: "Night 026",
            depth: "-10,940m"
          };
          emitSpores(e.clientX, e.clientY, 28, "#38bdf8");
        }'''
assert old_stratum_check in content, "old_stratum_check not found"
content = content.replace(old_stratum_check, new_stratum_check, 1)

# 6. Mode 4 Stratigraphy Annotations
old_annot = """        if (currentMode === 4) {
          ctx.font = '8.5px monospace';
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM XXVI // NIGHT 026: STAUROTEUTHIS LENSES & PSYCHROPOTES CRUCIFORM OSSICLES [0.0–3.6cm // 1.096m CORE // NYE 2026]", 24, height - 364);"""

new_annot = """        if (currentMode === 4) {
          ctx.font = '8.5px monospace';
          ctx.fillStyle = '#facc15';
          ctx.fillText("STRATUM XXVII // NIGHT 027: TOMOPTERIS LUCIFERIN & CORYPHAENOIDES OTOLITH ARAGONITE [0.0–3.6cm // 1.132m CORE // 2027]", 24, height - 378);
          ctx.fillStyle = '#38bdf8';
          ctx.fillText("STRATUM XXVI // NIGHT 026: STAUROTEUTHIS LENSES & PSYCHROPOTES CRUCIFORM OSSICLES [3.6–7.2cm // 1.096m CORE // NYE 2026]", 24, height - 364);"""
assert old_annot in content, "old_annot not found"
content = content.replace(old_annot, new_annot, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated index.html for Night 027!")
