import sys, re, json, base64, html, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
mode = sys.argv[1]            # preview or live
out = sys.argv[2]
pal = sys.argv[3] if len(sys.argv) > 3 else 'olive'
P = json.load(open(HERE + 'palettes.json'))[pal]
NAMES = {'tyrian': 'Deep Tyrian purple, pale stone and gold', 'olive': 'Deep olive green, warm stone and ochre gold', 'oxblood': 'Deep oxblood red, pale stone and gold', 'aubergine': 'Deep aubergine, pale lilac stone and marigold'}
B = HERE
t = open(B + 'template.html', encoding='utf-8').read()

# fonts
fonts = json.load(open(HERE + 'fonts/fonts.json'))
ff = []
for fam, st, sub, fn, ur in fonts:
    data = base64.b64encode(open(HERE + 'fonts/' + fn, 'rb').read()).decode()
    w = '100 900' if fam == 'Inter' else '400'
    ff.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{data}) format('woff2');unicode-range:{ur}}}")
# Instrument Serif draws 1 like a lowercase l, so figures in serif text come from Inter Light
inter = base64.b64encode(open(HERE + 'fonts/Inter-normal-latin.woff2', 'rb').read()).decode()
ff.append(f"@font-face{{font-family:'Lyceum Figures';font-style:normal;font-weight:300;font-display:swap;src:url(data:font/woff2;base64,{inter}) format('woff2');unicode-range:U+0030-0039}}")
t = t.replace('{{FONTS}}', '\n'.join(ff))

crest = re.search(r' d="([^"]+)"', open(B + 'crest-ink.svg').read()).group(1)
mark = re.search(r' d="([^"]+)"', open(B + 'mark-ink.svg').read()).group(1)
t = t.replace('{{CREST}}', crest).replace('{{MARK}}', mark)
fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1368 1368"><circle cx="684" cy="684" r="684" fill="{P['#1f3bd6']}"/><path fill="#fff" fill-rule="evenodd" transform="translate(137 137) scale(.8)" d="{mark}"/></svg>'
t = t.replace('{{FAVICON}}', 'data:image/svg+xml;base64,' + base64.b64encode(fav.encode()).decode())

hero = subprocess.run(['python3', '-I', HERE + 'hero_svg.py'], capture_output=True, text=True, check=True).stdout.strip()
t = t.replace('{{HERO}}', hero)

GC = 'https://calendar.google.com/calendar/u/0?cid=MjI5YmEwZWQxYmYyNmIzNmJiZTI2M2M2NTljYWMwNWYzMTBhZGYzZGI4YWZiZmM0MGViZTU3MTMyYTM5YWExMUBncm91cC5jYWxlbmRhci5nb29nbGUuY29t'
IC = 'webcal://calendar.google.com/calendar/ical/229ba0ed1bf26b36bbe263c659cac05f310adf3db8afbfc40ebe57132a39aa11%40group.calendar.google.com/public/basic.ics'
OL = 'https://outlook.office.com/calendar/0/addfromweb?url=https%3A%2F%2Fcalendar.google.com%2Fcalendar%2Fical%2F229ba0ed1bf26b36bbe263c659cac05f310adf3db8afbfc40ebe57132a39aa11%2540group.calendar.google.com%2Fpublic%2Fbasic.ics&amp;name=The%20Lyceum'
sub = (f'<ul class="btns" aria-label="Subscribe to the events calendar"><li><a class="btn line" href="{GC}">Google Calendar</a></li>'
       f'<li><a class="btn line" href="{IC}">iPhone or Mac</a></li><li><a class="btn line" href="{OL}">Outlook</a></li></ul>')
t = t.replace('{{SUBSCRIBE}}', sub)

poster = ('<svg viewBox="0 0 400 500" aria-hidden="true"><rect width="400" height="500" fill="#0c0e1d"/>'
          '<circle cx="200" cy="230" r="150" fill="#1f3bd6"/><circle cx="200" cy="230" r="92" fill="#ff5a2c"/>'
          '<g class="play" style="transform-origin:200px 230px"><circle cx="200" cy="230" r="44" fill="#fff"/><path d="M188 208 L188 252 L224 230 Z" fill="#0c0e1d"/></g>'
          '<text x="32" y="452" fill="#fff" font-family="Instrument Serif, Georgia, serif" font-size="44">The film</text>'
          '<text x="32" y="478" fill="#c9cce0" font-family="Inter, sans-serif" font-size="14">On Instagram</text></svg>')
t = t.replace('{{POSTER}}', poster)

R = [
 dict(slug='record-2026-12-07-what-nobody-tells-you', day='7', mon='December 2026', dt='2026-12-07', title='What Nobody Tells You',
      blurb='What should young people be doing, and why is BC losing them? Lance Torgerson, founder of Noralta Lodge. No slides, no speech.',
      q='What should young people be doing? And why is BC losing them?',
      body=['On the last day of classes, Lance Torgerson came to talk about business, life and Canada. No slides, no speech, just a moderated free-for-all.'],
      facts=[('Date','<time datetime="2026-12-07">Monday 7 December 2026</time>'),('Time','16:30 to 18:00, Victoria time'),('Place','MacLaurin Building D288, University of Victoria'),('Guest','Lance Torgerson, founder of Noralta Lodge')]),
 dict(slug='record-2026-11-27-who-decides', day='27', mon='November 2026', dt='2026-11-27', title='Who Decides, and What Is It All For?',
      blurb='Experts or voters: who should make the big economic calls? Dr Christopher Ragan, then the room.',
      q='Who should make the big economic decisions, experts or voters?',
      body=['Dr Christopher Ragan opened with about twenty minutes on who should decide, and on what growth, trade and wealth are for. Then the room took over for the rest of the evening.','It was the last of the November Fridays.'],
      facts=[('Date','<time datetime="2026-11-27">Friday 27 November 2026</time>'),('Time','17:00 to 18:30, Victoria time'),('Place','David Strong Building C116, University of Victoria'),('Guest','Dr Christopher Ragan, Max Bell Foundation Senior Fellow, Institute for Research on Public Policy')]),
 dict(slug='record-2026-10-02-markets-missiles-and-middle-powers', day='2', mon='October 2026', dt='2026-10-02', title='Markets, Missiles and Middle Powers', sub='Canada’s Reckoning',
      blurb='Trade, defence and what a middle power does now: one day, 25 tables, two panels.',
      q='Your biggest ally is throwing tantrums. Trade is now a weapon. The world has lost its mind. What is a middle power to do?',
      body=['About 135 people spent a day at the University of Victoria on one question: how does a middle power get by when its closest ally becomes less reliable and trade is used as a weapon?',
            'Students ran the day and opened it with their own papers. Rear-Admiral David Patchell, Commander of Maritime Forces Pacific, gave the keynote and took questions on it. Two panels followed, one on defence and one on trade, with most of the time given to questions from the floor.',
            'Diplomats, public servants and academics hosted the 25 tables, so a student with a question could put it to someone who had done the job.'],
      facts=[('Date','<time datetime="2026-10-02">Friday 2 October 2026</time>'),('Place','Michèle Pujol Room, Student Union Building, University of Victoria')],
      after='Held with the support of UVic’s Faculty of Social Sciences, the Canadian International Council (Victoria) and the CDA Institute.',
      prog=[('The Fight for Canada in a New Age','Student panel',[]),
            ('Keynote and questions','',[('Rear-Admiral David Patchell','Commander, Maritime Forces Pacific')]),
            ('The Hard Power Bill: After the Peace Dividend','Defence panel, moderated by Gilbert Imoesi',[('Jody Thomas','former Deputy Minister of National Defence and former National Security and Intelligence Advisor'),('Senator Rebecca Patterson','retired Rear-Admiral'),('Major-General Luc Girouard','Chief of Staff, Materiel Group, Department of National Defence'),('Penny Bryden','Professor of History, University of Victoria')]),
            ('Beyond the Border: Canada’s Other Cards','Economic panel',[('Phil Calvert','former Canadian Ambassador to Thailand, Cambodia and Laos'),('Edward Akuffo','Associate Professor and Head of Political Science, University of the Fraser Valley'),('Dan Ciuriak','Director, Ciuriak Consulting'),('Christopher Ragan','founding Director, Max Bell School of Public Policy, McGill University')])]),
 dict(slug='record-2026-10-01-extinction-level-threats', day='1', mon='October 2026', dt='2026-10-01', title='Extinction Level Threats in Our Time',
      blurb='Study history, read science fiction, and hedge. Dan Ciuriak on the threats that could end us.',
      q='Study history, read science fiction, and hedge.',
      body=['A talk by Dan Ciuriak, followed by questions.'],
      facts=[('Date','<time datetime="2026-10-01">Thursday 1 October 2026</time>'),('Time','16:00 to 17:30, Victoria time'),('Place','David Strong Building C130, University of Victoria'),('Guest','Dan Ciuriak, Director, Ciuriak Consulting')]),
 dict(slug='record-2026-08-23-whose-canada', day='23–25', mon='August 2026', dt=None, title='Whose Canada?', sub='Inheriting a Defaulted Contract',
      blurb='What does one generation owe the next? A student panel at the Victoria Forum, and a delegation of about 40 UVic students.',
      q='What does one generation owe the next?',
      body=['The Lyceum took part in the Victoria Forum with a delegation of about 40 UVic students, and moderated a student panel there on what one generation owes the next.'],
      facts=[('Date','23 to 25 August 2026'),('Place','Victoria Forum')]),
 dict(slug='record-2026-07-27-africa-and-the-world', day='27', mon='July 2026', dt='2026-07-27', title='Africa and the World in the 21st Century',
      blurb='By mid-century, about a quarter of the world will be African. Ambassador Charles Ray on whether numbers still bring power.',
      q='Do numbers still bring influence in an age of automation?',
      body=['By the middle of this century, about a quarter of the world’s people will be African. Population used to mean power, and the argument of the morning was whether it still does when machines can do so much of the work.','Ambassador Ray spoke with Gilbert Imoesi, who moderated, and then took questions from the audience.'],
      facts=[('Date','<time datetime="2026-07-27">Monday 27 July 2026</time>'),('Time','11:00, Victoria time'),('Place','Online'),('Guest','Ambassador Charles Ray, former United States Ambassador to Cambodia and Zimbabwe')]),
]
def rows(items, h):
    li = []
    for r in items:
        d = f'<b>{r["day"]}</b> {r["mon"]}'
        d = f'<time datetime="{r["dt"]}">{d}</time>' if r['dt'] else d
        li.append(f'<li><a href="#{r["slug"]}"><span class="d">{d}</span><span><{h}>{r["title"]}</{h}><p>{r["blurb"]}</p></span><span class="arr" aria-hidden="true">{'λ' if r['slug'].endswith('2026-07-27-africa-and-the-world') else '→'}</span></a></li>')
    return '<ol class="record">' + ''.join(li) + '</ol>'
t = t.replace('{{RECORD_FRONT}}', rows(R[:5], 'h3')).replace('{{RECORD_ALL}}', rows(R, 'h2'))
UP = [dict(day='19–20', mon='January 2027', title='Tony Gill: Anarchy, What It Is and Isn’t', blurb='Ask most people and anarchy means chaos. Tony Gill, professor of political science at the University of Washington, says it means something else: rules made by communities and enforced by them, without a central government. Tuesday 19 January on campus: doors 16:30, talk 17:00 to 18:30, then the campus pub. A smaller civil discourse workshop follows on Wednesday 20 January at 17:30. Rooms go out in the letters first.'),
      dict(day='29', mon='January 2027', title='An evening with Cael Husband', blurb='Cael Husband works in the Victoria office of the Canadian Trade Commissioner Service, covering ocean and marine technology. No single topic: Cael will speak on several things, so bring your questions. Our first Friday sitting of 2027. 17:30 to 19:00, MacLaurin Building D109.')]
up = '<ol class="record upcoming">' + ''.join(f'<li><div class="row"><span class="d"><b>{u["day"]}</b> {u["mon"]}</span><span><h3>{u["title"]}</h3><p>{u["blurb"]}</p></span><span></span></div></li>' for u in UP) + '</ol>'
t = t.replace('{{UPCOMING}}', up)
pages = []
for r in R:
    sub_ = f'<span>{r["sub"]}</span>' if r.get('sub') else ''
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in r['facts'])
    after = f'<p style="margin-top:16px;color:#d6d9ea">{r["after"]}</p>' if r.get('after') else ''
    prog = ''
    if r.get('prog'):
        items = []
        for name, what, people in r['prog']:
            ppl = ''.join(f'<li><b>{n}</b>, {d}</li>' for n, d in people)
            items.append(f'<li><h3>{name}</h3>' + (f'<p class="note">{what}</p>' if what else '') + (f'<ul>{ppl}</ul>' if ppl else '') + '</li>')
        prog = '<section style="margin-top:56px"><h2>The programme</h2><ol class="prog">' + ''.join(items) + '</ol></section>'
    body = ''.join(f'<p>{p}</p>' for p in r['body'])
    pages.append(f'''<div data-page="{r["slug"]}" data-title="{r["title"]} | The Lyceum, University of Victoria" hidden>
 <section class="head v2"><div class="wrap"><p class="kicker"><a href="#record">The record</a></p><h1>{r["title"]}{sub_}</h1></div></section>
 <div class="wrap body cols">
  <article class="prose"><p class="big">{r["q"]}</p>{body}{prog}<p style="margin-top:32px"><a class="go" href="#record">Back to the record</a></p></article>
  <aside class="side"><div class="card ink"><dl class="facts">{facts}</dl>{after}</div></aside>
 </div>
</div>''')
t = t.replace('{{RECORD_PAGES}}', '\n'.join(pages))

t = t.replace('{{CREST_DARK}}', 'crest-dark.svg').replace('{{CREST_LIGHT}}', 'crest-light.svg')

search = ('The website of The Lyceum, a student-led forum of public inquiry at the University of Victoria in British Columbia. '
          'Readers move between pages on what the forum is, its Friday sittings, the record of past events, the convener, how to support, speak or join the letters, '
          'its events calendar, a membership form and a sign-up form for the Nexus Summit. ' + NAMES[pal] + ', with a colonnade and a rising sun.')
if mode == 'preview':
    headmeta = f'<meta name="claude:search" content="{search}">\n'
else:
    desc = 'A student-led forum of public inquiry at the University of Victoria, in the Socratic tradition. Fridays in term, and the record of what has been argued so far.'
    headmeta = ('<link rel="canonical" href="https://lyceumforum.org/">\n'
                '<meta property="og:type" content="website">\n<meta property="og:site_name" content="The Lyceum">\n'
                '<meta property="og:title" content="The Lyceum">\n'
                f'<meta property="og:description" content="{desc}">\n'
                '<meta property="og:url" content="https://lyceumforum.org/">\n'
                '<meta property="og:image" content="https://lyceumforum.org/og.png">\n'
                '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                '<meta property="og:image:alt" content="The crest of The Lyceum on deep olive green, with the words The Lyceum">\n'
                '<meta name="twitter:card" content="summary_large_image">\n'
                '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n')
t = t.replace('{{HEADMETA}}', headmeta)
t = t.replace('{{ROBOTS}}', '<meta name="robots" content="noindex">\n' if mode == 'preview' else '')
if mode == 'preview':
    t = t.replace('<title>The Lyceum | A forum', '<title>The Lyceum website, redesign | A forum', 1)
def recolour(x):
    for o, n in P.items():
        x = re.sub(re.escape(o), n, x, flags=re.I)
        x = re.sub(re.escape('%23' + o[1:]), '%23' + n[1:], x, flags=re.I)
    return x
parts = re.split(r'(base64,[A-Za-z0-9+/=]+)', t)
t = ''.join(x if x.startswith('base64,') else recolour(x) for x in parts)
left = re.findall(r'\{\{[A-Z_]+\}\}', t)
assert not left, left
open(out, 'w', encoding='utf-8').write(t)
print('wrote', out, len(t))
