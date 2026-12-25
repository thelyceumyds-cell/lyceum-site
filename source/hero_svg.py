# prints the hero colonnade svg
vx, vy = 560, 318          # vanishing point near the sun's centre line
x0, top0, bot0 = 70, 70, 470
cols = []
for i in range(8):
    s = 1/(1+0.42*i)
    x = vx + (x0 - vx)*s
    top = vy + (top0 - vy)*s
    bot = vy + (bot0 - vy)*s
    w = 52*s
    cols.append((x, top, bot, w, s))
out = []
out.append('<svg class="hero-art" viewBox="0 0 640 560" role="img" aria-label="A covered colonnade, like the walks of the Athenian Lyceum, with the sun rising behind it">')
out.append(f'<defs><clipPath id="floor"><polygon points="0,560 640,560 640,{vy + (640 - vx)*(bot0 - vy)/(x0 - vx) + 6:.1f} 0,{vy + (0 - vx)*(bot0 - vy)/(x0 - vx) + 6:.1f}"/></clipPath></defs>')
out.append('<circle cx="430" cy="300" r="190" fill="var(--sun)"/>')
# floor follows the line through the column bases
slope = (bot0 - vy)/(x0 - vx)
yl = vy + (0 - vx)*slope + 6
yr = vy + (640 - vx)*slope + 6
out.append(f'<polygon points="0,560 640,560 640,{yr:.1f} 0,{yl:.1f}" fill="var(--night)"/>')
# floor joints run to the vanishing point
for k in range(-6, 9):
    bx = vx + k*120
    out.append(f'<line clip-path="url(#floor)" x1="{vx}" y1="{vy+6}" x2="{bx}" y2="560" stroke="var(--cobalt)" stroke-width="1.4" opacity=".5"/>')
out.append(f'<polygon points="0,{yl:.1f} 640,{yr:.1f} 640,{yr-0.1:.1f}" fill="none"/>')
# entablature
a = cols[0]; b = cols[-1]
th0, th1 = 34, 34*b[4]
out.append(f'<polygon points="{a[0]-14:.1f},{a[1]-th0:.1f} {b[0]+b[3]+6*b[4]:.1f},{b[1]-th1:.1f} {b[0]+b[3]+6*b[4]:.1f},{b[1]:.1f} {a[0]-14:.1f},{a[1]:.1f}" fill="#fff"/>')
out.append(f'<line x1="{a[0]-14:.1f}" y1="{a[1]-th0*0.45:.1f}" x2="{b[0]+b[3]+6*b[4]:.1f}" y2="{b[1]-th1*0.45:.1f}" stroke="var(--cobalt)" stroke-width="2"/>')
for (x, top, bot, w, s) in reversed(cols):
    cap = 10*s
    out.append(f'<g><rect x="{x-6*s:.1f}" y="{top:.1f}" width="{w+12*s:.1f}" height="{cap:.1f}" fill="#fff"/>'
               f'<rect x="{x:.1f}" y="{top+cap:.1f}" width="{w:.1f}" height="{bot-top-2*cap:.1f}" fill="#fff"/>'
               f'<rect x="{x-6*s:.1f}" y="{bot-cap:.1f}" width="{w+12*s:.1f}" height="{cap:.1f}" fill="#fff"/>')
    for f in (0.3, 0.5, 0.7):
        fx = x + w*f
        out.append(f'<line x1="{fx:.1f}" y1="{top+cap*1.6:.1f}" x2="{fx:.1f}" y2="{bot-cap*1.6:.1f}" stroke="var(--cobalt)" stroke-width="{1.6*s+0.4:.1f}" opacity=".35"/>')
    out.append('</g>')
out.append('</svg>')
print(''.join(out))
