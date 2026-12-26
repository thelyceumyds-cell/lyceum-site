"""Turn the built one-page site into one file per page, so every page has its own address.

Run after build_site.py in live mode:  python3 -I source/split_pages.py site
"""
import sys, re, os, hashlib, json, base64, html

SITE = sys.argv[1].rstrip('/')
ORIGIN = 'https://lyceumforum.org'
src = open(f'{SITE}/index.html', encoding='utf-8').read()

# 1. fonts out of the page and into cacheable files
os.makedirs(f'{SITE}/assets', exist_ok=True)
for name in os.listdir(f'{SITE}/assets'):
    if name.endswith('.woff2'):
        os.remove(f'{SITE}/assets/{name}')
def font_file(m):
    data = base64.b64decode(m.group(1))
    name = hashlib.sha256(data).hexdigest()[:12] + '.woff2'
    open(f'{SITE}/assets/{name}', 'wb').write(data)
    return f'url(/assets/{name})'
src = re.sub(r'url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)', font_file, src)

# 2. find the pages
start = src.index('<main id="content">') + len('<main id="content">')
end = src.index('</main>')
prefix, body, suffix = src[:start], src[start:end], src[end:]
pages = {}
order = []
for m in re.finditer(r'<div data-page="([^"]+)"', body):
    i = m.start(); depth = 0
    for t in re.finditer(r'<div\b|</div>', body[i:]):
        depth += 1 if t.group(0) != '</div>' else -1
        if depth == 0:
            pages[m.group(1)] = body[i:i + t.end()]
            order.append(m.group(1))
            break

def route(p):
    if p == 'front': return '/'
    if p == 'not-found': return '/404.html'
    if p == 'contact': return '/get-involved/'
    if p.startswith('record-'): return '/record/' + p[len('record-'):] + '/'
    return f'/{p}/'

ids = {}
for p, h in pages.items():
    for i in re.findall(r'\bid="([^"]+)"', h):
        ids.setdefault(i, p)

DESC = {
 'front': 'The Lyceum is a free, non-partisan forum for young people in Victoria, BC, student or not. It meets on Fridays at the University of Victoria to argue about public policy, geopolitics, economics and defence.',
 'why': 'Why The Lyceum exists, how it started in early 2026, and what the Latin around the crest means.',
 'fridays': 'Every Friday in term, about 25 young people take one topic and argue it out at the University of Victoria. Free, and open to young people, student or not.',
 'record': 'What is coming up at The Lyceum, how to add it to your calendar, and the record of every sitting so far.',
 'convener': 'Gilbert Imoesi grew up in Nigeria and first convened The Lyceum in early 2026, as a room to argue in public before going home to build.',
 'support': 'The Lyceum is free to attend because supporters pay for the room. Ways to support a season.',
 'letters': 'Letters from The Lyceum: the Friday theme, new positions and early word on bigger events.',
 'speak': 'Come and speak at The Lyceum. Bring twenty minutes and a point of view. We will bring the questions.',
 'join': 'Join The Lyceum. It is free, takes two minutes, and is open to young people, student or not.',
 'contact': 'Get involved with The Lyceum: propose a question, help run it, or come and speak.',
 'summit': 'The Nexus Summit: three days on trade between Canada and Africa at the University of Victoria in spring 2027.',
 'privacy': 'What The Lyceum collects, why, and how to have it removed.',
}

legacy = {p: route(p) for p in pages if p not in ('not-found',)}
legacy.update({i: route(p) + '#' + i for i, p in ids.items() if i not in legacy and p != 'not-found'})

script_new = '''<script>{
 console.log('%cSalve, quaerens.', 'font:italic 20px Georgia,serif;color:#e3a72f');
 console.log('You opened the console, so you have found one of the ten secrets. Keep looking.');
 const bar = document.getElementById('bar');
 const menu = bar.querySelector('.menu');
 menu.addEventListener('click', () => { const open = bar.classList.toggle('open'); menu.setAttribute('aria-expanded', open); menu.textContent = open ? 'Close' : 'Menu'; });
 // links from the old one-page site, like lyceumforum.org/#summit, still land on the right page
 const old = LEGACY;
 const h = decodeURIComponent(location.hash.slice(1));
 if (h && !document.getElementById(h) && old[h]) location.replace(old[h]);
 const here = location.pathname;
 for (const a of bar.querySelectorAll('.nav a')) { const p = a.getAttribute('href'); if (p !== '/' && here.startsWith(p)) a.setAttribute('aria-current', 'page'); }
 if (document.querySelector('iframe[data-tally-src]')) {
  const s = document.createElement('script'); s.src = 'https://tally.so/widgets/embed.js'; s.onload = () => window.Tally.loadEmbeds();
  document.body.append(s);
 }
 const field = document.getElementById('calendar-feed');
 if (field) {
  const copy = document.getElementById('calendar-copy');
  const said = document.getElementById('calendar-said');
  copy.hidden = false;
  copy.addEventListener('click', async () => {
   try { await navigator.clipboard.writeText(field.value); said.textContent = 'Copied. Paste it into your calendar app.'; }
   catch { field.focus(); field.select(); said.textContent = 'The address is selected. Copy it from here.'; }
  });
  const load = document.getElementById('calendar-load');
  const view = document.getElementById('calendar-view');
  load.hidden = false;
  document.getElementById('calendar-note').hidden = false;
  load.addEventListener('click', () => {
   const frame = document.createElement('iframe');
   frame.title = 'The Lyceum events calendar';
   frame.src = document.getElementById('calendar-show').href;
   frame.loading = 'lazy';
   view.append(frame);
   load.hidden = true;
  });
 }
}</script>'''.replace('LEGACY', json.dumps(legacy, ensure_ascii=False))
s0 = suffix.index('<script>{'); s1 = suffix.index('}</script>', s0) + len('}</script>')
suffix = suffix[:s0] + script_new + suffix[s1:]

# events for search engines
EVENTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'events.json'), encoding='utf-8'))
place = {'@type': 'Place', 'name': 'University of Victoria', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Victoria', 'addressRegion': 'BC', 'addressCountry': 'CA'}}
org = {'@type': 'Organization', 'name': 'The Lyceum', 'url': ORIGIN + '/', 'logo': ORIGIN + '/apple-touch-icon.png', 'sameAs': ['https://www.instagram.com/thelyceum.yds/']}
def ld(p):
    items = []
    if p == 'front':
        items.append({'@context': 'https://schema.org', **org})
    if p in ('front', 'record'):
        for e in EVENTS:
            pl = dict(place, name=e.get('room', 'University of Victoria'))
            items.append({'@context': 'https://schema.org', '@type': 'Event', 'name': e['name'], 'startDate': e['start'], **({'endDate': e['end']} if e.get('end') else {}),
                          'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
                          'location': pl, 'description': e['description'], 'isAccessibleForFree': True, 'organizer': {'@type': 'Organization', 'name': 'The Lyceum', 'url': ORIGIN + '/'},
                          'url': ORIGIN + '/record/#calendar'})
    return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in items)

def rewrite_links(h, p):
    def fix(m):
        x = m.group(1)
        if x == 'content': return m.group(0)
        if x in pages: return f'href="{route(x)}"'
        if x in ids:
            return f'href="#{x}"' if ids[x] == p else f'href="{route(ids[x])}#{x}"'
        return m.group(0)
    return re.sub(r'href="#([^"]+)"', fix, h)

written = []
for p in order:
    h = pages[p]
    h = re.sub(r'(<div data-page="[^"]+" data-title="[^"]*") hidden>', r'\1>', h, count=1)
    title = html.unescape(re.search(r'data-title="([^"]*)"', h).group(1))
    url = ORIGIN + route(p) if p != 'not-found' else ORIGIN + '/'
    doc = prefix + h + suffix
    doc = re.sub(r'<title>[^<]*</title>', '<title>' + html.escape(title, quote=False) + '</title>', doc, count=1)
    doc = doc.replace('<link rel="canonical" href="https://lyceumforum.org/">', f'<link rel="canonical" href="{url}">' if p != 'not-found' else '<meta name="robots" content="noindex">')
    doc = doc.replace('<meta property="og:url" content="https://lyceumforum.org/">', f'<meta property="og:url" content="{url}">')
    short = title.split(' | ')[0] if p != 'front' else 'The Lyceum'
    doc = doc.replace('<meta property="og:title" content="The Lyceum">', f'<meta property="og:title" content="{html.escape(short)}">')
    d = DESC.get(p) or (re.search(r'<p class="big">(.*?)</p>', h).group(1) if re.search(r'<p class="big">(.*?)</p>', h) else DESC['front'])
    d = html.escape(re.sub(r'<[^>]+>', '', html.unescape(d)))
    doc = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', doc, count=1)
    doc = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', doc, count=1)
    doc = doc.replace('href="apple-touch-icon.png"', 'href="/apple-touch-icon.png"').replace('href="crest-dark.svg"', 'href="/crest-dark.svg"').replace('href="crest-light.svg"', 'href="/crest-light.svg"')
    doc = doc.replace('</head>', ld(p) + '</head>', 1)
    doc = rewrite_links(doc, p)
    if p == 'privacy':
        doc = doc.replace('<p class="motto"><span lang="la">Iuvenis, stultus, quaerens</span>', '<p class="motto"><span lang="la">Iuvenis, stultus, quaerens<span aria-hidden="true">, ridens</span></span>', 1)
    if p == 'convener':
        doc = doc.replace('<main', '<!-- Salve, quaerens. You looked behind the page, and that is one of the ten secrets. -->\n<main', 1)
    r = route(p)
    path = SITE + ('/index.html' if r == '/' else r if r.endswith('.html') else r + 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(doc)
    written.append((r, path, len(doc)))

urls = [r for r, _, _ in written if not r.endswith('.html')]
open(f'{SITE}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{ORIGIN}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(f'{SITE}/robots.txt', 'w').write(f'# Salve, quaerens. Robots may pass, and you have found one of the ten secrets.\nUser-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n')
for r, path, n in written:
    print(f'{r:60} {n}')
