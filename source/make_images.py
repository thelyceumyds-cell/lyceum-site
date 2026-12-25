# Makes site/og.png (link preview, 1200x630) and site/apple-touch-icon.png (180x180).
import re, io, json, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
SITE = HERE + '../site/'
P = json.load(open(HERE + 'palettes.json'))['olive']
DOM, SUN, NIGHT = P['#1f3bd6'], P['#ff5a2c'], P['#0c0e1d']
crest = re.search(r' d="([^"]+)"', open(HERE + 'crest-ink.svg').read()).group(1)
mark = re.search(r' d="([^"]+)"', open(HERE + 'mark-ink.svg').read()).group(1)
font = TTFont(HERE + 'fonts/InstrumentSerif-normal-latin.woff2')
gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm

def text_path(s, x, y, size):
    pen = SVGPathPen(gs); k = size / upm; cx = 0
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x + cx, y)))
        cx += gs[g].width * k
    return pen.getCommands(), cx

title, w1 = text_path('The Lyceum', 0, 0, 132)
line, w2 = text_path('A forum of public inquiry', 0, 0, 46)
line2, w3 = text_path('in the Socratic tradition', 0, 0, 46)
x0 = 470
og = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="{DOM}"/>
<circle cx="1130" cy="700" r="260" fill="{SUN}"/>
<g transform="translate(80 150) scale(0.17)"><path fill="#fff" fill-rule="evenodd" d="{crest}"/></g>
<path fill="#fff" transform="translate({x0} 300)" d="{title}"/>
<path fill="#fff" transform="translate({x0+4} 388)" d="{line}"/>
<path fill="#fff" transform="translate({x0+4} 446)" d="{line2}"/>
</svg>'''
cairosvg.svg2png(bytestring=og.encode(), write_to=SITE + 'og.png')
icon = f'''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="180" viewBox="0 0 1368 1368">
<rect width="1368" height="1368" fill="{DOM}"/>
<path fill="#fff" fill-rule="evenodd" transform="translate(274 274) scale(.6)" d="{mark}"/></svg>'''
cairosvg.svg2png(bytestring=icon.encode(), write_to=SITE + 'apple-touch-icon.png')
print('wrote og.png and apple-touch-icon.png')
