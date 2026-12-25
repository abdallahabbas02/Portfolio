"""Case study pages. Layout mirrors the Figma frames 'Case study N · Web 1440' and '· Phone 393'."""
import json
from build import page, next_card, details, paras, LINKS


def P(text):
    """Paragraphs separated by a blank line, as in the Figma text blocks."""
    return paras(text)


def facts(rows, cols):
    items = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'''<div class="facts-wrap collapsible">
<button class="more-btn" type="button" aria-expanded="false">Project details<i aria-hidden="true"></i></button>
<dl class="facts cols-{cols} more-body">{items}</dl></div>'''


def hero(c):
    parts = [f'<h1>{c["name"]}</h1>', f'<p class="subtitle">{c["subtitle"]}</p>', f'<div class="summary">{P(c["summary"])}</div>',
             facts(c['facts'], c.get('facts_cols', 2))]
    if c.get('proto'):
        parts.append(f'<div class="proto"><a class="btn btn-primary" href="{c["proto"]}" target="_blank" rel="noopener">Try the prototype ↗</a><p class="note">{c["proto_note"]}</p></div>')
    if c.get('hero_note'):
        parts.append(f'<p class="note">{c["hero_note"]}</p>')
    w, h, r = c['hero_size']
    return f'''<section class="cs-hero"><div class="wrap" style="--img-w:{w}px">
<div class="intro">{"".join(parts)}</div>
<img class="hero-img" src="/assets/img/{c['hero_img']}" alt="{c['name']} screens" width="{w}" height="{h}" style="border-radius:{r}px">
</div></section>'''


def stat(n, t):
    return f'<div class="stat"><b>{n}</b><span>{t}</span></div>'


def proof(c):
    s = c['proof']
    kind = s['type']
    quote = f'<p class="quote">{s["quote"]}</p>' if s.get('quote') else ''
    if kind == 'stats':
        ev = '<div class="ev stats">' + ''.join(stat(n, t) for n, t in s['rows']) + '</div>'
    elif kind == 'ba':
        ev = f'''<div class="ev ba-wrap"><p class="cap">{s['caption']}</p><div class="ba">
<div><span>Before</span><b>{s['before'][0]}</b><span>{s['before'][1]}</span></div><b class="ba-arrow">→</b>
<div><span>After</span><b>{s['after'][0]}</b><span>{s['after'][1]}</span></div></div></div>'''
    else:  # bars
        rows = ''.join(f'<div class="bar"><span>{l}</span><b>{v}</b><i><em style="width:{w}%"></em></i></div>' for l, v, w in s['rows'])
        ev = f'<div class="ev bars-wrap"><p class="cap">{s["caption"]}</p><div class="bars">{rows}</div></div>'
    return f'<section class="proof proof-{kind}{" has-quote" if quote else ""}"><div class="wrap">{quote}{ev}</div></section>'


def sec(inner, bg='', cls=''):
    return f'<section class="cs-sec{" tint" if bg == "tint" else ""}{(" " + cls) if cls else ""}"><div class="wrap">{inner}</div></section>'


def head(title, text=None, grey=False, narrow=None):
    t = f'<p class="intro-text{" grey" if grey else ""}"{f" style=max-width:{narrow}px" if narrow else ""}>{text}</p>' if text else ''
    return f'<div class="sec-head"><h2>{title}</h2>{t}</div>'


def two_col(pairs, bg=''):
    cols = ''.join(f'<div><h2>{t}</h2><div class="body">{P(b)}</div></div>' for t, b in pairs)
    return sec(f'<div class="two-col">{cols}</div>', bg)


def started(title, text, img, caption, alt, size, bg='', text_w=608):
    w, h = size
    first, _, rest = text.partition('\n\n')
    if len(rest) < 200:  # short text: show it all, no "Read more"
        first, rest = text, ''
    more = f'<div class="more-body">{P(rest)}</div><button class="more-btn" type="button" aria-expanded="false">Read more<i aria-hidden="true"></i></button>' if rest else ''
    return sec(f'''<div class="started" style="--text-w:{text_w}fr;--img-w:{w}fr">
<div class="txt"><h2>{title}</h2><div class="body collapsible">{P(first)}{more}</div></div>
<figure><img src="/assets/img/{img}" alt="{alt}" loading="lazy" width="{w}" height="{h}" style="aspect-ratio:{w}/{h}"><figcaption>{caption}</figcaption></figure>
</div>''', bg)


def flows(title, intro, groups):
    out = []
    for label, steps in groups:
        items = ''.join(f'<li><span class="track"><i></i></span><div><b>{a}</b><span>{b}</span></div></li>' for a, b in steps)
        lab = f'<p class="flow-label">{label}</p>' if label else ''
        out.append(f'<div class="flow-group">{lab}<ol class="steps" style="--n:{len(steps)}">{items}</ol></div>')
    return sec(head(title, intro, grey=True) + ''.join(out), cls='flows')


def demo(key, title, text, tabs, states, cfg):
    """cfg: toggle, row_label, start(dict state key), bg (screen bg), stroke, narrow intro."""
    tabbtns = ''.join(f'<button role="tab" type="button" data-tab="{i}" aria-selected="false">{t}</button>' for i, t in enumerate(tabs))
    rows = ''
    if cfg.get('toggle'):
        rows += '<div class="ctl-row">Show what I added<button class="switch" type="button" role="switch" aria-checked="true" aria-label="Show what I added"></button></div>'
    if cfg.get('row_label'):
        rows += f'<div class="ctl-row count-row">{cfg["row_label"]}<b class="demo-count"></b></div>'
    box = 'screen-box' + (' stroke' if cfg.get('stroke') else '')
    return sec(head(title, text, narrow=cfg.get('narrow')) + f'''<div class="demo" data-demo='{json.dumps(states)}' data-on="{1 if cfg.get('toggle') else 0}">
<div class="controls"><div class="tabs" role="tablist" style="--n:{len(tabs)}">{tabbtns}</div>{rows}
<p class="explain"></p><div class="chips"></div></div>
<div class="{box}" style="background:{cfg.get('bg', '#fff')}"><img class="demo-img" src="/assets/img/demo/{key}" alt="" width="680" height="560"></div>
</div>''', 'tint', 'demo-sec')


def decisions(title, cards, prefix):
    out = []
    for i, card in enumerate(cards, 1):
        t, label, body = card
        if 'The gap' in body:
            g, f = body.split('The fix')
            g = g.replace('The gap', '').strip()
            txt = f'<p class="k">The gap</p><p class="v">{g}</p><p class="k fix">The fix</p><p class="v">{f.strip()}</p>'
        else:
            txt = f'<p class="v">{body}</p>'
        lab = f'<p class="tag">{label}</p>' if label else ''
        out.append(f'''<article class="decision"><img src="/assets/img/{prefix}-decision-{i}.webp" alt="{t}, screen" loading="lazy" width="409" height="510">
<div class="txt"><h3>{t}</h3>{lab}<div class="gt">{txt}</div></div></article>''')
    rows = ' rows' if all('The gap' in c[2] for c in cards) else ''
    return sec(f'<h2 class="h2">{title}</h2><div class="decisions{rows}">{"".join(out)}</div>')


def design_system(text, colors, fonts):
    sw = ''.join(f'<div class="sw"><i style="background:{h}"></i><span>{n}</span></div>' for n, h in colors)
    ty = ''.join(f'<div class="ty"><b style="font-family:\'{f}\';font-weight:{w}">Aa</b><div><div class="fname" style="font-family:\'{f}\';font-weight:{w}">{name}</div><div class="use">{u}</div></div></div>'
                 for f, w, name, u in fonts)
    return sec(head('Design system', text, grey=True) + f'''<div class="ds">
<div><p class="ds-label">Color</p><div class="swatches">{sw}</div></div>
<div><p class="ds-label">Type</p><div class="types">{ty}</div></div></div>''', cls='ds-sec')


def font_link(fonts):
    fams = {}
    for f, w, name, _ in fonts:
        if f == 'Inter':
            continue
        fams.setdefault(f, set()).add(w)
    if not fams:
        return ''
    q = '&'.join(f'family={f.replace(" ", "+")}:wght@{";".join(str(x) for x in sorted(ws))}' for f, ws in fams.items())
    txt = ''.join(sorted(set('Aa' + ''.join(n for _, _, n, _ in fonts))))
    return f'<link href="https://fonts.googleapis.com/css2?{q}&text={txt.replace(" ", "%20")}&display=swap" rel="stylesheet">'


def build_case(c):
    body = hero(c) + proof(c) + ''.join(c['sections']) \
        + sec(f'<h2 class="h2">The details</h2>{details(c["details"])}', cls='details-sec') \
        + next_card('Next case study', c['next'][0], c['next'][1])
    page(c['name'], c['meta'], 'Case studies', body, f'case-studies/{c["slug"]}/index.html', font_link(c['fonts']))


def build():
    # ---------------- Lumen
    lumen_states = {
        '0|0': {'img': 'lumen-startup-off.webp', 'explain': 'Startup commitments need a risk warning that people accept before they invest (crowdfunding rules, Art. 21).', 'chips': ['Amount', 'Review']},
        '0|1': {'img': 'lumen-startup-on.webp', 'explain': 'Startup commitments need a risk warning that people accept before they invest (crowdfunding rules, Art. 21).', 'chips': ['Amount', '*Risk warning', 'Review']},
        '1|0': {'img': 'lumen-stocks-off.webp', 'explain': 'When no suitability check is done, people must be told before they order (MiFID II).', 'chips': ['ETF', 'Amount']},
        '1|1': {'img': 'lumen-stocks-on.webp', 'explain': 'When no suitability check is done, people must be told before they order (MiFID II).', 'chips': ['ETF', '*No-check notice', 'Amount']},
        '2|0': {'img': 'lumen-gold-off.webp', 'explain': 'Larger gold and silver orders need an identity check first (anti-money-laundering rules).', 'chips': ['Choose product', 'Pay']},
        '2|1': {'img': 'lumen-gold-on.webp', 'explain': 'Larger gold and silver orders need an identity check first (anti-money-laundering rules).', 'chips': ['Choose product', '*Identity check', 'Pay']},
    }
    lumen_fonts = [('Urbanist', 700, 'Urbanist', 'Headings: Bold, Medium'), ('Urbanist', 400, 'Urbanist', 'Body: Regular')]
    build_case({
        'slug': 'lumen', 'name': 'Lumen', 'meta': 'Lumen case study: how EU regulations shape the screens of an investing app.',
        'subtitle': 'How EU regulations shape the screens of an investing app.',
        'summary': 'During my design internship at Hopn, I designed the main phase of their investing app end to end: the phase that added stocks and ETFs, bonds, gold and silver, and startup investments. Each follows different EU rules, but the screens treated them the same. I found 7 gaps and designed the changes to close them.\n\nLumen is a stand-in name; the real product name is confidential.',
        'facts': [('Role', 'Product design intern. Worked as de facto project manager for Phase 5 while designing it end to end'), ('Timeline', 'September 2026 to November 2026'), ('Status', 'Tested with users. Now in development with the dev team'), ('Platform', 'Mobile and web')],
        'facts_cols': 1,
        'proto': LINKS['lumen'], 'proto_note': 'Opens a simplified version of the prototype in a new tab.',
        'hero_img': 'lumen-mockup.webp', 'hero_size': (616, 420, 16),
        'proof': {'type': 'stats', 'quote': 'Every change traces back to a specific rule.', 'rows': [('7', 'gaps between the screens and the EU rules'), ('4', 'investment types, each with its own rules'), ('6', 'people tested the prototype')]},
        'fonts': lumen_fonts,
        'sections': [
            two_col([('Four products, one set of screens', 'Buying a stock, ordering gold and backing a startup can look identical in an app, but the rules behind them are very different. Phase 5 brought all four investment types into one experience, and some flows let people continue with no warning, check or key information.'),
                     ('Owning the phase', 'I joined as a design intern and took ownership of the phase. I checked the EU rules behind each product, in the primary legal texts where I could, mapped the gaps, decided what to fix first and what to log as an assumption, and designed the screens for mobile and web.')]),
            started('Where it started', 'When I picked up Phase 5, the prototype had a single flow, and neither it nor the brief covered the rules behind investing: no knowledge check, no reflection period, nothing specific to startup commitments or bonds.\n\nSo I rebuilt the phase. I went back through the briefs, looked up the EU rules myself and mapped each one to the screens it affects.\n\nEarly on I sketched every screen as a stack of blocks: amount, costs, warnings, confirmation. With this many rules on one screen, blocks are easy to read and hard to confuse, and every rule gets its own place.', 'lumen-sketch.webp', 'Block sketches, drawn by hand', 'Hand-drawn block sketches of the screens', (608, 456), bg='tint'),
            sec(head('Before and after', 'The Invest hub showed one list with no sign of the rules. Now each row names the rules it follows.') + '<img class="ba-img" src="/assets/img/lumen-before-after.webp" alt="Invest hub before and after: each row now names its rules" loading="lazy" width="1280" height="645">', cls='before-after'),
            demo('lumen-startup-on.webp', 'Try the rules yourself', 'Pick an investment type, then switch on what I added to see how the same flow changes.', ['Startup', 'Stocks, ETFs', 'Gold'], lumen_states, {'toggle': True, 'stroke': True, 'bg': '#fff'}),
            decisions('The fixes that mattered most', [
                ('Check what the investor knows', 'Crowdfunding rules', 'The gap Nothing checked what the investor knew before a startup commitment. The fix An eight-question check and a loss simulation, with a state for trying again.'),
                ('Explain the reflection period', 'Crowdfunding rules', 'The gap The four-day reflection period was never explained. The fix Explain it before confirming, with extra consent steps for larger amounts.'),
                ('Check identity on larger orders', 'Consumer and anti‑money‑laundering rules', 'The gap Larger gold and silver orders had no identity check. The fix Verify identity above a set order size, and show the estimated price apart from the final one.')], 'lumen'),
            two_col([('What testing showed', 'I tested the prototype with 6 people, and the results were better than expected. The one pattern: people slowed down right before committing, thinking it over. So I added a calculator that shows whether they could afford the loss. Gold changed too: the first flow showed an estimated price, and now the exact price is confirmed before checkout.'),
                     ('Where it stands', 'Handed over after testing, and now in development with the dev team.')], bg='tint'),
            design_system('One block pattern, reused for every rule. Warnings, costs and key information always look the same, so nothing gets mistaken for something else.',
                          [('Navy', '#0c1d3b'), ('White', '#ffffff'), ('Light gray', '#f5f5f5'), ('Warning', '#fef6e8')], lumen_fonts),
        ],
        'details': [
            ('The seven gaps', '<p>These are findings from my design review against EU rules, not confirmed legal violations.</p><ol><li>Investor knowledge: no knowledge check or loss simulation before a startup commitment.</li><li>Cancellation: the four-day reflection period wasn’t explained.</li><li>Larger amounts: no extra warning or consent for larger commitments.</li><li>Offer information: no key investment information sheet or clear costs.</li><li>Stocks, ETFs and bonds: no notice when a suitability check was missing.</li><li>Gold and silver: no identity check for larger orders.</li><li>Separate areas: the Invest hub didn’t say each type follows its own rules.</li></ol>'),
            ('The other three change groups', paras('Offer information (Art. 23, MiFID II): a key investment information sheet with the required risk warning, and a costs line on the review screen.\n\nStocks, ETFs and bonds (MiFID II): a notice when no suitability check is done, a short knowledge question for complex products, and warnings when a product may not fit.\n\nSeparate areas (ESMA Q&amp;A 3.8): the Invest hub names the rules each investment type follows.')),
            ('How I worked', paras('I studied the EU requirements behind each investment type, using the primary legal texts where I could and noting where I relied on summaries, and turned them into interface proposals.\n\nI set up a naming system for mobile and web screens, kept a 35-row assumption log, and listed open questions for legal and business. Along the way I caught date errors, US-specific wording and a mismatched amount between two screens. Acting as project manager and designer at once meant real trade-offs about what to fix now.\n\nI used AI for research support. The design decisions were mine.')),
            ('What I learned', paras('Moving one check earlier changed the order of the whole journey, and I only saw it by prototyping.\n\nTesting showed the same thing from the user’s side: the moment right before committing is where people need the most support.')),
        ],
        'next': ('KiezKeys', '/case-studies/kiezkeys'),
    })

    # ---------------- KiezKeys
    kk = {str(i): {'img': f'kiezkeys-{n}.webp', 'explain': e, 'count': c} for i, (n, c, e) in enumerate([
        ('all', '6 of 6', 'Everything you track, with what needs action first.'),
        ('viewing', '2 of 6', 'Only the apartments with a viewing coming up.'),
        ('applied', '1 of 6', 'Applications you’ve sent, and what’s still missing.'),
        ('rejected', '3 of 6', 'Rejections stay visible, so you can archive them and move on.')])}
    kk_fonts = [('Montserrat', 700, 'Montserrat', 'Headings: Bold, Regular'), ('Karla', 400, 'Karla', 'Status and labels: Regular')]
    build_case({
        'slug': 'kiezkeys', 'name': 'KiezKeys', 'meta': 'KiezKeys case study: keeping a whole Berlin rental search in one place.',
        'subtitle': 'How to keep a whole rental search in one place.',
        'summary': 'Renting in Berlin means juggling listings, documents, landlord messages and viewings across different apps. KiezKeys keeps the whole search in one place and opens on one question: what needs my attention next?',
        'facts': [('Role', 'Self-initiated side project. I design it end to end'), ('Timeline', 'July 2026 to now'), ('Status', 'In progress. Tested with 6 people'), ('Platform', 'Interactive web app')],
        'proto': LINKS['kiezkeys'], 'proto_note': 'Opens the clickable prototype in a new tab, starting on the dashboard. Best viewed on a laptop.',
        'hero_img': 'kiezkeys-hero.webp', 'hero_size': (568, 387, 11),
        'proof': {'type': 'stats', 'rows': [('4', 'steps from saving a flat to choosing one'), ('6', 'people tested the core flow, each adding a new listing'), ('4 of 6', 'wanted a flat’s status to update on its own')]},
        'fonts': kk_fonts,
        'sections': [
            two_col([('Too many tabs for one flat hunt', 'Finding apartments isn’t the hard part. Keeping track of them is: applications, documents, landlord messages, viewing dates and follow-ups end up scattered across tools. The core question: I’ve found several flats, how do I keep track of all of them?'),
                     ('Built around the sites you already use', 'Instead of another marketplace, I designed a layer that works alongside ImmoScout24 and WG-Gesucht. The first version is only for the person searching. Landlords come later.')]),
            started('Where it started', 'I started KiezKeys in the middle of my own flat hunt in Berlin. I was always struggling to keep up: listings on different sites, applications I had sent, documents landlords asked for, and viewings to remember, all at once.\n\nSo I designed the tool I wished I had.', 'kiezkeys-sketch.webp', 'Flow sketches, drawn by hand', 'Hand-drawn flow sketches in a notebook', (608, 452)),
            flows('From link to decision', 'Four steps from finding a flat to choosing one. Every screen keeps the same order: what needs action, what is in progress, then everything else.',
                  [(None, [('Save a flat', 'Paste a link, check the details, add it to your board'), ('Apply', 'See which documents are ready before you send anything'), ('Keep track', 'Viewings, replies and follow-ups in one feed'), ('Decide', 'Compare the flats you have seen and pick one')])]),
            demo('kiezkeys-all.webp', 'Try the board', 'What needs me now? Switch the status to filter the board. In the prototype, changing an apartment’s status updates its tag, the counts and the filters at once.', ['All', 'Viewing', 'Applied', 'Rejected'], kk, {'row_label': 'Apartments shown', 'bg': '#efebf8', 'narrow': 510}),
            decisions('What shaped the dashboard', [
                ('Attention first', None, 'The dashboard opens on what needs action today, like a viewing tomorrow or a missing document, before the full list.'),
                ('Add a listing in seconds', None, 'Paste a listing URL and KiezKeys fills in the address, rent, size and rooms for you to confirm. If a site blocks importing, or you prefer, type it in.'),
                ('Documents at a glance', None, 'Each listing shows which documents it needs, so you can check off what you have, like 4 of 5. KiezKeys only tracks what’s needed. It doesn’t store or send your documents.')], 'kiezkeys'),
            two_col([('What testing showed', 'Testing showed one clear problem: saving a flat takes too many steps. Most people wanted a flat’s status to update on its own instead of by hand. Their ideas for documents and search pointed the same way: less typing, more done for you.'),
                     ('What’s next', 'KiezKeys is now in an enhancement phase: statuses that update on their own, fewer steps to save a flat, and a document checklist where AI asks short questions so nothing gets missed. Then I’ll test again.')], bg='tint'),
            design_system('Status tags drive the whole board. Brown and beige, inspired by the warmth of Berlin’s neighborhoods, keep it calm. Black keeps it clear.',
                          [('Brown', '#a87563'), ('Beige', '#f2e1a5'), ('Black', '#121212'), ('White', '#ffffff'), ('Green', '#7aa863')], kk_fonts),
        ],
        'details': [
            ('How I tested it', paras('6 people, each adding a new listing to the prototype.\n\n4 of 6 wanted a flat’s status, like viewed or waiting, to update on its own. Saving each flat to the dashboard took too many steps.\n\n2 of 6 wanted a bot that searches for flats based on their preferences while they add their details.\n\nOne participant suggested recording a voice note with the status and letting the app save it. One participant suggested ticking the documents they already have against what the listing asks for.')),
            ('The next round', paras('Once the updates are in, I’ll run the same task with 5 to 6 people who searched for a flat recently, plus two new ones: check which documents a listing still needs, and find what needs attention today.\n\nI’ll compare it with round 1 and look at three things: whether saving a flat takes fewer steps, whether people trust a status that updates on its own, and whether the checklist catches every missing document.')),
        ],
        'next': ('Barista Companion', '/case-studies/barista-companion'),
    })

    # ---------------- Barista Companion
    views = ''.join(f'''<div class="view"><img src="/assets/img/barista-view-{i}.webp" alt="{lab} screens" loading="lazy" width="620" height="520">
<h3>{lab}</h3><ul class="dots">{"".join(f"<li>{x}</li>" for x in notes)}</ul></div>''' for i, (lab, notes) in enumerate([
        ('Barista view', ['Most-ordered drinks first at peak hours', 'Step-by-step guide with pictures', 'Report a wrong recipe in one tap']),
        ('Manager view', ['Edit and publish recipes', 'Review issues reported by baristas', 'One change reaches every barista'])], 1))
    bc_fonts = [('Inter', 800, 'Inter', 'Headings: Extra Bold'), ('Inter', 300, 'Inter', 'Body: Regular, Light')]
    build_case({
        'slug': 'barista-companion', 'name': 'Barista Companion', 'meta': 'Barista Companion case study: a guided recipe app and manager dashboard for a café.',
        'subtitle': 'How a guided recipe app can replace paper printouts on a busy shift.',
        'summary': 'At a café where I used to work, baristas followed recipes from paper printouts that got lost and went out of date. I designed a two-sided system: a guided recipe app for baristas on busy shifts, and a manager dashboard to edit and monitor recipes and handle reported mistakes and complaints. In testing, 6 baristas made drinks 20–30% faster.',
        'facts': [('Role', 'My own initiative. I worked there, saw the problem on every shift and decided to fix it'), ('Timeline', 'February 2026 to July 2026'), ('Status', 'Completed. Tested with 6 baristas'), ('Platform', 'Barista app and manager dashboard')],
        'hero_note': 'Some screens are simplified for confidentiality.',
        'hero_img': 'barista-hero.webp', 'hero_size': (608, 420, 16),
        'proof': {'type': 'ba', 'quote': 'Across all 6 baristas in a simulated rush, <br>recipes were finished 20–30% faster.', 'caption': 'A new hire making a Strawberry Matcha', 'before': ('2:00', 'paper recipe'), 'after': ('1:24', 'with the app')},
        'fonts': bc_fonts,
        'sections': [
            two_col([('Paper recipes in a rush', 'Recipes lived on paper printouts around the café. Under pressure, baristas had to remember many recipes, keep taste consistent and learn new ones with no standard reference. Managers had no easy way to update a recipe or see what kept going wrong.'),
                     ('One system, two sides', 'I designed one shared system, based on my own time behind the bar. Baristas get searchable, step-by-step recipes built for a rush. Managers get a dashboard to edit and publish recipes, keep an eye on them, and follow up on mistakes and complaints that baristas report.')]),
            started('Where it started', 'Working behind the bar, I got new recipes on paper almost every day. My manager would hand me a printout and say we need this one now. One day a recipe slipped under the counter where I couldn’t reach it, and getting the drink right was still on me.\n\nThat’s when I thought: why are we still on paper? The café was growing, with new hires and plans for more stores, so one app with every recipe, plus a dashboard for managers to update them, would help the whole team.\n\nI started with simple sketches that kept everything visible at a glance, then tested a low-fi prototype with my colleagues.', 'barista-sketch.webp', 'Flow sketches, drawn by hand', 'Hand-drawn flow sketches', (342, 456), text_w=874),
            sec(head('Behind the bar, and in the office', 'Baristas follow the recipes. Managers keep them up to date.') + f'<div class="views">{views}</div>', 'tint', 'views-sec'),
            flows('The two flows', 'Two short flows around one shared recipe library. What a manager publishes is what every barista follows next.', [
                ('Barista', [('Home page', 'Featured and most‑ordered drinks'), ('Select drink', 'Search or tap a tile'), ('Step-by-step preparation', 'Pictures and reminders'), ('Prepare drink', 'Follow along mid-rush'), ('Repeat', 'Same drink, every time')]),
                ('Manager', [('Log in', 'Manager access'), ('Dashboard', 'Recipes and reports at a glance'), ('Review reports', 'From baristas'), ('Edit recipe', 'Update steps and photos'), ('Publish update', 'Every barista sees it')])]),
            decisions('What testing changed', [
                ('Find any drink fast', None, 'In the rush test, search only lived on the home screen. Now it’s on every screen, with the most-ordered drinks up front.'),
                ('Steps you can follow mid-rush', None, 'Baristas looked at pictures more than text, so each step got bigger visuals and reminders.'),
                ('Close the loop with managers', None, 'A barista reports a wrong recipe in one tap, the manager fixes it, and every barista gets the update.')], 'barista'),
            two_col([('What testing showed', 'Every barista got faster, from new hires to experienced staff.'), ('Where it stands', 'My part is done: both sides are designed, the barista app and the manager dashboard.')], bg='tint'),
            design_system('Big tiles and buttons you can hit in the middle of a rush. Orange for actions, soft green for navigation.',
                          [('Orange', '#f15f34'), ('Light green', '#d1ffd3'), ('Navy', '#161f3d'), ('Light gray', '#f0f0f0'), ('White', '#ffffff')], bc_fonts),
        ],
        'details': [
            ('How I tested it', paras('Six baristas, from new hires to experienced staff, made three popular drinks under a simulated rush with a low-fi prototype. I timed each drink with the app and against the paper recipe.')),
            ('What I learned', paras('Consistency depends on two things: making the recipe right and keeping the recipe right. Designing from my own frustration on shift, instead of assumptions, is what made the difference. Good UX here improved communication and quality across the whole team, not just one task.')),
        ],
        'next': ('Earthly', '/case-studies/earthly'),
    })

    # ---------------- Earthly
    ea = {str(i): {'img': f'earthly-{n}.webp', 'explain': e, 'count': f'{i + 1} of 4', 'chips': ch, 'plain': True} for i, (n, e, ch) in enumerate([
        ('discover', 'Nearby challenges sit on the map, with more to explore beyond it.', ['Map', 'Explore']),
        ('act', 'Pick a challenge, follow the steps, and you’re enrolled.', ['Challenge', 'Enrolled']),
        ('earn', 'Karma points add up, and the community shows your progress.', ['Community', 'Profile']),
        ('redeem', 'Spend points in the shop. Coupons wait in the wallet with a QR code.', ['Shop', 'Wallet'])])}
    ea_fonts = [('K2D', 700, 'K2D', 'Headings: Bold, ExtraBold'), ('Arimo', 400, 'Helvetica Neue', 'Body: Light, Roman')]
    build_case({
        'slug': 'earthly', 'name': 'Earthly', 'meta': 'Earthly case study: do rewards change everyday habits more than tracking?',
        'subtitle': 'Do rewards change everyday habits more than tracking?',
        'summary': 'People want to live greener but rarely keep it up. For my master’s thesis I tested whether rewards change habits more than tracking does.',
        'facts': [('Role', 'Product Designer, Master’s thesis project'), ('Timeline', 'October 2024 to August 2025'), ('Status', 'Finished. Tested with 12 people'), ('Platform', 'Mobile application')],
        'proto': LINKS['earthly'], 'proto_note': 'Opens the clickable prototype in a new tab.',
        'hero_note': 'Earthly is a conceptual project created for educational purposes. Brand names referenced in the prototype, including Patagonia and others, are used purely as illustrative examples. Earthly has no affiliation, partnership or endorsement from these brands.',
        'hero_img': 'earthly-mockup.webp', 'hero_size': (608, 420, 16),
        'proof': {'type': 'bars', 'quote': '10 of 12 preferred the reward version.', 'caption': 'Finished the action, out of 12 people', 'rows': [('Tracking only', '4 of 12', 33.3), ('With rewards', '10 of 12', 83.3)]},
        'fonts': ea_fonts,
        'sections': [
            two_col([('Caring isn’t the same as doing', 'Many people want to live more sustainably but struggle to make it a habit. Green choices feel inconvenient or unclear, there’s no instant feedback, and motivation fades without visible progress. Most apps track your footprint, but tracking rarely changes behavior.'),
                     ('Testing rewards against tracking', 'I shifted the goal from tracking to changing what people do, built on a simple loop: discover, act, earn, redeem, repeat. Then I tested a tracking-only version against a reward-based one.')]),
            started('How the idea changed', 'My professor’s brief was to get people who love meat to eat less of it. I first explored controlling the supply: a meat license, stricter regulation, or pushing meat alternatives.\n\nA license would be heavy-handed and impossible to put in place, and meat is only one part of a sustainable life. So I stepped back and asked a bigger question: how do you change everyday behavior at all?\n\nThat led to rewards, which could work for meat and for every other green habit.', 'earthly-sketch.webp', 'My idea map, drawn by hand', 'Hand-drawn idea map', (608, 449)),
            flows('The habit loop', 'Every challenge shows the same order: title, description, visual, then the reward, so the reward is always easy to spot.',
                  [(None, [('Discover', 'Nearby challenges on the map'), ('Act', 'Guided steps'), ('Earn', 'Karma points, with CO₂ saved beside them'), ('Redeem', 'Shop rewards, coupons in the wallet'), ('Repeat', 'Progress and streaks')])]),
            demo('earthly-discover.webp', 'Walk through the loop', 'Tap a step to see the real screens.', ['Discover', 'Act', 'Earn', 'Redeem'], ea, {'row_label': 'Step in the loop', 'bg': '#efebf8'}),
            decisions('What the research decided', [
                ('Rewards first, real impact beside them', None, 'In testing, some people felt points could cheapen the cause. After the thesis, I added the real impact, like CO₂ saved, right next to the points.'),
                ('Map first', None, 'Challenges near you sit on a map, one tap from your Wallet and Community.'),
                ('Tracking as a tool', None, 'The footprint calculator and product scan are there when you want them, but the main screen is about acting.')], 'earthly'),
            two_col([('What testing showed', 'After refining it, people used the daily actions more, came back to check their progress, and called it motivating and easy to stick with. Two of six chose a smaller reward because the action mattered more to them.'),
                     ('Where it stands', 'Finished. Earthly was my master’s thesis, completed in August 2025.')], bg='tint'),
            design_system('Plant-inspired greens with an orange accent, so the reward is always the easiest thing to spot.',
                          [('Forest green', '#0b6004'), ('Sage', '#548d5d'), ('Beige', '#dddcc3'), ('Cream', '#f1f1e7'), ('Orange', '#ff9900')], ea_fonts),
        ],
        'details': [
            ('Research and users', paras('A preliminary survey of people aged 15 to 45, plus in-depth interviews with sustainability professionals in design, architecture and retail. Rewards showed real potential, and affordability kept coming up as a barrier, so Earthly rewards actions, not purchases. The audience: young urban people who care about sustainability but struggle to stay consistent, live fast-paced lives and respond to streaks and rewards.')),
            ('How I tested it', paras('Test 1: 12 people had a set time to do two actions, one with tracking only and one with rewards. Most focused on the rewards action: 10 of 12 finished it, while only 4 of 12 finished the tracking-only one. When asked, 10 of 12 preferred the rewards version.\n\nTest 2: 6 people chose between two challenges. 4 picked the one with the highest reward, 2 picked the one with more impact.\n\nBoth were small groups, so these are early signals, not long-term results.')),
            ('More features', paras('Explore actions and sustainable brands, a shop and a wallet with QR coupons, communities with leaderboards, a profile with your own avatar, a short carbon footprint questionnaire and an in-store product scan. An idea beyond the thesis: linking actions to the voluntary carbon credit market.')),
            ('What I learned', paras('Rewards create stronger motivation in the moment, even for people who already care about sustainability. But they shouldn’t replace the value of the action itself, and affordability shapes which rewards actually work. This project pushed me to design beyond the interface, around motivation and long-term habits.')),
        ],
        'next': ('Lumen', '/case-studies/lumen'),
    })
