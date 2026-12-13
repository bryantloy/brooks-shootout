import math, sys, cairosvg
OUT = sys.argv[1]

def pent(cx, cy, R, rot):
    pts = []
    for i in range(5):
        a = math.radians(rot + 72*i)
        pts.append((cx + R*math.sin(a), cy - R*math.cos(a)))
    return pts

def poly(pts):
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"

def ball(cx, cy, r, ink="#14202A"):
    p = 0.38*r
    cpts = pent(cx, cy, p, 0)
    s = []
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ballg)"/>')
    s.append(f'<g clip-path="url(#ballclip)">')
    sw = r*0.045
    ends = []
    for (x, y) in cpts:
        ang = math.atan2(x-cx, -(y-cy))
        ex, ey = cx + 0.66*r*math.sin(ang), cy - 0.66*r*math.cos(ang)
        ends.append((ex, ey))
        s.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{ex:.2f}" y2="{ey:.2f}" stroke="{ink}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
    outer = []
    for i in range(5):
        ang = 36 + 72*i
        a = math.radians(ang)
        ox, oy = cx + 0.97*r*math.sin(a), cy - 0.97*r*math.cos(a)
        pts = pent(ox, oy, 0.31*r, ang+180)
        outer.append(pts)
        s.append(f'<path d="{poly(pts)}" fill="{ink}" stroke="{ink}" stroke-width="{sw*0.6:.2f}" stroke-linejoin="round"/>')
    for (ex, ey) in ends:
        for pts in outer:
            vx, vy = min(pts, key=lambda p: (p[0]-ex)**2 + (p[1]-ey)**2)
            if (vx-ex)**2 + (vy-ey)**2 < (0.45*r)**2:
                s.append(f'<line x1="{ex:.2f}" y1="{ey:.2f}" x2="{vx:.2f}" y2="{vy:.2f}" stroke="{ink}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
    # seams between outer pentagons out to the edge
    for pts in outer:
        pass
    s.append('</g>')
    s.append(f'<path d="{poly(cpts)}" fill="{ink}" stroke="{ink}" stroke-width="{r*0.04:.2f}" stroke-linejoin="round"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ballshade)"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r - r*0.03:.2f}" fill="none" stroke="{ink}" stroke-width="{r*0.06:.2f}"/>')
    return "\n".join(s), (cx, cy, r)

def star(cx, cy, R):
    pts = []
    for i in range(10):
        rr = R if i % 2 == 0 else R*0.42
        a = math.radians(36*i)
        pts.append((cx + rr*math.sin(a), cy - rr*math.cos(a)))
    return poly(pts)

SHIELD = "M -150,-148 Q 0,-196 150,-148 L 150,12 C 150,112 72,160 0,192 C -72,160 -150,112 -150,12 Z"

def badge():
    bsvg, (bx, by, br) = ball(0, -34, 80)
    g = []
    g.append(f'<path d="{SHIELD}" fill="#0B1A4A" transform="translate(0,10)" opacity=".45"/>')  # drop shadow
    g.append(f'<path d="{SHIELD}" fill="url(#shieldg)" stroke="#FFC629" stroke-width="16" stroke-linejoin="round"/>')
    g.append(f'<path d="{SHIELD}" fill="none" stroke="#FFFFFF" stroke-opacity=".9" stroke-width="4" transform="scale(.9) translate(0,-2)"/>')
    # vertical stripes inside shield
    g.append(f'<g clip-path="url(#shieldclip)" opacity=".16"><rect x="-150" y="-200" width="50" height="400" fill="#fff"/><rect x="-50" y="-200" width="50" height="400" fill="#fff" opacity="0"/><rect x="0" y="-200" width="50" height="400" fill="#fff"/><rect x="100" y="-200" width="50" height="400" fill="#fff"/></g>')
    for sx in (-56, 0, 56):
        sy = -146 if sx == 0 else -139
        g.append(f'<path d="{star(sx, sy, 17 if sx==0 else 14)}" fill="#FFC629"/>')
    g.append(f'<circle cx="{bx}" cy="{by+6}" r="{br}" fill="#06123A" opacity=".35"/>')
    g.append(bsvg)
    # ribbon
    y0, h = 62, 64
    g.append(f'<path d="M -196,{y0+14} L -150,{y0+14} L -150,{y0+h+14} L -196,{y0+h+14} L -176,{y0+14+h/2} Z" fill="#9E1B22"/>')
    g.append(f'<path d="M 196,{y0+14} L 150,{y0+14} L 150,{y0+h+14} L 196,{y0+h+14} L 176,{y0+14+h/2} Z" fill="#9E1B22"/>')
    g.append(f'<path d="M -150,{y0+h} L -134,{y0+h+14} L -134,{y0+h} Z M 150,{y0+h} L 134,{y0+h+14} L 134,{y0+h} Z" fill="#5E0E13"/>')
    g.append(f'<rect x="-168" y="{y0}" width="336" height="{h}" rx="6" fill="url(#ribbong)" stroke="#FFC629" stroke-width="5"/>')
    g.append(f'<text x="0" y="{y0+h/2+19}" text-anchor="middle" font-family="Inter Black" font-weight="900" font-size="54" letter-spacing="3" fill="#FFFFFF" stroke="#5E0E13" stroke-width="2" paint-order="stroke">BROOKS</text>')
    g.append(f'<text x="2" y="{y0+h+40}" text-anchor="middle" font-family="Inter Black" font-weight="900" font-size="30" letter-spacing="2" fill="#FFC629">FC</text>')
    return "\n".join(g)

DEFS = f'''<defs>
<radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#2FA45E"/><stop offset="1" stop-color="#0D4424"/></radialGradient>
<linearGradient id="shieldg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A72FF"/><stop offset="1" stop-color="#1A33A6"/></linearGradient>
<linearGradient id="ribbong" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0444A"/><stop offset="1" stop-color="#C21F2A"/></linearGradient>
<radialGradient id="ballg" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#F1F3F5"/><stop offset="1" stop-color="#C9D0D8"/></radialGradient>
<radialGradient id="ballshade" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></radialGradient>
<clipPath id="ballclip"><circle cx="0" cy="-34" r="80"/></clipPath>
<clipPath id="shieldclip"><path d="{SHIELD}"/></clipPath>
</defs>'''

def icon(size_scale, bg=True):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">', DEFS]
    if bg:
        parts.append('<rect width="512" height="512" fill="url(#bg)"/>')
        # pitch stripes
        parts.append('<g opacity=".08">' + "".join(f'<rect x="{x}" y="0" width="64" height="512" fill="#fff"/>' for x in range(0, 512, 128)) + '</g>')
        parts.append('<circle cx="256" cy="256" r="236" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="6"/>')
    parts.append(f'<g transform="translate(256,{252 if bg else 256}) scale({size_scale})">{badge()}</g>')
    parts.append('</svg>')
    return "\n".join(parts)

import os
os.makedirs(OUT, exist_ok=True)
full = icon(1.06)
mask = icon(0.86)
bare = icon(1.22, bg=False)
open(f"{OUT}/icon.svg", "w").write(full)
def png(svg, name, px):
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{OUT}/{name}", output_width=px, output_height=px)
png(full, "icon-512.png", 512)
png(full, "icon-192.png", 192)
png(full, "apple-touch-icon.png", 180)
png(mask, "icon-maskable-512.png", 512)
png(mask, "icon-maskable-192.png", 192)
png(full, "favicon-32.png", 32)
png(bare, "badge.png", 256)
print("done")
