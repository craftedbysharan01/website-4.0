"""AI-network background patterns (from the user's references):
 nn-constellation-{white,ink}.png : dot-matrix network graph built from small crosses on a grid
 nn-layers-{white,ink}.svg        : layered neural network, columns of nodes with curved links"""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent / 'assets/img'

def constellation(color, name, W=1800, H=1200, seed=7):
    rnd = random.Random(seed)
    cx, cy, R = W/2, H/2, min(W, H)*0.42
    hubs = []
    while len(hubs) < 26:
        a = rnd.random()*math.tau; r = R*(0.25+0.75*math.sqrt(rnd.random()))
        hubs.append((cx+math.cos(a)*r*1.25, cy+math.sin(a)*r))
    hubs += [(cx+rnd.uniform(-R*.35, R*.35), cy+rnd.uniform(-R*.3, R*.3)) for _ in range(10)]
    G = 8
    cells = {}
    def mark(x, y, w=1):
        k = (int(x//G), int(y//G)); cells[k] = max(cells.get(k, 0), w)
    # edges: nearest neighbours + some long chords
    for i, (x1, y1) in enumerate(hubs):
        near = sorted(range(len(hubs)), key=lambda j: (hubs[j][0]-x1)**2+(hubs[j][1]-y1)**2)[1:4]
        if rnd.random() < .5: near.append(rnd.randrange(len(hubs)))
        for j in near:
            x2, y2 = hubs[j]; d = math.hypot(x2-x1, y2-y1); n = int(d/G)
            for t in range(n):
                if rnd.random() < .62:
                    f = t/n; mark(x1+(x2-x1)*f, y1+(y2-y1)*f)
    # dense hubs
    for (x, y) in hubs:
        rr = rnd.choice([14, 18, 22, 26])
        for gx in range(-rr, rr+1, G):
            for gy in range(-rr, rr+1, G):
                if gx*gx+gy*gy <= rr*rr and rnd.random() < .9: mark(x+gx, y+gy, 2)
    # dense core
    for _ in range(900):
        a = rnd.random()*math.tau; r = R*.38*math.sqrt(rnd.random())
        if rnd.random() < .5: mark(cx+math.cos(a)*r*1.1, cy+math.sin(a)*r)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for (i, j), w in cells.items():
        x, y = i*G+G/2, j*G+G/2; s = 2 if w == 1 else 2.6
        d.line([(x-s, y), (x+s, y)], fill=color, width=1); d.line([(x, y-s), (x, y+s)], fill=color, width=1)
    img.save(ROOT/f'nn-constellation-{name}.png', optimize=True)

def layers(stroke, name, W=1200, H=700):
    sizes = [4, 6, 12, 12, 8, 2]
    xs = [140+i*(W-280)/(len(sizes)-1) for i in range(len(sizes))]
    cols = []
    for x, n in zip(xs, sizes):
        span = min(H-160, n*44); cols.append([(x, H/2-span/2+k*span/max(n-1, 1)) for k in range(n)])
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none" stroke="{stroke}">']
    for a, b in zip(cols, cols[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                mx = (x1+x2)/2
                out.append(f'<path d="M{x1:.0f} {y1:.0f}C{mx:.0f} {y1:.0f} {mx:.0f} {y2:.0f} {x2:.0f} {y2:.0f}" stroke-opacity=".28" stroke-width=".7"/>')
    for col in cols:
        x = col[0][0]; y0 = col[0][1]-22; y1 = col[-1][1]+22
        out.append(f'<rect x="{x-14:.0f}" y="{y0:.0f}" width="28" height="{y1-y0:.0f}" stroke-opacity=".6" stroke-width="1"/>')
        for k, (x, y) in enumerate(col):
            if k % 3 == 1: out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" stroke-opacity=".8"/>')
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2" fill="{stroke}" stroke="none"/>')
    out.append('</svg>')
    (ROOT/f'nn-layers-{name}.svg').write_text(''.join(out))

constellation((255, 255, 255, 255), 'white'); constellation((17, 17, 16, 255), 'ink')
layers('#ffffff', 'white'); layers('#111110', 'ink')
print('ok')
