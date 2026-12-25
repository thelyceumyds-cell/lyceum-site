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
hz = vy + 6               # the horizon, level across the whole picture
out.append('<defs>'
           f'<clipPath id="floor"><rect x="0" y="{hz}" width="640" height="{560-hz}"/></clipPath>'
           '<linearGradient id="ground" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="var(--night)" stop-opacity="0"/>'
           '<stop offset=".22" stop-color="var(--night)" stop-opacity="1"/></linearGradient></defs>')
out.append('<circle cx="430" cy="300" r="190" fill="var(--sun)"/>')
out.append(f'<rect x="0" y="{hz}" width="640" height="{560-hz}" fill="url(#ground)"/>')
# floor joints run to the vanishing point
for k in range(-6, 9):
    bx = vx + k*120
    out.append(f'<line clip-path="url(#floor)" x1="{vx}" y1="{hz}" x2="{bx}" y2="560" stroke="var(--cobalt)" stroke-width="1.4" opacity=".5"/>')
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
# a small owl, Athena's bird, perched on the beam above the second column
c = cols[1]; ox = c[0] + c[3]*0.5
oy = a[1]-th0 + ((b[1]-th1) - (a[1]-th0)) * ((ox - (a[0]-14)) / ((b[0]+b[3]+6*b[4]) - (a[0]-14)))
out.append(f'<g transform="translate({ox:.1f} {oy:.1f})">'
           '<path d="M-5.6 0 C-7 -6 -6.4 -11 -4.6 -13.4 L-5.4 -17 L-2.4 -14.6 Q0 -15.4 2.4 -14.6 L5.4 -17 L4.6 -13.4 C6.4 -11 7 -6 5.6 0 Z" fill="#fff"/>'
           '<circle cx="-2.2" cy="-11.2" r="1.5" fill="var(--sun)"/><circle cx="2.2" cy="-11.2" r="1.5" fill="var(--sun)"/>'
           '<path d="M-0.8 -9.4 L0 -8 L0.8 -9.4 Z" fill="var(--sun)"/></g>')
out.append('</svg>')
print(''.join(out))
