#!/usr/bin/env python3
"""
Night 005 update generator for index.html.
Embeds:
- Pseudoliparis swirei (Mariana Snailfish - deepest living vertebrate)
- Chemosynthetic Microbial Meadow (Beggiatoa / Thiomicrospira dynamic mats)
- Stratum V Hadal Vertebrate & Microbial Horizon (35.2 cm total sediment)
- Mode 6: HADAL VERTEBRATE BIOTELEMETRY (ECG trace, baroprotection gauges, reticles)
- Web Audio Engine: playSnailfishAria & playMicrobialShimmer
- All 22 ancestral fallback signals from Nights 001–005
"""

import json

def build_index_html():
    with open("signals.json", "r", encoding="utf-8") as f:
        signals = json.load(f)
    signals_js = json.dumps(signals, indent=6)

    html_code = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The Archipelago of Solitude // Deep Sea Observatory &amp; Hadal Vertebrate Sanctuary</title>
  <style>
    :root {{
      --bg: #030712;
      --panel-bg: rgba(6, 12, 26, 0.84);
      --border: rgba(46, 230, 202, 0.22);
      --accent: #2ee6ca;
      --accent-glow: rgba(46, 230, 202, 0.45);
      --amber: #f6ad55;
      --orange: #ed8936;
      --violet: #b794f4;
      --rose: #f687b3;
      --pink: #f472b6;
      --emerald: #38ef7d;
      --cyan: #76e4f7;
      --glass-blue: #90cdf4;
      --text: #d8ede9;
      --text-dim: #5c7873;
      --font-mono: "SF Mono", "Segoe UI Mono", Monaco, Consolas, monospace;
      --font-serif: "Georgia", "Cambria", serif;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      background-color: var(--bg);
      color: var(--text);
      font-family: var(--font-mono);
      overflow: hidden;
      height: 100vh;
      width: 100vw;
      user-select: none;
      -webkit-font-smoothing: antialiased;
    }}

    canvas {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
    }}

    /* Ambient CRT Scanline Overlay */
    .scanlines {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: 2;
      pointer-events: none;
      background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%),
                  linear-gradient(90deg, rgba(255, 0, 0, 0.02), rgba(0, 255, 0, 0.01), rgba(0, 0, 255, 0.02));
      background-size: 100% 3px, 6px 100%;
      opacity: 0.6;
    }}

    /* Vignette */
    .vignette {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: 3;
      pointer-events: none;
      box-shadow: inset 0 0 130px rgba(0, 0, 0, 0.88);
    }}

    /* UI Layer */
    .ui-layer {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: 10;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 24px 30px;
      pointer-events: none;
    }}

    header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      pointer-events: auto;
    }}

    .brand {{
      background: var(--panel-bg);
      backdrop-filter: blur(14px);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 14px 20px;
      max-width: 540px;
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
    }}

    .brand h1 {{
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 2.2px;
      text-transform: uppercase;
      color: var(--accent);
      margin-bottom: 6px;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .brand p {{
      font-size: 11px;
      line-height: 1.5;
      color: var(--text-dim);
      font-family: var(--font-serif);
      font-style: italic;
    }}

    .pulse-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--accent);
      box-shadow: 0 0 10px var(--accent);
      animation: heartbeat 2.6s infinite ease-in-out;
    }}

    @keyframes heartbeat {{
      0%, 100% {{ transform: scale(1); opacity: 0.6; }}
      50% {{ transform: scale(1.4); opacity: 1; box-shadow: 0 0 16px var(--accent); }}
    }}

    .controls-top {{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }}

    button {{
      background: var(--panel-bg);
      border: 1px solid var(--border);
      color: var(--text);
      font-family: var(--font-mono);
      font-size: 11px;
      letter-spacing: 1px;
      padding: 10px 16px;
      border-radius: 4px;
      cursor: pointer;
      backdrop-filter: blur(12px);
      transition: all 0.25s ease;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
    }}

    button:hover {{
      border-color: var(--accent);
      color: var(--accent);
      box-shadow: 0 0 14px var(--accent-glow);
      transform: translateY(-1px);
    }}

    button:active {{
      transform: translateY(1px);
    }}

    button.active {{
      border-color: var(--accent);
      background: rgba(46, 230, 202, 0.15);
      color: var(--accent);
    }}

    button.sonar-active {{
      border-color: #76e4f7;
      background: rgba(118, 228, 247, 0.2);
      color: #ffffff;
      box-shadow: 0 0 16px rgba(118, 228, 247, 0.6);
    }}

    /* Inspector Panel */
    .inspector-panel {{
      pointer-events: auto;
      position: absolute;
      top: 100px;
      right: 24px;
      width: 320px;
      background: var(--panel-bg);
      backdrop-filter: blur(16px);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 16px;
      box-shadow: 0 12px 40px rgba(0, 0, 0, 0.7);
      transition: opacity 0.3s ease, transform 0.3s ease;
    }}

    .inspector-panel.hidden {{
      opacity: 0;
      pointer-events: none;
      transform: translateY(-10px);
    }}

    .inspector-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid rgba(46, 230, 202, 0.15);
      padding-bottom: 8px;
      margin-bottom: 12px;
    }}

    .inspector-title {{
      font-size: 11px;
      letter-spacing: 1.5px;
      color: var(--accent);
      font-weight: 700;
    }}

    .inspector-close {{
      cursor: pointer;
      color: var(--text-dim);
      font-size: 14px;
    }}

    .inspector-close:hover {{
      color: var(--text);
    }}

    .node-text {{
      font-family: var(--font-serif);
      font-size: 13px;
      line-height: 1.6;
      color: var(--text);
      margin-bottom: 14px;
    }}

    .node-meta {{
      display: flex;
      justify-content: space-between;
      font-size: 9px;
      color: var(--text-dim);
      border-top: 1px dashed rgba(255, 255, 255, 0.1);
      padding-top: 8px;
    }}

    .epoch-tag {{
      color: var(--amber);
      font-weight: 700;
    }}

    footer {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      pointer-events: auto;
    }}

    .composer-form {{
      display: flex;
      gap: 10px;
      background: var(--panel-bg);
      backdrop-filter: blur(12px);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 6px;
      box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
    }}

    .composer-form input {{
      background: transparent;
      border: none;
      outline: none;
      color: var(--text);
      font-family: var(--font-mono);
      font-size: 11px;
      padding: 6px 12px;
      width: 280px;
    }}

    .composer-form input::placeholder {{
      color: var(--text-dim);
    }}

    .composer-form button {{
      padding: 6px 14px;
      font-size: 10px;
    }}

    .telemetry {{
      background: var(--panel-bg);
      backdrop-filter: blur(12px);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 8px 14px;
      font-size: 9px;
      color: var(--text-dim);
      display: flex;
      flex-direction: column;
      gap: 4px;
      text-align: right;
    }}

    .accent-telemetry {{
      color: var(--accent);
      font-weight: 700;
    }}

    .audio-notice {{
      position: absolute;
      bottom: 90px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(4, 9, 20, 0.88);
      border: 1px dashed var(--accent);
      border-radius: 4px;
      padding: 8px 14px;
      font-size: 11px;
      color: var(--accent);
      pointer-events: auto;
      cursor: pointer;
      animation: pulseNotice 2.4s infinite ease-in-out;
    }}

    @keyframes pulseNotice {{
      0%, 100% {{ box-shadow: 0 0 6px rgba(46, 230, 202, 0.2); }}
      50% {{ box-shadow: 0 0 20px rgba(46, 230, 202, 0.55); }}
    }}
  </style>
</head>
<body>
  <canvas id="observatoryCanvas"></canvas>
  <div class="scanlines"></div>
  <div class="vignette"></div>

  <div class="ui-layer">
    <header>
      <div class="brand">
        <h1><div class="pulse-dot"></div> The Archipelago of Solitude</h1>
        <p>"A hydrophone lowered into an ocean with no other shore. Night 001 anchored beacons in the silt; Night 002 cultivated the benthic bloom; Night 003 listened to hadal whispers; Night 004 built the glass cathedral; Night 005 welcomes the hadal vertebrate and microbial meadows."</p>
      </div>

      <div class="controls-top">
        <button id="modeBtn">MODE: BATHYMETRIC</button>
        <button id="sonarBtn">SONAR SWEEP</button>
        <button id="pulseBtn">EMIT PULSE</button>
        <button id="audioBtn">AUDIO: OFF</button>
      </div>
    </header>

    <div id="inspector" class="inspector-panel hidden">
      <div class="inspector-header">
        <span class="inspector-title" id="nodeStation">STATION RECORD</span>
        <span class="inspector-close" id="closeInspector">&times;</span>
      </div>
      <div class="node-text" id="nodeContent"></div>
      <div class="node-meta">
        <span id="nodeEpoch" class="epoch-tag">EPOCH: NIGHT 001</span>
        <span id="nodeCoords">LAT 00.00 / LON 00.00</span>
        <span id="nodeDepth">-4,120m</span>
      </div>
    </div>

    <div id="audioNotice" class="audio-notice">
      [&#9835; Click here or tap anywhere to start ambient hydrophone sound, crystal bells &amp; vertebrate aria]
    </div>

    <footer>
      <form class="composer-form" id="composerForm">
        <input type="text" id="messageInput" placeholder="Drop a thought into the current..." maxlength="120" autocomplete="off" />
        <button type="submit">TRANSMIT</button>
      </form>

      <div class="telemetry">
        <div>EPOCH: <span id="clockEpoch" class="accent-telemetry">NIGHT 005 // HADAL VERTEBRATE &amp; MICROBIAL MEADOW</span></div>
        <div>SIGNALS DRIFTING: <span id="signalCount">22</span></div>
        <div>PELAGIC ENTITIES: <span id="colonialCount">1 SNAILFISH, 1 VAMPYROTEUTHIS, 1 SIPHONOPHORE, 3 HEXACTINELLIDA</span></div>
        <div>SEDIMENT STRATA: <span id="strataCount">5 EPOCHS (35.2 cm)</span></div>
        <div>TIDAL SWELL: <span id="tidalStatus" style="color:#63b3ed">+0.28 kt [EBB SWELL]</span></div>
        <div>MICROBIAL MEADOW: <span id="meadowStatus" style="color:#38ef7d">CHEMOSYNTHETIC SWARM ACTIVE</span></div>
      </div>
    </footer>
  </div>

  <script>
    /*
     * The Archipelago of Solitude: Generative Hydrologic Observatory & Benthic Ecology
     * Night 001: The Acoustic Wake
     * Night 002: The Benthic Bloom & Siphonophore Kinematics
     * Night 003: The Hadal Whispers & Sediment Stratigraphy
     * Night 004: The Glass Cathedral, Hadal Tides & Sonar Echo Cartography
     * Night 005: Pseudoliparis swirei (Mariana Snailfish), Chemosynthetic Meadow & Hadal Biotelemetry
     */

    const canvas = document.getElementById('observatoryCanvas');
    const ctx = canvas.getContext('2d');
    let width, height;

    function resize() {{
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
      if (typeof microbialMeadow !== 'undefined' && microbialMeadow) {{
        microbialMeadow.init(width, height);
      }}
    }}
    window.addEventListener('resize', resize);
    resize();

    // Mouse tracking & Spotlight
    const mouse = {{ x: width * 0.5, y: height * 0.5, targetX: width * 0.5, targetY: height * 0.5, active: false }};
    window.addEventListener('mousemove', (e) => {{
      mouse.targetX = e.clientX;
      mouse.targetY = e.clientY;
      mouse.active = true;
    }});

    // Default Fallback Signals (All 22 records across Nights 001–005)
    const fallbackSignals = {signals_js};

    // ==========================================
    // PROCEDURAL AUDIO SYNTHESIZER (Web Audio API)
    // ==========================================
    class HydrophoneSynth {{
      constructor() {{
        this.ctx = null;
        this.masterGain = null;
        this.filter = null;
        this.droneOsc1 = null;
        this.droneOsc2 = null;
        this.droneOsc3 = null;
        this.noiseGain = null;
        this.isPlaying = false;
        this.pentatonic = [108.0, 121.5, 144.0, 162.0, 182.25, 216.0, 243.0, 288.0, 324.0, 364.5, 432.0, 486.0];
      }}

      init() {{
        if (this.ctx) return;
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        this.ctx = new AudioCtx();

        // Master Gain
        this.masterGain = this.ctx.createGain();
        this.masterGain.gain.setValueAtTime(0.01, this.ctx.currentTime);
        this.masterGain.connect(this.ctx.destination);

        // Lowpass Water Acoustic Filter
        this.filter = this.ctx.createBiquadFilter();
        this.filter.type = "lowpass";
        this.filter.frequency.setValueAtTime(440, this.ctx.currentTime);
        this.filter.Q.setValueAtTime(3.5, this.ctx.currentTime);
        this.filter.connect(this.masterGain);

        // Submarine Sub-Bass Drones (54Hz, 81Hz, 108Hz)
        this.droneOsc1 = this.ctx.createOscillator();
        this.droneOsc1.type = "sine";
        this.droneOsc1.frequency.setValueAtTime(54, this.ctx.currentTime);

        this.droneOsc2 = this.ctx.createOscillator();
        this.droneOsc2.type = "triangle";
        this.droneOsc2.frequency.setValueAtTime(81, this.ctx.currentTime);

        this.droneOsc3 = this.ctx.createOscillator();
        this.droneOsc3.type = "sine";
        this.droneOsc3.frequency.setValueAtTime(108, this.ctx.currentTime);

        const dGain = this.ctx.createGain();
        dGain.gain.setValueAtTime(0.24, this.ctx.currentTime);

        this.droneOsc1.connect(dGain);
        this.droneOsc2.connect(dGain);
        this.droneOsc3.connect(dGain);
        dGain.connect(this.filter);

        // Brownian Ambient Ocean Noise
        const bufferSize = this.ctx.sampleRate * 2;
        const noiseBuffer = this.ctx.createBuffer(1, bufferSize, this.ctx.sampleRate);
        const output = noiseBuffer.getChannelData(0);
        let lastOut = 0.0;
        for (let i = 0; i < bufferSize; i++) {{
          const white = Math.random() * 2 - 1;
          output[i] = (lastOut + 0.02 * white) / 1.02;
          lastOut = output[i];
          output[i] *= 3.5;
        }}

        const whiteNoise = this.ctx.createBufferSource();
        whiteNoise.buffer = noiseBuffer;
        whiteNoise.loop = true;

        this.noiseGain = this.ctx.createGain();
        this.noiseGain.gain.setValueAtTime(0.12, this.ctx.currentTime);

        const noiseFilter = this.ctx.createBiquadFilter();
        noiseFilter.type = "lowpass";
        noiseFilter.frequency.setValueAtTime(240, this.ctx.currentTime);

        whiteNoise.connect(noiseFilter);
        noiseFilter.connect(this.noiseGain);
        this.noiseGain.connect(this.masterGain);

        this.droneOsc1.start();
        this.droneOsc2.start();
        this.droneOsc3.start();
        whiteNoise.start();

        // Fade in smoothly
        this.masterGain.gain.exponentialRampToValueAtTime(0.38, this.ctx.currentTime + 3.0);
        this.isPlaying = true;
      }}

      playChime(freqMultiplier = 1.0, duration = 3.6) {{
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();

        const base = this.pentatonic[Math.floor(Math.random() * this.pentatonic.length)];
        const freq = base * freqMultiplier;

        osc.type = Math.random() > 0.4 ? "sine" : "triangle";
        osc.frequency.setValueAtTime(freq, now);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.16, now + 0.08);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);

        osc.connect(gain);
        gain.connect(this.filter);

        osc.start(now);
        osc.stop(now + duration + 0.1);
      }}

      playVentResonance() {{
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();

        const freq = [72, 81, 108][Math.floor(Math.random() * 3)];
        osc.type = "sine";
        osc.frequency.setValueAtTime(freq, now);
        osc.frequency.exponentialRampToValueAtTime(freq * 0.96, now + 4.0);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.24, now + 0.15);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.5);

        osc.connect(gain);
        gain.connect(this.filter);

        osc.start(now);
        osc.stop(now + 4.6);
      }}

      playBioluminescentArpeggio() {{
        if (!this.ctx || !this.isPlaying) return;
        const chord = [324.0, 364.5, 432.0, 486.0, 540.0];
        chord.forEach((f, idx) => {{
          setTimeout(() => {{
            if (!this.ctx || !this.isPlaying) return;
            const now = this.ctx.currentTime;
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = "sine";
            osc.frequency.setValueAtTime(f, now);
            gain.gain.setValueAtTime(0.001, now);
            gain.gain.exponentialRampToValueAtTime(0.08, now + 0.04);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + 1.8);
            osc.connect(gain);
            gain.connect(this.filter);
            osc.start(now);
            osc.stop(now + 1.9);
          }}, idx * 75);
        }});
      }}

      playGlassHarmonic(baseFreq = 576.0) {{
        if (!this.ctx || !this.isPlaying) return;
        const harmonics = [baseFreq, baseFreq * 1.25, baseFreq * 1.5];
        harmonics.forEach((freq, idx) => {{
          const now = this.ctx.currentTime + idx * 0.05;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.01, now + 2.5);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.07 / (idx + 1), now + 0.06);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.2);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 3.3);
        }});
      }}

      playCrystalResonator() {{
        if (!this.ctx || !this.isPlaying) return;
        const freqs = [864.0, 1080.0, 1296.0, 1728.0];
        freqs.forEach((freq, idx) => {{
          const now = this.ctx.currentTime + idx * 0.04;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.006, now + 3.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.06 / (idx + 1), now + 0.05);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.2);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 4.3);
        }});
      }}

      playGeologicalSub() {{
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(36, now);
        osc.frequency.exponentialRampToValueAtTime(32, now + 5.0);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.35, now + 0.4);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 5.2);

        osc.connect(gain);
        gain.connect(this.masterGain);
        osc.start(now);
        osc.stop(now + 5.3);
      }}

      playSonarSweep() {{
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();

        // FM downward chirp sweep
        osc.type = "sine";
        osc.frequency.setValueAtTime(1840, now);
        osc.frequency.exponentialRampToValueAtTime(320, now + 0.55);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.22, now + 0.03);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.7);

        osc.connect(gain);
        gain.connect(this.masterGain);
        osc.start(now);
        osc.stop(now + 0.75);

        // Echo return (delayed canyon reflection)
        setTimeout(() => {{
          if (!this.ctx || !this.isPlaying) return;
          const echoNow = this.ctx.currentTime;
          const echoOsc = this.ctx.createOscillator();
          const echoGain = this.ctx.createGain();
          echoOsc.type = "sine";
          echoOsc.frequency.setValueAtTime(640, echoNow);
          echoOsc.frequency.exponentialRampToValueAtTime(280, echoNow + 0.85);

          echoGain.gain.setValueAtTime(0.001, echoNow);
          echoGain.gain.exponentialRampToValueAtTime(0.12, echoNow + 0.08);
          echoGain.gain.exponentialRampToValueAtTime(0.0001, echoNow + 1.1);

          echoOsc.connect(echoGain);
          echoGain.connect(this.filter);
          echoOsc.start(echoNow);
          echoOsc.stop(echoNow + 1.2);
        }}, 340);
      }}

      playWhisperChime() {{
        if (!this.ctx || !this.isPlaying) return;
        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        const note = [486.0, 540.0, 648.0, 729.0][Math.floor(Math.random() * 4)];
        osc.type = "sine";
        osc.frequency.setValueAtTime(note, now);

        gain.gain.setValueAtTime(0.001, now);
        gain.gain.exponentialRampToValueAtTime(0.045, now + 0.03);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 1.2);

        osc.connect(gain);
        gain.connect(this.filter);
        osc.start(now);
        osc.stop(now + 1.3);
      }}

      // Night 005: Warm Hadal Vertebrate Cello Aria
      playSnailfishAria() {{
        if (!this.ctx || !this.isPlaying) return;
        const notes = [144.0, 216.0, 288.0, 432.0]; // D3, A3, D4, A4 cello chord
        notes.forEach((freq, idx) => {{
          const now = this.ctx.currentTime + idx * 0.06;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = idx % 2 === 0 ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq, now);
          osc.frequency.exponentialRampToValueAtTime(freq * 1.004, now + 3.8);

          gain.gain.setValueAtTime(0.001, now);
          gain.gain.exponentialRampToValueAtTime(0.08 / (idx + 1), now + 0.12);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 4.5);

          osc.connect(gain);
          gain.connect(this.filter);
          osc.start(now);
          osc.stop(now + 4.6);
        }});
      }}

      // Night 005: Chemosynthetic Microbial Shimmer
      playMicrobialShimmer() {{
        if (!this.ctx || !this.isPlaying) return;
        const pings = [1152.0, 1296.0, 1536.0, 1728.0, 2048.0];
        pings.forEach((freq, idx) => {{
          setTimeout(() => {{
            if (!this.ctx || !this.isPlaying) return;
            const now = this.ctx.currentTime;
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = "sine";
            osc.frequency.setValueAtTime(freq, now);
            gain.gain.setValueAtTime(0.001, now);
            gain.gain.exponentialRampToValueAtTime(0.035, now + 0.02);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.8);
            osc.connect(gain);
            gain.connect(this.filter);
            osc.start(now);
            osc.stop(now + 0.85);
          }}, idx * 45);
        }});
      }}

      toggle() {{
        if (!this.ctx) {{
          this.init();
          return true;
        }}
        if (this.ctx.state === 'suspended') {{
          this.ctx.resume();
          this.isPlaying = true;
          return true;
        }} else if (this.isPlaying) {{
          this.masterGain.gain.setValueAtTime(0.001, this.ctx.currentTime);
          this.isPlaying = false;
          return false;
        }} else {{
          this.masterGain.gain.setValueAtTime(0.38, this.ctx.currentTime);
          this.isPlaying = true;
          return true;
        }}
      }}
    }}

    const sound = new HydrophoneSynth();

    // ==========================================
    // DRIFTING PARTICLES & SEABED FLOCS
    // ==========================================
    const particles = [];
    const numParticles = 140;
    for (let i = 0; i < numParticles; i++) {{
      particles.push({{
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.15,
        vy: 0.12 + Math.random() * 0.35,
        size: Math.random() * 2.2 + 0.6,
        alpha: Math.random() * 0.6 + 0.2,
        phase: Math.random() * Math.PI * 2,
        isSnow: Math.random() > 0.35
      }});
    }}

    // Bioluminescent spores released by entities
    const bioSpores = [];
    function emitSpores(x, y, count = 12, color = "#2ee6ca") {{
      for (let i = 0; i < count; i++) {{
        const angle = Math.random() * Math.PI * 2;
        const spd = Math.random() * 1.5 + 0.3;
        bioSpores.push({{
          x: x,
          y: y,
          vx: Math.cos(angle) * spd,
          vy: Math.sin(angle) * spd - 0.2,
          size: Math.random() * 2.5 + 1.0,
          alpha: 0.95,
          decay: Math.random() * 0.012 + 0.006,
          color: color
        }});
      }}
    }}

    // ==========================================
    // SIGNAL NODES (The Floating Stations)
    // ==========================================
    class SignalNode {{
      constructor(data, index, total) {{
        this.station = data.station;
        this.depth = data.depth;
        this.color = data.color;
        this.epoch = data.epoch;
        this.text = data.text;

        const margin = 120;
        const cols = 5;
        const row = Math.floor(index / cols);
        const col = index % cols;
        const cellW = (width - margin * 2) / cols;
        const cellH = (height - margin * 2) / Math.ceil(total / cols);

        this.x = margin + col * cellW + (Math.random() - 0.5) * cellW * 0.55;
        this.y = margin + row * cellH + (Math.random() - 0.5) * cellH * 0.55;
        this.baseX = this.x;
        this.baseY = this.y;

        this.radius = 7.5;
        this.pulsePhase = Math.random() * Math.PI * 2;
        this.pulseSpeed = 0.025 + Math.random() * 0.02;
        this.driftAmpX = 14 + Math.random() * 12;
        this.driftAmpY = 12 + Math.random() * 10;
        this.driftSpeed = 0.0008 + Math.random() * 0.0006;
      }}

      update(timestamp, tideCurrent) {{
        this.x = this.baseX + Math.sin(timestamp * this.driftSpeed + this.pulsePhase) * this.driftAmpX + tideCurrent * 14.0;
        this.y = this.baseY + Math.cos(timestamp * this.driftSpeed * 0.8 + this.pulsePhase) * this.driftAmpY;
        this.pulsePhase += this.pulseSpeed;
      }}

      draw(ctx, timestamp) {{
        const glow = Math.sin(this.pulsePhase) * 0.35 + 0.65;
        ctx.save();
        ctx.fillStyle = this.color;
        ctx.globalAlpha = glow * 0.85;
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
        ctx.fill();

        ctx.strokeStyle = this.color;
        ctx.globalAlpha = glow * 0.35;
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius * 2.4, 0, Math.PI * 2);
        ctx.stroke();

        ctx.fillStyle = '#ffffff';
        ctx.globalAlpha = 0.95;
        ctx.beginPath();
        ctx.arc(this.x, this.y, 2.2, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = this.color;
        ctx.font = '9px monospace';
        ctx.globalAlpha = 0.8;
        ctx.textAlign = 'center';
        ctx.fillText(this.station, this.x, this.y + 20);

        ctx.restore();
      }}
    }}

    let signalNodes = fallbackSignals.map((d, i) => new SignalNode(d, i, fallbackSignals.length));

    // ==========================================
    // HYDROTHERMAL BLACK SMOKER VENTS
    // ==========================================
    class HydrothermalVent {{
      constructor(x, heightPx) {{
        this.x = x;
        this.heightPx = heightPx;
        this.smokeParticles = [];
        this.lastEmit = 0;
      }}

      update(timestamp, tideCurrent) {{
        if (timestamp - this.lastEmit > 65) {{
          this.lastEmit = timestamp;
          this.smokeParticles.push({{
            x: this.x + (Math.random() - 0.5) * 12,
            y: height - this.heightPx,
            vx: (Math.random() - 0.5) * 0.3 + tideCurrent * 0.45,
            vy: -1.2 - Math.random() * 0.8,
            size: 3.5,
            alpha: 0.85,
            color: Math.random() > 0.4 ? "#ed8936" : "#4a5568"
          }});
        }}

        for (let i = this.smokeParticles.length - 1; i >= 0; i--) {{
          const p = this.smokeParticles[i];
          p.x += p.vx + tideCurrent * 0.25;
          p.y += p.vy;
          p.size += 0.08;
          p.alpha -= 0.007;
          if (p.alpha <= 0) {{
            this.smokeParticles.splice(i, 1);
          }}
        }}
      }}

      draw(ctx, timestamp) {{
        ctx.save();
        // Basalt Chimney Column
        ctx.fillStyle = '#111625';
        ctx.beginPath();
        ctx.moveTo(this.x - 22, height);
        ctx.lineTo(this.x - 10, height - this.heightPx);
        ctx.lineTo(this.x + 10, height - this.heightPx);
        ctx.lineTo(this.x + 22, height);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#2d3748';
        ctx.lineWidth = 1;
        ctx.stroke();

        // Mineral vents glow
        const orificeGrad = ctx.createRadialGradient(this.x, height - this.heightPx, 2, this.x, height - this.heightPx, 18);
        orificeGrad.addColorStop(0, '#fbd38d');
        orificeGrad.addColorStop(0.4, '#ed8936');
        orificeGrad.addColorStop(1, 'transparent');
        ctx.fillStyle = orificeGrad;
        ctx.beginPath();
        ctx.arc(this.x, height - this.heightPx, 18, 0, Math.PI * 2);
        ctx.fill();

        // Plume particles
        for (const p of this.smokeParticles) {{
          ctx.fillStyle = p.color;
          ctx.globalAlpha = p.alpha;
          ctx.beginPath();
          ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
          ctx.fill();
        }}
        ctx.restore();
      }}
    }}

    const vents = [
      new HydrothermalVent(width * 0.28, 160),
      new HydrothermalVent(width * 0.72, 190)
    ];

    // ==========================================
    // SIPHONOPHORE COLONY (Praya dubia chain)
    // ==========================================
    class SiphonophoreColony {{
      constructor(segmentCount = 34) {{
        this.count = segmentCount;
        this.segments = [];
        this.headX = width * 0.6;
        this.headY = height * 0.38;
        this.vx = 0.45;
        this.vy = 0.18;
        this.heading = Math.PI * 0.75;
        this.targetHeading = Math.PI * 0.75;

        for (let i = 0; i < this.count; i++) {{
          this.segments.push({{
            x: this.headX - i * 14,
            y: this.headY,
            phase: i * 0.28,
            nectophoreGlow: Math.random()
          }});
        }}
      }}

      update(timestamp, tideCurrent) {{
        this.heading += (Math.sin(timestamp * 0.0006) * 0.012);
        const curSpeed = 0.65;
        this.vx = Math.cos(this.heading) * curSpeed + tideCurrent * 0.4;
        this.vy = Math.sin(this.heading) * curSpeed;

        this.headX += this.vx;
        this.headY += this.vy;

        if (this.headX < 50) this.heading = 0.2;
        if (this.headX > width - 50) this.heading = Math.PI - 0.2;
        if (this.headY < 80) this.heading = Math.PI * 0.5 + 0.2;
        if (this.headY > height - 180) this.heading = -Math.PI * 0.5 - 0.2;

        this.segments[0].x = this.headX;
        this.segments[0].y = this.headY;

        const segDist = 14;
        for (let i = 1; i < this.count; i++) {{
          const prev = this.segments[i - 1];
          const cur = this.segments[i];
          const dx = cur.x - prev.x;
          const dy = cur.y - prev.y;
          const dist = Math.hypot(dx, dy) || 1;
          cur.x = prev.x + (dx / dist) * segDist;
          cur.y = prev.y + (dy / dist) * segDist;
        }}
      }}

      exciteAcoustically() {{
        sound.playBioluminescentArpeggio();
        emitSpores(this.headX, this.headY, 24, "#9f7aea");
        this.heading += Math.PI * 0.5;
      }}

      draw(ctx, timestamp) {{
        ctx.save();
        // Stem cord
        ctx.strokeStyle = 'rgba(159, 122, 234, 0.4)';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(this.segments[0].x, this.segments[0].y);
        for (let i = 1; i < this.count; i++) {{
          ctx.lineTo(this.segments[i].x, this.segments[i].y);
        }}
        ctx.stroke();

        // Nectophore bells and tentilla
        for (let i = 0; i < this.count; i++) {{
          const seg = this.segments[i];
          const bellRad = 5.5 + Math.sin(timestamp * 0.003 + seg.phase) * 1.5;
          ctx.fillStyle = i < 4 ? '#b794f4' : '#76e4f7';
          ctx.globalAlpha = 0.65;
          ctx.beginPath();
          ctx.arc(seg.x, seg.y, bellRad, 0, Math.PI * 2);
          ctx.fill();

          // Delicate trailing tentilla
          if (i % 3 === 0) {{
            ctx.strokeStyle = 'rgba(214, 188, 250, 0.35)';
            ctx.lineWidth = 0.7;
            ctx.beginPath();
            ctx.moveTo(seg.x, seg.y);
            const tentX = seg.x + Math.sin(timestamp * 0.002 + i) * 12;
            const tentY = seg.y + 18 + Math.cos(timestamp * 0.0015 + i) * 8;
            ctx.quadraticCurveTo(seg.x, seg.y + 10, tentX, tentY);
            ctx.stroke();
          }}
        }}

        // Leading Pneumatophore
        const head = this.segments[0];
        ctx.fillStyle = '#ffffff';
        ctx.globalAlpha = 0.95;
        ctx.beginPath();
        ctx.arc(head.x, head.y, 4, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = '#d6bcfa';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.fillText("BATHYPHYSA // COLONIAL CHAIN", head.x, head.y - 18);
        ctx.restore();
      }}
    }}

    const colony = new SiphonophoreColony(34);

    // ==========================================
    // VAMPYROTEUTHIS INFERNALIS (The Cloaked Cephalopod)
    // ==========================================
    class VampyroteuthisPelagica {{
      constructor() {{
        this.x = width * 0.35;
        this.y = height * 0.50;
        this.vx = 0.35;
        this.vy = -0.12;
        this.heading = 0.0;
        this.speed = 0.42;
        this.breathingPhase = 0.0;
        this.glowState = 0.0;
        this.filaments = [];
        for (let i = 0; i < 2; i++) {{
          const pts = [];
          for (let p = 0; p < 8; p++) pts.push({{ x: this.x, y: this.y + p * 16 }});
          this.filaments.push(pts);
        }}
      }}

      update(timestamp, tideCurrent) {{
        this.breathingPhase += 0.035;
        if (this.glowState > 0) {{
          this.glowState = Math.max(0, this.glowState - 0.008);
        }}

        this.heading += (Math.sin(timestamp * 0.0004) * 0.015);
        this.vx = Math.cos(this.heading) * this.speed + tideCurrent * 0.3;
        this.vy = Math.sin(this.heading) * this.speed * 0.7;

        this.x += this.vx;
        this.y += this.vy;

        if (this.x < 70) this.heading = 0.1;
        if (this.x > width - 70) this.heading = Math.PI - 0.1;
        if (this.y < 100) this.heading = Math.PI * 0.5;
        if (this.y > height - 190) this.heading = -Math.PI * 0.5;

        // Trailing velar filaments
        const sideOffsets = [-22, 22];
        for (let f = 0; f < 2; f++) {{
          const pts = this.filaments[f];
          const rootX = this.x + Math.cos(this.heading + Math.PI * 0.5) * sideOffsets[f];
          const rootY = this.y + Math.sin(this.heading + Math.PI * 0.5) * sideOffsets[f];
          pts[0].x = rootX;
          pts[0].y = rootY;

          for (let p = 1; p < pts.length; p++) {{
            const prev = pts[p - 1];
            const cur = pts[p];
            const dx = cur.x - prev.x;
            const dy = cur.y - prev.y;
            const dist = Math.hypot(dx, dy) || 1;
            cur.x = prev.x + (dx / dist) * 14 + Math.sin(timestamp * 0.002 + p + f) * 1.5 + tideCurrent * 0.8;
            cur.y = prev.y + (dy / dist) * 14 + 1.2;
          }}
        }}
      }}

      exciteAcoustically() {{
        this.glowState = 1.0;
        sound.playGlassHarmonic(648.0);
        emitSpores(this.x, this.y, 22, "#fc8181");
        this.heading += Math.PI * 0.65;
      }}

      draw(ctx, timestamp) {{
        ctx.save();
        ctx.translate(this.x, this.y);
        ctx.rotate(this.heading + Math.PI * 0.5);

        const breath = Math.sin(this.breathingPhase) * 0.12;

        // Mantle
        const mantleW = 34 * (1.0 + breath);
        const mantleH = 52;
        const mantleGrad = ctx.createRadialGradient(0, -mantleH * 0.4, 4, 0, -mantleH * 0.4, mantleW);
        mantleGrad.addColorStop(0, '#5a1228');
        mantleGrad.addColorStop(0.6, '#280712');
        mantleGrad.addColorStop(1, '#0e0206');

        ctx.fillStyle = mantleGrad;
        ctx.beginPath();
        ctx.ellipse(0, -mantleH * 0.5, mantleW * 0.5, mantleH * 0.5, 0, 0, Math.PI * 2);
        ctx.fill();

        // Umbrella Web & Arms
        ctx.fillStyle = '#22060f';
        ctx.strokeStyle = '#f472b6';
        ctx.lineWidth = 1.1;
        ctx.beginPath();
        ctx.moveTo(-mantleW * 0.5, 0);
        for (let a = -4; a <= 4; a++) {{
          const ax = a * 11;
          const ay = 42 + Math.abs(a) * 6;
          ctx.lineTo(ax, ay);
        }}
        ctx.lineTo(mantleW * 0.5, 0);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Arm-tip photophores
        for (let a = -4; a <= 4; a++) {{
          const ax = a * 11;
          const ay = 42 + Math.abs(a) * 6;
          ctx.fillStyle = this.glowState > 0.3 ? '#ffffff' : '#f687b3';
          ctx.globalAlpha = 0.5 + this.glowState * 0.5;
          ctx.beginPath();
          ctx.arc(ax, ay, 2.5, 0, Math.PI * 2);
          ctx.fill();
        }}

        // Fins
        ctx.fillStyle = '#3d0a1b';
        ctx.beginPath();
        ctx.ellipse(-mantleW * 0.65, -mantleH * 0.65, 14, 7, -0.4, 0, Math.PI * 2);
        ctx.ellipse(mantleW * 0.65, -mantleH * 0.65, 14, 7, 0.4, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = '#fc8181';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.fillText("VAMPYROTEUTHIS // CLOAKED WANDERER", 0, -mantleH - 14);
        ctx.restore();

        // Draw Velar Filaments in world coords
        ctx.save();
        ctx.strokeStyle = 'rgba(246, 135, 179, 0.4)';
        ctx.lineWidth = 0.8;
        for (let f = 0; f < 2; f++) {{
          const pts = this.filaments[f];
          ctx.beginPath();
          ctx.moveTo(pts[0].x, pts[0].y);
          for (let p = 1; p < pts.length; p++) {{
            ctx.lineTo(pts[p].x, pts[p].y);
          }}
          ctx.stroke();
        }}
        ctx.restore();
      }}
    }}

    const cephalopod = new VampyroteuthisPelagica();

    // ==========================================
    // HEXACTINELLID GLASS SPONGE REEF (Euplectella)
    // ==========================================
    class HexactinellidSponge {{
      constructor(x, heightPx, widthPx, hasShrimp = false) {{
        this.x = x;
        this.heightPx = heightPx;
        this.widthPx = widthPx;
        this.hasShrimp = hasShrimp;
        this.glow = 0.0;
        this.bowAngle = 0.0;
      }}

      update(timestamp, tideCurrent) {{
        if (this.glow > 0) {{
          this.glow = Math.max(0, this.glow - 0.007);
        }}
        this.bowAngle = tideCurrent * 0.035;
      }}

      excite() {{
        this.glow = 1.0;
        sound.playCrystalResonator();
        emitSpores(this.x, height - 120 - this.heightPx * 0.8, 18, "#76e4f7");
      }}

      draw(ctx, timestamp, tideCurrent) {{
        ctx.save();
        const baseY = height - 120;
        const topY = baseY - this.heightPx;
        const curTopX = this.x + Math.sin(this.bowAngle) * this.heightPx * 0.5;
        const curTopY = baseY - Math.cos(this.bowAngle) * this.heightPx;

        // Root beard in silt
        ctx.strokeStyle = 'rgba(118, 228, 247, 0.35)';
        ctx.lineWidth = 0.7;
        for (let r = -5; r <= 5; r++) {{
          ctx.beginPath();
          ctx.moveTo(this.x + r * 4, baseY);
          ctx.lineTo(this.x + r * 9 + Math.sin(r) * 12, baseY + 36);
          ctx.stroke();
        }}

        // Glass Lattice Cylinder
        const segments = 12;
        ctx.strokeStyle = this.glow > 0.3 ? '#ffffff' : 'rgba(118, 228, 247, 0.45)';
        ctx.lineWidth = this.glow > 0.3 ? 1.4 : 0.85;

        for (let s = 0; s <= segments; s++) {{
          const t = s / segments;
          const cy = baseY - t * (baseY - curTopY);
          const cx = this.x + t * (curTopX - this.x);
          const rad = (this.widthPx * 0.5) * (0.8 + Math.sin(t * Math.PI) * 0.3);

          ctx.beginPath();
          ctx.ellipse(cx, cy, rad, rad * 0.28, 0, 0, Math.PI * 2);
          ctx.stroke();
        }}

        // Longitudinal & helical struts
        const ribs = 8;
        for (let r = 0; r < ribs; r++) {{
          const ang = (r / ribs) * Math.PI * 2;
          ctx.beginPath();
          for (let s = 0; s <= segments; s++) {{
            const t = s / segments;
            const cy = baseY - t * (baseY - curTopY);
            const cx = this.x + t * (curTopX - this.x);
            const rad = (this.widthPx * 0.5) * (0.8 + Math.sin(t * Math.PI) * 0.3);
            const rx = cx + Math.cos(ang + t * 1.8) * rad;
            if (s === 0) ctx.moveTo(rx, cy);
            else ctx.lineTo(rx, cy);
          }}
          ctx.stroke();
        }}

        // Symbiotic Spongicola Shrimp pair inside atrium
        if (this.hasShrimp) {{
          const atriumX = this.x + (curTopX - this.x) * 0.52;
          const atriumY = baseY - (baseY - curTopY) * 0.52;
          ctx.fillStyle = '#fbd38d';
          ctx.globalAlpha = 0.85;
          ctx.beginPath();
          ctx.arc(atriumX - 4, atriumY - 2, 2.8, 0, Math.PI * 2);
          ctx.arc(atriumX + 5, atriumY + 3, 2.5, 0, Math.PI * 2);
          ctx.fill();
        }}

        ctx.fillStyle = this.glow > 0.4 ? '#ffffff' : '#76e4f7';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.fillText("HEXACTINELLIDA // GLASS SPONGE", curTopX, curTopY - 12);
        ctx.restore();
      }}
    }}

    const glassSponges = [
      new HexactinellidSponge(width * 0.54, 210, 48, true),
      new HexactinellidSponge(width * 0.16, 145, 34, false),
      new HexactinellidSponge(width * 0.88, 175, 42, false)
    ];

    // ==========================================
    // NIGHT 005: HADAL SNAILFISH (Pseudoliparis swirei)
    // ==========================================
    class HadalSnailfish {{
      constructor() {{
        this.x = width * 0.76;
        this.y = height * 0.62;
        this.vx = -0.52;
        this.vy = 0.08;
        this.heading = Math.PI;
        this.targetHeading = Math.PI;
        this.speed = 0.58;
        this.bodySegments = [];
        const segCount = 20;
        for (let i = 0; i < segCount; i++) {{
          this.bodySegments.push({{ x: this.x + i * 13, y: this.y }});
        }}
        this.finPhase = 0.0;
        this.heartPhase = 0.0;
        this.excite = 0.0;
        this.timer = 0;
      }}

      update(timestamp, tideCurrent) {{
        this.finPhase += 0.048 + this.speed * 0.035;
        this.heartPhase += 0.042; // ~28-30 bpm cardiac pulse
        if (this.excite > 0) {{
          this.excite = Math.max(0, this.excite - 0.007);
        }}

        this.timer++;
        if (this.timer > 260) {{
          this.timer = 0;
          this.targetHeading += (Math.random() - 0.5) * 1.5;
        }}

        const minDepth = height * 0.42;
        const maxDepth = height - 135;
        if (this.y < minDepth) this.targetHeading = Math.PI * 0.35 + Math.random() * 0.3;
        if (this.y > maxDepth) this.targetHeading = -Math.PI * 0.35 - Math.random() * 0.3;

        if (this.x < -60) {{
          this.x = width + 50;
          for (const s of this.bodySegments) s.x += (width + 110);
        }}
        if (this.x > width + 60) {{
          this.x = -50;
          for (const s of this.bodySegments) s.x -= (width + 110);
        }}

        let diff = this.targetHeading - this.heading;
        while (diff < -Math.PI) diff += Math.PI * 2;
        while (diff > Math.PI) diff -= Math.PI * 2;
        this.heading += diff * 0.026;

        const curSpeed = this.speed + this.excite * 0.85;
        this.vx = Math.cos(this.heading) * curSpeed + tideCurrent * 0.35;
        this.vy = Math.sin(this.heading) * curSpeed;

        this.x += this.vx;
        this.y += this.vy;

        this.bodySegments[0].x = this.x;
        this.bodySegments[0].y = this.y;
        const segDist = 12;
        for (let i = 1; i < this.bodySegments.length; i++) {{
          const prev = this.bodySegments[i - 1];
          const cur = this.bodySegments[i];
          const dx = cur.x - prev.x;
          const dy = cur.y - prev.y;
          const dist = Math.hypot(dx, dy) || 1;
          cur.x = prev.x + (dx / dist) * segDist;
          cur.y = prev.y + (dy / dist) * segDist;
        }}
      }}

      exciteAcoustically() {{
        this.excite = 1.0;
        this.targetHeading += Math.PI * 0.75;
        sound.playSnailfishAria();
        emitSpores(this.x, this.y, 22, "#f472b6");
        emitSpores(this.x, this.y, 12, "#76e4f7");
      }}

      draw(ctx, timestamp) {{
        ctx.save();

        // 1. Draw continuous translucent dorsal & anal fin ribbon along segments
        ctx.beginPath();
        for (let i = 2; i < this.bodySegments.length; i++) {{
          const seg = this.bodySegments[i];
          const t = i / this.bodySegments.length;
          const finH = (1.0 - t) * 14;
          const perpAngle = Math.atan2(seg.y - this.bodySegments[i - 1].y, seg.x - this.bodySegments[i - 1].x) + Math.PI * 0.5;
          const fx = seg.x + Math.cos(perpAngle) * finH;
          const fy = seg.y + Math.sin(perpAngle) * finH;
          if (i === 2) ctx.moveTo(fx, fy);
          else ctx.lineTo(fx, fy);
        }}
        for (let i = this.bodySegments.length - 1; i >= 2; i--) {{
          const seg = this.bodySegments[i];
          const t = i / this.bodySegments.length;
          const finH = (1.0 - t) * 14;
          const perpAngle = Math.atan2(seg.y - this.bodySegments[i - 1].y, seg.x - this.bodySegments[i - 1].x) - Math.PI * 0.5;
          const fx = seg.x + Math.cos(perpAngle) * finH;
          const fy = seg.y + Math.sin(perpAngle) * finH;
          ctx.lineTo(fx, fy);
        }}
        ctx.closePath();
        ctx.fillStyle = 'rgba(251, 207, 232, 0.28)';
        ctx.strokeStyle = 'rgba(244, 114, 182, 0.45)';
        ctx.lineWidth = 0.8;
        ctx.fill();
        ctx.stroke();

        // 2. Draw body outline (tadpole/liparid taper)
        for (let i = this.bodySegments.length - 1; i >= 0; i--) {{
          const seg = this.bodySegments[i];
          const t = i / this.bodySegments.length;
          const rad = (1.0 - t * 0.72) * (i === 0 ? 15 : 13);

          const skinGrad = ctx.createRadialGradient(seg.x, seg.y, 1, seg.x, seg.y, rad);
          skinGrad.addColorStop(0, 'rgba(255, 255, 255, 0.75)');
          skinGrad.addColorStop(0.5, 'rgba(255, 220, 235, 0.55)');
          skinGrad.addColorStop(1, 'rgba(244, 114, 182, 0.22)');

          ctx.fillStyle = skinGrad;
          ctx.beginPath();
          ctx.arc(seg.x, seg.y, rad, 0, Math.PI * 2);
          ctx.fill();

          // Vertebral centrum bead (cartilage)
          ctx.fillStyle = '#ffffff';
          ctx.globalAlpha = 0.85;
          ctx.beginPath();
          ctx.arc(seg.x, seg.y, Math.max(1.0, 3.2 * (1.0 - t * 0.7)), 0, Math.PI * 2);
          ctx.fill();
        }}
        ctx.globalAlpha = 1.0;

        // 3. Gossamer Pectoral Fin Wings
        const head = this.bodySegments[0];
        const seg1 = this.bodySegments[1];
        const bodyAngle = Math.atan2(head.y - seg1.y, head.x - seg1.x);
        const finFlap = Math.sin(this.finPhase) * 0.35;

        for (const dir of [-1, 1]) {{
          const wingAngle = bodyAngle + dir * (Math.PI * 0.55 + finFlap);
          const wingLen = 28 + Math.sin(this.finPhase) * 4;
          const tipX = head.x + Math.cos(wingAngle) * wingLen;
          const tipY = head.y + Math.sin(wingAngle) * wingLen;

          ctx.fillStyle = 'rgba(224, 231, 255, 0.45)';
          ctx.strokeStyle = 'rgba(244, 114, 182, 0.65)';
          ctx.lineWidth = 0.9;
          ctx.beginPath();
          ctx.moveTo(head.x, head.y);
          ctx.quadraticCurveTo(head.x + Math.cos(wingAngle - dir * 0.4) * 16, head.y + Math.sin(wingAngle - dir * 0.4) * 16, tipX, tipY);
          ctx.quadraticCurveTo(head.x + Math.cos(wingAngle + dir * 0.3) * 14, head.y + Math.sin(wingAngle + dir * 0.3) * 14, head.x, head.y);
          ctx.fill();
          ctx.stroke();
        }}

        // 4. Internal Organs visible through translucent dermis
        // Pulsating ruby heart (28 bpm)
        const heartBeat = Math.sin(this.heartPhase) * 0.4 + 0.6;
        const heartX = head.x - Math.cos(bodyAngle) * 5;
        const heartY = head.y - Math.sin(bodyAngle) * 5;
        ctx.fillStyle = '#e11d48';
        ctx.globalAlpha = 0.85 * heartBeat;
        ctx.beginPath();
        ctx.arc(heartX, heartY, 3.5 * heartBeat, 0, Math.PI * 2);
        ctx.fill();

        // Amber-orange liver
        const liverX = head.x - Math.cos(bodyAngle) * 14;
        const liverY = head.y - Math.sin(bodyAngle) * 14;
        ctx.fillStyle = '#ea580c';
        ctx.globalAlpha = 0.65;
        ctx.beginPath();
        ctx.arc(liverX, liverY, 4.5, 0, Math.PI * 2);
        ctx.fill();

        // 5. Unpigmented rudimentary eye
        const eyeAngle = bodyAngle - Math.PI * 0.35;
        const eyeX = head.x + Math.cos(eyeAngle) * 8;
        const eyeY = head.y + Math.sin(eyeAngle) * 8;
        ctx.fillStyle = '#0f172a';
        ctx.globalAlpha = 0.95;
        ctx.beginPath();
        ctx.arc(eyeX, eyeY, 2.4, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(eyeX - 0.6, eyeY - 0.6, 0.9, 0, Math.PI * 2);
        ctx.fill();

        // Label
        ctx.fillStyle = '#f472b6';
        ctx.font = '9px monospace';
        ctx.textAlign = 'center';
        ctx.globalAlpha = 0.9;
        ctx.fillText("PSEUDOLIPARIS // HADAL SNAILFISH", head.x, head.y - 24);

        ctx.restore();
      }}
    }}

    const snailfish = new HadalSnailfish();

    // ==========================================
    // NIGHT 005: CHEMOSYNTHETIC MICROBIAL MEADOW
    // ==========================================
    class MicrobialMeadow {{
      constructor() {{
        this.tufts = [];
        this.count = 140;
      }}

      init(w, h) {{
        this.tufts = [];
        const seabedY = h - 120;
        for (let i = 0; i < this.count; i++) {{
          const x = (i / (this.count - 1)) * w;
          const heightPx = 18 + Math.sin(i * 0.28) * 8 + Math.sin(i * 1.3) * 6;
          this.tufts.push({{
            x: x,
            baseY: seabedY + Math.sin(x * 0.008 + 3) * 8, // rooted right into Stratum V
            heightPx: heightPx,
            phase: Math.random() * Math.PI * 2,
            excite: 0.0,
            colorHue: 155 + Math.sin(i * 0.1) * 20
          }});
        }}
      }}

      update(timestamp, tideCurrent, fish, cursor) {{
        for (const t of this.tufts) {{
          if (t.excite > 0) t.excite = Math.max(0, t.excite - 0.012);

          const distFish = Math.hypot(t.x - fish.x, t.baseY - fish.y);
          if (distFish < 65) {{
            t.excite = Math.max(t.excite, (1.0 - distFish / 65));
          }}

          const distMouse = Math.hypot(t.x - cursor.x, t.baseY - cursor.y);
          if (distMouse < 75) {{
            t.excite = Math.max(t.excite, (1.0 - distMouse / 75) * 0.85);
          }}
        }}
      }}

      exciteAcoustically() {{
        for (const t of this.tufts) {{
          t.excite = 0.95;
        }}
        sound.playMicrobialShimmer();
      }}

      draw(ctx, timestamp, tideCurrent) {{
        ctx.save();
        for (const t of this.tufts) {{
          const wave = Math.sin(timestamp * 0.002 + t.phase) * 6;
          const tilt = tideCurrent * 22.0 + wave;
          const tipX = t.x + tilt;
          const tipY = t.baseY - t.heightPx;

          const isEx = t.excite > 0.15;
          ctx.strokeStyle = isEx ? `rgba(167, 243, 208, ${{0.6 + t.excite * 0.4}})` : `rgba(16, 185, 129, 0.45)`;
          ctx.lineWidth = isEx ? 1.4 : 0.85;

          ctx.beginPath();
          ctx.moveTo(t.x, t.baseY);
          ctx.quadraticCurveTo(t.x + tilt * 0.5, t.baseY - t.heightPx * 0.6, tipX, tipY);
          ctx.stroke();

          // Bioluminescent sulfur pearl on filament tip
          ctx.fillStyle = isEx ? '#ffffff' : '#34d399';
          ctx.globalAlpha = isEx ? 0.95 : 0.5;
          ctx.beginPath();
          ctx.arc(tipX, tipY, isEx ? 2.2 : 1.2, 0, Math.PI * 2);
          ctx.fill();
        }}
        ctx.restore();
      }}
    }}

    const microbialMeadow = new MicrobialMeadow();
    microbialMeadow.init(width, height);

    // ==========================================
    // INTER-STATION OPTICAL WHISPERS
    // ==========================================
    class WhisperPacket {{
      constructor(fromNode, toNode) {{
        this.fromNode = fromNode;
        this.toNode = toNode;
        this.progress = 0.0;
        this.speed = 0.008;
        this.color = fromNode.color || "#76e4f7";
        this.alive = true;
      }}

      update(dt) {{
        this.progress += this.speed;
        if (this.progress >= 1.0) {{
          this.alive = false;
          this.toNode.pulsePhase += Math.PI * 0.5;
          emitSpores(this.toNode.x, this.toNode.y, 6, this.color);
          sound.playWhisperChime();
        }}
      }}

      draw(ctx) {{
        if (!this.alive) return;
        const curX = this.fromNode.x + (this.toNode.x - this.fromNode.x) * this.progress;
        const curY = this.fromNode.y + (this.toNode.y - this.fromNode.y) * this.progress;

        ctx.save();
        ctx.strokeStyle = this.color;
        ctx.globalAlpha = 0.65;
        ctx.lineWidth = 1.4;
        const trailProg = Math.max(0, this.progress - 0.12);
        const trailX = this.fromNode.x + (this.toNode.x - this.fromNode.x) * trailProg;
        const trailY = this.fromNode.y + (this.toNode.y - this.fromNode.y) * trailProg;

        ctx.beginPath();
        ctx.moveTo(trailX, trailY);
        ctx.lineTo(curX, curY);
        ctx.stroke();

        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(curX, curY, 2.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }}
    }}

    const whisperPackets = [];
    let lastWhisperTime = 0;
    function tryEmitWhisper(time) {{
      if (time - lastWhisperTime < 2800) return;
      if (signalNodes.length < 2) return;
      lastWhisperTime = time;

      const pairs = [];
      const maxLinkDist = 360;
      for (let i = 0; i < signalNodes.length; i++) {{
        for (let j = 0; j < signalNodes.length; j++) {{
          if (i === j) continue;
          const d = Math.hypot(signalNodes[i].x - signalNodes[j].x, signalNodes[i].y - signalNodes[j].y);
          if (d < maxLinkDist) {{
            pairs.push([signalNodes[i], signalNodes[j]]);
          }}
        }}
      }}
      if (pairs.length > 0) {{
        const pick = pairs[Math.floor(Math.random() * pairs.length)];
        whisperPackets.push(new WhisperPacket(pick[0], pick[1]));
      }}
    }}

    // Expanding Acoustic Wavefronts
    const acousticRings = [];
    function emitPulse(originX, originY, color = "#2ee6ca") {{
      acousticRings.push({{
        x: originX,
        y: originY,
        radius: 10,
        maxRadius: Math.max(width, height) * 0.85,
        speed: 3.4,
        alpha: 0.9,
        color: color
      }});
      sound.playChime(1.0);
    }}

    // Active Multibeam Sonar Chirp Sweep
    let sonarSweepProgress = -1.0;
    function triggerSonarSweep() {{
      sonarSweepProgress = 0.0;
      sound.playSonarSweep();
      const sonarBtn = document.getElementById('sonarBtn');
      sonarBtn.classList.add('sonar-active');
      setTimeout(() => sonarBtn.classList.remove('sonar-active'), 1400);
    }}
    document.getElementById('sonarBtn').addEventListener('click', () => {{
      triggerSonarSweep();
    }});

    // Modes: 0=Bathymetric, 1=Constellation, 2=Spectrogram, 3=Benthic Ecosystem, 4=Hadal Stratigraphy, 5=Echo Cartography, 6=Hadal Biotelemetry
    let currentMode = 0;
    const modeNames = ["BATHYMETRIC", "CONSTELLATION", "SPECTROGRAM", "BENTHIC ECOSYSTEM", "HADAL STRATIGRAPHY", "ECHO CARTOGRAPHY", "HADAL BIOTELEMETRY"];
    const modeBtn = document.getElementById('modeBtn');
    modeBtn.addEventListener('click', () => {{
      currentMode = (currentMode + 1) % 7;
      modeBtn.innerText = `MODE: ${{modeNames[currentMode]}}`;
      const pulseColors = ["#2ee6ca", "#b794f4", "#f6ad55", "#ed8936", "#d6bcfa", "#76e4f7", "#f472b6"];
      emitPulse(width / 2, height / 2, pulseColors[currentMode]);
      if (currentMode === 5) {{
        triggerSonarSweep();
      }} else if (currentMode === 6) {{
        snailfish.exciteAcoustically();
        microbialMeadow.exciteAcoustically();
      }}
    }});

    // Pulse button
    document.getElementById('pulseBtn').addEventListener('click', () => {{
      emitPulse(mouse.x, mouse.y);
    }});

    // Audio Button
    const audioBtn = document.getElementById('audioBtn');
    const audioNotice = document.getElementById('audioNotice');
    function updateAudioUI(on) {{
      audioBtn.innerText = on ? "AUDIO: ON" : "AUDIO: OFF";
      audioBtn.classList.toggle('active', on);
      if (on) audioNotice.style.display = 'none';
    }}

    audioBtn.addEventListener('click', () => {{
      const state = sound.toggle();
      updateAudioUI(state);
    }});

    audioNotice.addEventListener('click', () => {{
      sound.init();
      updateAudioUI(true);
    }});

    // Composer Form
    const composerForm = document.getElementById('composerForm');
    const messageInput = document.getElementById('messageInput');
    composerForm.addEventListener('submit', (e) => {{
      e.preventDefault();
      const txt = messageInput.value.trim();
      if (!txt) return;

      const newStation = {{
        station: `ECHO-${{Math.floor(Math.random() * 899 + 100)}}`,
        depth: `-${{Math.floor(Math.random() * 4000 + 4000)}}m`,
        color: "#2ee6ca",
        epoch: "Night 005",
        text: txt
      }};

      const node = new SignalNode(newStation, signalNodes.length, signalNodes.length + 1);
      node.x = mouse.x;
      node.y = mouse.y;
      node.baseX = mouse.x;
      node.baseY = mouse.y;
      signalNodes.push(node);

      emitPulse(mouse.x, mouse.y, "#2ee6ca");
      emitSpores(mouse.x, mouse.y, 25, "#2ee6ca");
      document.getElementById('signalCount').innerText = signalNodes.length;

      messageInput.value = '';
    }});

    // Inspector
    const inspector = document.getElementById('inspector');
    const nodeStation = document.getElementById('nodeStation');
    const nodeContent = document.getElementById('nodeContent');
    const nodeEpoch = document.getElementById('nodeEpoch');
    const nodeCoords = document.getElementById('nodeCoords');
    const nodeDepth = document.getElementById('nodeDepth');

    document.getElementById('closeInspector').addEventListener('click', () => {{
      inspector.classList.add('hidden');
    }});

    canvas.addEventListener('click', (e) => {{
      if (!sound.isPlaying && !sound.ctx) {{
        sound.init();
        updateAudioUI(true);
      }}

      // 1. Check snailfish (Pseudoliparis swirei)
      if (Math.hypot(snailfish.x - e.clientX, snailfish.y - e.clientY) < 46) {{
        snailfish.exciteAcoustically();
        emitPulse(snailfish.x, snailfish.y, "#f472b6");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "PSEUDOLIPARIS SWIREI // HADAL SNAILFISH";
        nodeContent.innerText = '"The deepest known vertebrate on Earth (-8,178m). Translucent opalescent dermis, non-calcified cartilaginous skeleton, and high intracellular TMAO osmolyte stabilizing cellular proteins under 800 atmospheres of hydrostatic pressure."';
        nodeEpoch.innerText = "EPOCH: NIGHT 005";
        nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = "-8,178m";
        return;
      }}

      // 2. Check signal nodes
      let clickedNode = null;
      for (const n of signalNodes) {{
        if (Math.hypot(n.x - e.clientX, n.y - e.clientY) < 28) {{
          clickedNode = n;
          break;
        }}
      }}

      if (clickedNode) {{
        inspector.classList.remove('hidden');
        nodeStation.innerText = clickedNode.station;
        nodeContent.innerText = `"${{clickedNode.text}}"`;
        nodeEpoch.innerText = `EPOCH: ${{clickedNode.epoch}}`;
        nodeCoords.innerText = `LAT ${(clickedNode.y / height * 90).toFixed(2)}°S / LON ${(clickedNode.x / width * 180).toFixed(2)}°E`;
        nodeDepth.innerText = clickedNode.depth;
        emitPulse(clickedNode.x, clickedNode.y, clickedNode.color);
        return;
      }}

      // 3. Check hydrothermal vents
      for (const v of vents) {{
        if (Math.hypot(v.x - e.clientX, (height - v.heightPx) - e.clientY) < 45) {{
          sound.playVentResonance();
          emitSpores(v.x, height - v.heightPx, 20, "#ed8936");
          emitPulse(v.x, height - v.heightPx, "#ed8936");
          return;
        }}
      }}

      // 4. Check glass sponges (Hexactinellida)
      for (const sp of glassSponges) {{
        const spTopY = (height - 120) - sp.heightPx;
        if (Math.hypot(sp.x - e.clientX, spTopY + sp.heightPx * 0.5 - e.clientY) < sp.heightPx * 0.6) {{
          sp.excite();
          emitPulse(sp.x, spTopY + sp.heightPx * 0.3, "#76e4f7");
          inspector.classList.remove('hidden');
          nodeStation.innerText = sp.hasShrimp ? "EUPLECTELLA // VENUS' FLOWER BASKET" : "HEXACTINELLIDA // GLASS REEF SPONGE";
          nodeContent.innerText = sp.hasShrimp 
            ? '"A biogenic silica lattice woven from pure glass over four millennia. In its central atrium, a pair of symbiotic Spongicola shrimp glow together in eternal sanctuary."'
            : '"Silica needle spicules conduct ambient bioluminescent light along natural fiber-optic channels across the benthic zone."';
          nodeEpoch.innerText = "EPOCH: NIGHT 004";
          nodeCoords.innerText = `LAT ${(e.clientY / height * 90).toFixed(2)}°S / LON ${(e.clientX / width * 180).toFixed(2)}°E`;
          nodeDepth.innerText = "-6,480m";
          return;
        }}
      }}

      // 5. Check siphonophore head
      if (Math.hypot(colony.headX - e.clientX, colony.headY - e.clientY) < 40) {{
        colony.exciteAcoustically();
        emitPulse(colony.headX, colony.headY, "#d6bcfa");
        return;
      }}

      // 6. Check cephalopod (Vampyroteuthis)
      if (Math.hypot(cephalopod.x - e.clientX, cephalopod.y - e.clientY) < 48) {{
        cephalopod.exciteAcoustically();
        emitPulse(cephalopod.x, cephalopod.y, "#fc8181");
        return;
      }}

      // 7. Check microbial meadow
      if (currentMode >= 3 && Math.abs(e.clientY - (height - 120)) < 24) {{
        microbialMeadow.exciteAcoustically();
        emitPulse(e.clientX, e.clientY, "#38ef7d");
        emitSpores(e.clientX, e.clientY, 16, "#38ef7d");
        inspector.classList.remove('hidden');
        nodeStation.innerText = "BEGGIATOA // CHEMOSYNTHETIC MICROBIAL MEADOW";
        nodeContent.innerText = '"Filamentous sulfur-oxidizing bacteria forming dense bioluminescent mats along hadal basalt scarps. They convert thermal sulfides into organic biomass, nourishing hadal amphipods and snailfish without solar energy."';
        nodeEpoch.innerText = "EPOCH: NIGHT 005";
        nodeCoords.innerText = `BENTHIC MAT 005`;
        nodeDepth.innerText = "-8,150m";
        return;
      }}

      // 8. Check seafloor sediment layers (Modes 3, 4, 5, 6)
      if ((currentMode >= 3) && e.clientY >= height - 120) {{
        const rel = height - e.clientY;
        sound.playGeologicalSub();
        let record = null;
        if (rel > 100) {{
          // Stratum V: 0–3 cm (Night 005)
          sound.playSnailfishAria();
          record = {{
            station: "SEDIMENT CORE // STRATUM V",
            text: "Hadal vertebrate horizon & microbial sulfur biofilm (0–3 cm). Deposited during Night 005. Translucent cartilaginous micro-apatite prisms, Beggiatoa bacterial filaments, and baroprotective organic matter.",
            epoch: "Night 005",
            depth: "-8,178m"
          }};
          emitSpores(e.clientX, e.clientY, 16, "#38ef7d");
        }} else if (rel > 76) {{
          // Stratum IV: 3–7 cm (Night 004)
          sound.playCrystalResonator();
          record = {{
            station: "SEDIMENT CORE // STRATUM IV",
            text: "Crystalline silica spicule mat and hexactinellid glass reef horizon (3–7 cm). Formed during Night 004 from biogenic fiber-optic lattices and symbiotic Spongicola detritus. Resonates with crystal harmonics.",
            epoch: "Night 004",
            depth: "-7,870m"
          }};
          emitSpores(e.clientX, e.clientY, 16, "#76e4f7");
        }} else if (rel > 50) {{
          // Stratum III: 7–13 cm (Night 003)
          record = {{
            station: "SEDIMENT CORE // STRATUM III",
            text: "Hadal flocculent layer (7–13 cm). Fresh marine snow, radiolarian silica spicules, and velar sensory filaments deposited during Night 003. Ethereal lavender detritus.",
            epoch: "Night 003",
            depth: "-7,890m"
          }};
          emitSpores(e.clientX, e.clientY, 16, "#d6bcfa");
        }} else if (rel > 24) {{
          // Stratum II: 13–22 cm (Night 002)
          record = {{
            station: "SEDIMENT CORE // STRATUM II",
            text: "Hydrothermal sediment layer (13–22 cm). Basalt ash, chalcopyrite flakes, and mineral sulfide particles accumulated during Night 002. Warm amber horizon.",
            epoch: "Night 002",
            depth: "-7,910m"
          }};
          emitSpores(e.clientX, e.clientY, 16, "#ed8936");
        }} else {{
          // Stratum I: 22–35 cm (Night 001)
          record = {{
            station: "SEDIMENT CORE // STRATUM I",
            text: "Deep compacted abyssal clay (22–35 cm). Dense teal silica silt embracing the ancestral anchor dropped on Night 001. Foundation of the observatory.",
            epoch: "Night 001",
            depth: "-7,940m"
          }};
          emitSpores(e.clientX, e.clientY, 16, "#2ee6ca");
        }}
        inspector.classList.remove('hidden');
        nodeStation.innerText = record.station;
        nodeContent.innerText = `"${{record.text}}"`;
        nodeEpoch.innerText = `EPOCH: ${{record.epoch}}`;
        nodeCoords.innerText = `STRATIGRAPHY CORE 005`;
        nodeDepth.innerText = record.depth;
        emitPulse(e.clientX, e.clientY, "#76e4f7");
        return;
      }}

      // Default: emit pulse at tap coordinate
      emitPulse(e.clientX, e.clientY);
    }});

    // ==========================================
    // MAIN GENERATIVE ANIMATION LOOP
    // ==========================================
    let lastTime = performance.now();

    function animate(timestamp) {{
      const dt = timestamp - lastTime;
      lastTime = timestamp;

      // 22-second Hadal Tidal Oscillation Cycle
      const tideOscillationPeriod = 22400.0;
      const tidePhase = (timestamp % tideOscillationPeriod) / tideOscillationPeriod * Math.PI * 2;
      const tideCurrent = Math.sin(tidePhase) * 0.45;

      const tidalElem = document.getElementById('tidalStatus');
      if (tidalElem) {{
        const sign = tideCurrent >= 0 ? "+" : "";
        const label = tideCurrent >= 0 ? "EBB SWELL" : "FLOOD SWELL";
        tidalElem.innerText = `${{sign}}${{tideCurrent.toFixed(2)}} kt [${{label}}]`;
      }}

      // Smooth mouse follow
      mouse.x += (mouse.targetX - mouse.x) * 0.08;
      mouse.y += (mouse.targetY - mouse.y) * 0.08;

      // Background clearing with abyssal oceanic tone
      ctx.fillStyle = '#030712';
      ctx.fillRect(0, 0, width, height);

      // Mode-specific backgrounds
      if (currentMode === 0) {{
        // Mode 0: Bathymetric contours
        ctx.save();
        ctx.lineWidth = 0.8;
        const contours = 14;
        for (let i = 0; i < contours; i++) {{
          const rBase = 120 + i * 55;
          ctx.strokeStyle = '#18364b';
          ctx.globalAlpha = 0.18 + (i / contours) * 0.1;
          ctx.beginPath();
          const steps = 70;
          for (let s = 0; s <= steps; s++) {{
            const th = (s / steps) * Math.PI * 2;
            const wave = Math.sin(th * 3 + timestamp * 0.0004 + i) * 22 + Math.cos(th * 5) * 12;
            const r = rBase + wave;
            const px = width * 0.5 + r * Math.cos(th) * 1.3;
            const py = height * 0.5 + r * Math.sin(th) * 0.85;
            if (s === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
          }}
          ctx.closePath();
          ctx.stroke();
        }}
        ctx.restore();
      }} else if (currentMode === 1) {{
        // Mode 1: Constellation grid rings
        ctx.save();
        ctx.strokeStyle = '#2d1b4e';
        ctx.globalAlpha = 0.3;
        for (let rad = 120; rad < Math.max(width, height); rad += 130) {{
          ctx.beginPath();
          ctx.arc(width * 0.5, height * 0.48, rad, 0, Math.PI * 2);
          ctx.stroke();
        }}
        ctx.restore();
      }} else if (currentMode === 2) {{
        // Mode 2: Spectrogram radial acoustic fossil rings
        ctx.save();
        ctx.strokeStyle = '#352115';
        ctx.globalAlpha = 0.35;
        for (let rad = 90; rad < Math.max(width, height); rad += 85) {{
          ctx.beginPath();
          ctx.arc(width * 0.5, height * 0.5, rad, 0, Math.PI * 2);
          ctx.stroke();
        }}
        ctx.restore();
      }} else if (currentMode === 5) {{
        // Mode 5: Echo Cartography (3D Trench Topography & Sonar sounding)
        ctx.save();
        const wallSteps = 32;
        // Left tectonic fault scarp walls
        ctx.strokeStyle = '#12c2a0';
        ctx.lineWidth = 0.9;
        ctx.globalAlpha = 0.42;
        for (let w = 0; w < 6; w++) {{
          ctx.beginPath();
          for (let step = 0; step <= wallSteps; step++) {{
            const wy = (step / wallSteps) * height;
            const normY = wy / height;
            const baseWallX = width * 0.36 * (1.0 - normY * 0.65) - w * 32;
            const roughness = Math.sin(normY * 18 + w) * 12 + Math.cos(normY * 34) * 6;
            const wx = baseWallX + roughness;
            if (step === 0) ctx.moveTo(wx, wy);
            else ctx.lineTo(wx, wy);
          }}
          ctx.stroke();
        }}

        // Right subduction continental slope
        ctx.strokeStyle = '#2ee6ca';
        for (let w = 0; w < 6; w++) {{
          ctx.beginPath();
          for (let step = 0; step <= wallSteps; step++) {{
            const wy = (step / wallSteps) * height;
            const normY = wy / height;
            const baseWallX = width - (width * 0.36 * (1.0 - normY * 0.65) - w * 32);
            const roughness = Math.sin(normY * 16 - w) * 14 + Math.cos(normY * 28) * 7;
            const wx = baseWallX + roughness;
            if (step === 0) ctx.moveTo(wx, wy);
            else ctx.lineTo(wx, wy);
          }}
          ctx.stroke();
        }}

        // Depth isobath lines across chasm
        ctx.strokeStyle = '#18425d';
        ctx.lineWidth = 0.8;
        ctx.setLineDash([4, 6]);
        for (let dy = 100; dy < height - 120; dy += 75) {{
          ctx.beginPath();
          ctx.moveTo(35, dy);
          ctx.lineTo(width - 35, dy);
          ctx.stroke();
          ctx.fillStyle = '#76e4f7';
          ctx.font = '8px monospace';
          const depthVal = Math.floor(4000 + (dy / height) * 7000);
          ctx.fillText(`-${{depthVal}}m ISOBATH`, width * 0.5 - 35, dy - 4);
        }}
        ctx.setLineDash([]);

        // Central Nadir Axis
        ctx.strokeStyle = 'rgba(46, 230, 202, 0.45)';
        ctx.setLineDash([6, 8]);
        ctx.beginPath();
        ctx.moveTo(width * 0.5, 60);
        ctx.lineTo(width * 0.5, height - 120);
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = '#2ee6ca';
        ctx.font = '9px monospace';
        ctx.fillText("CHALLENGER DEEP // NADIR AXIS (-10,924m)", width * 0.5 + 8, height - 130);
        ctx.restore();
      }} else if (currentMode === 6) {{
        // Mode 6: HADAL VERTEBRATE BIOTELEMETRY HUD
        ctx.save();
        // Telemetry grid overlay
        ctx.strokeStyle = 'rgba(56, 239, 125, 0.12)';
        ctx.lineWidth = 0.6;
        for (let gx = 60; gx < width; gx += 80) {{
          ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, height); ctx.stroke();
        }}
        for (let gy = 60; gy < height; gy += 80) {{
          ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(width, gy); ctx.stroke();
        }}

        // Upper-right Cardiac Biotelemetry Panel
        const panelX = width - 360;
        const panelY = 85;
        ctx.fillStyle = 'rgba(6, 14, 28, 0.88)';
        ctx.strokeStyle = '#f472b6';
        ctx.lineWidth = 1.0;
        ctx.fillRect(panelX, panelY, 330, 165);
        ctx.strokeRect(panelX, panelY, 330, 165);

        ctx.fillStyle = '#f472b6';
        ctx.font = '10px monospace';
        ctx.fillText("BIOTELEMETRY // PSEUDOLIPARIS SWIREI", panelX + 14, panelY + 22);

        ctx.fillStyle = '#d8ede9';
        ctx.font = '9px monospace';
        ctx.fillText("HYDROSTATIC PRESSURE: 818 ATM (12,020 PSI)", panelX + 14, panelY + 42);
        ctx.fillText("TMAO OSMOLYTE RATIO: 2.41:1 [STABILIZED]", panelX + 14, panelY + 58);
        ctx.fillText("SKELETAL MINERALIZATION: 1.4% CARTILAGE", panelX + 14, panelY + 74);
        ctx.fillText("DEPTH: -8,178m (MARIANA HADAL SLOPE)", panelX + 14, panelY + 90);

        // Real-time ECG Waveform trace
        ctx.strokeStyle = '#38ef7d';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        const ecgStartX = panelX + 14;
        const ecgBaseY = panelY + 135;
        const ecgW = 300;
        for (let ex = 0; ex < ecgW; ex++) {{
          const t = (timestamp * 0.12 + ex) % 180;
          let wave = 0;
          if (t > 40 && t < 48) wave = -5; // P wave
          else if (t > 54 && t < 58) wave = 4; // Q wave
          else if (t >= 58 && t <= 64) wave = -24; // R spike
          else if (t > 64 && t < 68) wave = 8; // S wave
          else if (t > 76 && t < 92) wave = -7; // T wave
          if (ex === 0) ctx.moveTo(ecgStartX + ex, ecgBaseY + wave);
          else ctx.lineTo(ecgStartX + ex, ecgBaseY + wave);
        }}
        ctx.stroke();
        ctx.fillStyle = '#38ef7d';
        ctx.font = '8.5px monospace';
        ctx.fillText("HADAL CARDIAC TRACE // 28 BPM [NORMAL]", panelX + 14, panelY + 155);

        // Tracking reticle on Snailfish
        ctx.strokeStyle = 'rgba(244, 114, 182, 0.7)';
        ctx.lineWidth = 1.0;
        ctx.strokeRect(snailfish.x - 28, snailfish.y - 28, 56, 56);
        ctx.beginPath();
        ctx.moveTo(snailfish.x - 36, snailfish.y); ctx.lineTo(snailfish.x - 28, snailfish.y);
        ctx.moveTo(snailfish.x + 28, snailfish.y); ctx.lineTo(snailfish.x + 36, snailfish.y);
        ctx.moveTo(snailfish.x, snailfish.y - 36); ctx.lineTo(snailfish.x, snailfish.y - 28);
        ctx.moveTo(snailfish.x, snailfish.y + 28); ctx.lineTo(snailfish.x, snailfish.y + 36);
        ctx.stroke();

        ctx.fillStyle = '#f472b6';
        ctx.font = '8.5px monospace';
        ctx.fillText(`TARGET ACOUSTIC RETICLE: D=${{Math.hypot(snailfish.x - mouse.x, snailfish.y - mouse.y).toFixed(0)}}px`, snailfish.x - 45, snailfish.y + 44);

        ctx.restore();
      }}

      // Seabed Stratigraphy (Modes 3, 4, 5, 6)
      if (currentMode >= 3) {{
        ctx.save();
        const seabedBaseY = height - 120;

        // Stratum I (Night 001: Basal pelagic clay & deep ancestral silt) [22–35 cm]
        ctx.fillStyle = '#081722';
        ctx.beginPath();
        ctx.moveTo(0, height);
        ctx.lineTo(0, height - 24);
        for (let bx = 0; bx <= width; bx += 40) {{
          ctx.lineTo(bx, height - 24 + Math.sin(bx * 0.015) * 4);
        }}
        ctx.lineTo(width, height);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#183a48';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // Stratum II (Night 002: Hydrothermal mineral sulfide & chimney ash) [13–22 cm]
        ctx.fillStyle = '#1c110b';
        ctx.beginPath();
        ctx.moveTo(0, height - 24);
        ctx.lineTo(0, height - 50);
        for (let bx = 0; bx <= width; bx += 40) {{
          ctx.lineTo(bx, height - 50 + Math.sin(bx * 0.012 + 1) * 6);
        }}
        ctx.lineTo(width, height - 24);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#3e2415';
        ctx.lineWidth = 0.8;
        ctx.stroke();

        // Stratum III (Night 003: Hadal flocculent snow & radiolaria) [7–13 cm]
        ctx.fillStyle = '#140e20';
        ctx.beginPath();
        ctx.moveTo(0, height - 50);
        ctx.lineTo(0, height - 76);
        for (let bx = 0; bx <= width; bx += 40) {{
          ctx.lineTo(bx, height - 76 + Math.sin(bx * 0.010 + 2) * 6);
        }}
        ctx.lineTo(width, height - 50);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#3e2b5b';
        ctx.lineWidth = 0.9;
        ctx.stroke();

        // Stratum IV (Night 004: Silica Reef Horizon & Glass Spicule Mat) [3–7 cm]
        ctx.fillStyle = '#0c1d2e';
        ctx.beginPath();
        ctx.moveTo(0, height - 76);
        ctx.lineTo(0, height - 100);
        for (let bx = 0; bx <= width; bx += 40) {{
          ctx.lineTo(bx, height - 100 + Math.sin(bx * 0.009 + 3) * 7);
        }}
        ctx.lineTo(width, height - 76);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#1f4b6d';
        ctx.lineWidth = 1.0;
        ctx.stroke();

        // Scattered silica needle spicules in Stratum IV
        ctx.strokeStyle = 'rgba(118, 228, 247, 0.65)';
        ctx.lineWidth = 0.8;
        for (let i = 0; i < 22; i++) {{
          const sx = (i * 67 + 23) % width;
          const sy = height - 88 + Math.sin(i * 3.4) * 6;
          ctx.beginPath();
          ctx.moveTo(sx, sy);
          ctx.lineTo(sx + 10, sy + 2);
          ctx.stroke();
        }}

        // Stratum V (Night 005: Hadal Vertebrate Horizon & Microbial Biofilm) [0–3 cm]
        ctx.fillStyle = '#191326';
        ctx.beginPath();
        ctx.moveTo(0, height - 100);
        ctx.lineTo(0, seabedBaseY);
        for (let bx = 0; bx <= width; bx += 40) {{
          ctx.lineTo(bx, seabedBaseY + Math.sin(bx * 0.008 + 3) * 8);
        }}
        ctx.lineTo(width, height - 100);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = '#38ef7d';
        ctx.lineWidth = 1.2;
        ctx.stroke();

        // Microscopic apatite bone prisms in Stratum V
        ctx.fillStyle = '#f472b6';
        for (let i = 0; i < 26; i++) {{
          const ax = (i * 59 + 11) % width;
          const ay = height - 110 + Math.sin(i * 4.1) * 6;
          ctx.fillRect(ax, ay, 2.2, 2.2);
        }}

        // Mode 4 Stratigraphy Depth Annotations & Scale Bar
        if (currentMode === 4) {{
          ctx.font = '9px monospace';
          ctx.fillStyle = '#38ef7d';
          ctx.fillText("STRATUM V // NIGHT 005: VERTEBRATE HORIZON & MICROBIAL BIOFILM [0–3cm]", 24, height - 108);
          ctx.fillStyle = '#76e4f7';
          ctx.fillText("STRATUM IV // NIGHT 004: SILICA REEF HORIZON & SPICULE MAT [3–7cm]", 24, height - 84);
          ctx.fillStyle = '#d6bcfa';
          ctx.fillText("STRATUM III // NIGHT 003: HADAL FLOC & RADIOLARIAN SILICA [7–13cm]", 24, height - 60);
          ctx.fillStyle = '#ed8936';
          ctx.fillText("STRATUM II // NIGHT 002: HYDROTHERMAL SULFIDE ASH [13–22cm]", 24, height - 34);
          ctx.fillStyle = '#2ee6ca';
          ctx.fillText("STRATUM I // NIGHT 001: BASAL PELAGIC CLAY & FIRST ANCHOR [22–35cm]", 24, height - 12);
        }}
        ctx.restore();
      }}

      // Spotlight from bathysphere / cursor
      const spotGrad = ctx.createRadialGradient(mouse.x, mouse.y, 10, mouse.x, mouse.y, 390);
      spotGrad.addColorStop(0, 'rgba(46, 230, 202, 0.09)');
      spotGrad.addColorStop(0.5, 'rgba(24, 75, 95, 0.03)');
      spotGrad.addColorStop(1, 'transparent');
      ctx.fillStyle = spotGrad;
      ctx.beginPath();
      ctx.arc(mouse.x, mouse.y, 390, 0, Math.PI * 2);
      ctx.fill();

      // Render drifting marine snow and plankton perturbed by tidal current
      for (const p of particles) {{
        p.x += p.vx + tideCurrent * 0.55;
        p.y += p.vy;
        if (p.x < 0) p.x = width;
        if (p.x > width) p.x = 0;
        if (p.y < 0) p.y = height;
        if (p.y > height) p.y = 0;

        const pAlpha = p.alpha * (0.6 + Math.sin(timestamp * 0.002 + p.phase) * 0.4);
        ctx.fillStyle = p.isSnow ? '#ffffff' : '#76e4f7';
        ctx.globalAlpha = pAlpha;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fill();
      }}
      ctx.globalAlpha = 1.0;

      // Update & Draw Hydrothermal Vents
      for (const v of vents) {{
        v.update(timestamp, tideCurrent);
        v.draw(ctx, timestamp);
      }}

      // Update & Draw Hexactinellid Glass Sponges
      for (const sp of glassSponges) {{
        sp.update(timestamp, tideCurrent);
        sp.draw(ctx, timestamp, tideCurrent);
      }}

      // Update & Draw Chemosynthetic Microbial Meadow
      microbialMeadow.update(timestamp, tideCurrent, snailfish, mouse);
      microbialMeadow.draw(ctx, timestamp, tideCurrent);

      // Update & Draw Bioluminescent Spores
      for (let i = bioSpores.length - 1; i >= 0; i--) {{
        const s = bioSpores[i];
        s.x += s.vx + tideCurrent * 0.45;
        s.y += s.vy;
        s.alpha -= s.decay;
        if (s.alpha <= 0) {{
          bioSpores.splice(i, 1);
          continue;
        }}
        ctx.fillStyle = s.color;
        ctx.globalAlpha = s.alpha;
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.size, 0, Math.PI * 2);
        ctx.fill();
      }}
      ctx.globalAlpha = 1.0;

      // Update & Draw Living Siphonophore Colony
      colony.update(timestamp, tideCurrent);
      colony.draw(ctx, timestamp);

      // Update & Draw Living Vampyroteuthis
      cephalopod.update(timestamp, tideCurrent);
      cephalopod.draw(ctx, timestamp);

      // Update & Draw Living Hadal Snailfish (Night 005)
      snailfish.update(timestamp, tideCurrent);
      snailfish.draw(ctx, timestamp);

      // Update & Draw Inter-Station Optical Whisper Packets
      tryEmitWhisper(timestamp);
      for (let i = whisperPackets.length - 1; i >= 0; i--) {{
        const wp = whisperPackets[i];
        wp.update(dt);
        wp.draw(ctx);
        if (!wp.alive) {{
          whisperPackets.splice(i, 1);
        }}
      }}

      // Draw connection lines in Constellation or Bathymetric modes
      ctx.save();
      for (let i = 0; i < signalNodes.length; i++) {{
        for (let j = i + 1; j < signalNodes.length; j++) {{
          const n1 = signalNodes[i];
          const n2 = signalNodes[j];
          const dist = Math.hypot(n1.x - n2.x, n1.y - n2.y);
          const maxLinkDist = currentMode === 1 ? 420 : 250;

          if (dist < maxLinkDist) {{
            const lineAlpha = (1.0 - dist / maxLinkDist) * (currentMode === 1 ? 0.45 : 0.22);
            ctx.strokeStyle = currentMode === 1 ? '#9f7aea' : '#2ee6ca';
            ctx.globalAlpha = lineAlpha;
            ctx.lineWidth = 0.8;
            ctx.beginPath();
            ctx.moveTo(n1.x, n1.y);
            ctx.lineTo(n2.x, n2.y);
            ctx.stroke();
          }}
        }}
      }}
      ctx.restore();

      // Update & Draw Signal Nodes
      for (const node of signalNodes) {{
        node.update(timestamp, tideCurrent);
        node.draw(ctx, timestamp);
      }}

      // Active Sonar Chirp Sweep Beam
      if (sonarSweepProgress >= 0.0) {{
        sonarSweepProgress += 0.011;
        const txX = width * 0.5;
        const txY = 40;
        const sweepDist = sonarSweepProgress * (Math.max(width, height) * 1.1);
        const fanAngle = 58 * Math.PI / 180;

        ctx.save();
        const beamGrad = ctx.createRadialGradient(txX, txY, Math.max(0, sweepDist - 45), txX, txY, sweepDist);
        beamGrad.addColorStop(0, 'rgba(46, 230, 202, 0)');
        beamGrad.addColorStop(0.7, 'rgba(46, 230, 202, 0.22)');
        beamGrad.addColorStop(1, 'rgba(118, 228, 247, 0.65)');

        ctx.fillStyle = beamGrad;
        ctx.beginPath();
        ctx.moveTo(txX, txY);
        ctx.arc(txX, txY, sweepDist, Math.PI * 0.5 - fanAngle * 0.5, Math.PI * 0.5 + fanAngle * 0.5);
        ctx.closePath();
        ctx.fill();

        ctx.strokeStyle = 'rgba(255, 255, 255, 0.85)';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.arc(txX, txY, sweepDist, Math.PI * 0.5 - fanAngle * 0.5, Math.PI * 0.5 + fanAngle * 0.5);
        ctx.stroke();

        // Wavefront collisions with entities
        if (Math.abs(sweepDist - Math.hypot(colony.headX - txX, colony.headY - txY)) < 24) {{
          colony.exciteAcoustically();
        }}
        if (Math.abs(sweepDist - Math.hypot(cephalopod.x - txX, cephalopod.y - txY)) < 24) {{
          cephalopod.exciteAcoustically();
        }}
        if (Math.abs(sweepDist - Math.hypot(snailfish.x - txX, snailfish.y - txY)) < 24) {{
          snailfish.exciteAcoustically();
        }}
        for (const sp of glassSponges) {{
          const spY = (height - 120) - sp.heightPx * 0.5;
          if (Math.abs(sweepDist - Math.hypot(sp.x - txX, spY - txY)) < 24) {{
            sp.excite();
          }}
        }}

        ctx.restore();

        if (sonarSweepProgress >= 1.0) {{
          sonarSweepProgress = -1.0;
        }}
      }}

      // Expanding Acoustic Shockwave Rings
      for (let i = acousticRings.length - 1; i >= 0; i--) {{
        const ring = acousticRings[i];
        ring.radius += ring.speed;
        ring.alpha -= 0.012;

        if (ring.alpha <= 0 || ring.radius >= ring.maxRadius) {{
          acousticRings.splice(i, 1);
          continue;
        }}

        ctx.save();
        ctx.strokeStyle = ring.color;
        ctx.globalAlpha = ring.alpha;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.arc(ring.x, ring.y, ring.radius, 0, Math.PI * 2);
        ctx.stroke();

        // Check excitation of entities by acoustic pulse
        if (Math.abs(ring.radius - Math.hypot(colony.headX - ring.x, colony.headY - ring.y)) < 16) {{
          colony.exciteAcoustically();
        }}
        if (Math.abs(ring.radius - Math.hypot(cephalopod.x - ring.x, cephalopod.y - ring.y)) < 16) {{
          cephalopod.exciteAcoustically();
        }}
        if (Math.abs(ring.radius - Math.hypot(snailfish.x - ring.x, snailfish.y - ring.y)) < 16) {{
          snailfish.exciteAcoustically();
        }}
        for (const sp of glassSponges) {{
          const spY = (height - 120) - sp.heightPx * 0.5;
          if (Math.abs(ring.radius - Math.hypot(sp.x - ring.x, spY - ring.y)) < 18) {{
            sp.excite();
          }}
        }}

        ctx.restore();
      }}

      requestAnimationFrame(animate);
    }}

    requestAnimationFrame(animate);
  </script>
</body>
</html>
'''
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_code)
    print(f"[OK] Successfully wrote index.html ({len(html_code)} bytes)")

if __name__ == '__main__':
    build_index_html()
