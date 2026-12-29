import random
random.seed(25)
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><rect width="400" height="300" fill="#0b1026"/>']
for _ in range(70):
    s.append(f'<circle cx="{random.randint(0,400)}" cy="{random.randint(0,170)}" r="{random.random()*1.2+.3:.1f}" fill="#fff" opacity="{random.random()*.6+.3:.2f}"/>')
s.append('<path d="M0 240 Q120 200 240 230 T400 215 V300 H0Z" fill="#e8eef7"/>')
s.append('<rect x="150" y="150" width="100" height="80" fill="#2a1f2d"/><polygon points="140,150 200,110 260,150" fill="#3a2a3d"/>')
s.append('<rect x="185" y="175" width="30" height="28" fill="#ffc66b"/><rect x="185" y="175" width="30" height="28" fill="none" stroke="#1a1220" stroke-width="2"/>')
s.append('<circle cx="200" cy="189" r="40" fill="#ffc66b" opacity=".12"/>')
s.append('<polygon points="200,252 170,300 230,300" fill="#ffc66b" opacity=".18"/>')
s.append('</svg>')
open('images/night.svg','w').write(''.join(s))
