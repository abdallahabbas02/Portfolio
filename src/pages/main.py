from build import page, contact_section, LINKS

PROJECTS = [
    ('lumen', 'Lumen', 'How EU rules shape app screens', 'card-lumen',
     'Internship at Hopn. I designed the main phase of an investing app end to end, adding stocks, bonds, gold and startup investments. I found 7 gaps between the screens and the EU rules and designed the fixes for them.'),
    ('kiezkeys', 'KiezKeys', 'Rental search dashboard for Berlin', 'card-kiezkeys',
     'A personal project, born from my Berlin flat hunt. One dashboard for listings, applications, documents and viewings that shows what needs your attention next. Testing with 6 people shaped the next version: fewer steps to save a flat, and statuses that update on their own.'),
    ('barista-companion', 'Barista Companion', 'Recipe app and management dashboard for a café', 'card-barista',
     'Started at a café where I used to work, after seeing the same problem on every shift. A recipe app for baristas and a dashboard for managers, replacing paper printouts. In a simulated rush, recipes were finished 20–30% faster.'),
    ('earthly', 'Earthly', 'Rewards for greener habits', 'card-earthly',
     'My master’s thesis. A sustainability app that rewards eco-friendly actions instead of only tracking them. In testing, 10 of 12 people preferred the version with rewards over tracking alone.'),
]

VISUAL = [
    ('noon', 'Noon', 'E-commerce campaigns and advertisements', 'cards/noon.webp'),
    ('shababco', 'Shababco & WE', 'Social media and event designs for Shababco Volume 6, sponsored by WE, at Walk of Cairo.', 'cards/shababco.webp'),
    ('el-waksa', 'El Waksa', 'An animated story series of my own creation.', 'cards/waksa.webp'),
]


def project_list(first_open=True):
    out = ['<div class="projects">']
    for i, (slug, name, desc, img, text) in enumerate(PROJECTS):
        out.append(f'''<details class="project"{" open" if (i == 0 and first_open) else ""}>
<summary><div><h3>{name}</h3><p class="desc">{desc}</p></div><span class="icon" aria-hidden="true"></span></summary>
<div class="body"><img src="/assets/img/{img}.webp" alt="{'KiezKeys dashboard in a browser window' if slug == 'kiezkeys' else name + ' app screens on two phones'}" loading="lazy" width="560" height="350">
<div><p>{text}</p><a class="btn btn-primary" href="/case-studies/{slug}">Read the case study</a></div></div>
</details>''')
    out.append('</div>')
    return ''.join(out)


def visual_cards(cls=''):
    return f'<div class="cards{cls}">' + ''.join(f'''<a class="card" href="/visual-work/{slug}">
<img src="/assets/img/{img}" alt="{name}" loading="lazy" width="409" height="308"{' class="fit"' if slug == 'noon' else ''}>
<div class="meta"><h3>{name}</h3><p>{text}</p></div></a>''' for slug, name, text, img in VISUAL) + '</div>'


ABOUT = '''<p>Most products are designed for the moment everything works. I design for the moment it doesn’t: the payment that fails halfway, the rule that blocks an investment, the user who’s one tap away from giving up.</p>
<p>I’m Abdallah, a product designer in Berlin with 2+ years of experience. Most recently at Hopn, I designed the investor side of an investment app end to end and worked on AI products. Before that, I worked with clients at Peer Studios, and in e-commerce at Noon, designing ads on Noon’s website for brands like Samsung, Adidas and P&amp;G, plus Noon’s own campaigns.</p>
<p>Along the way, I turned paper recipes into an app for a café team, explored how rewards can nudge people toward more sustainable everyday habits for my master’s thesis, and started KiezKeys after my own flat hunt in Berlin got out of hand.</p>'''


def about_block(tag='h2'):
    return f'''<div class="about-grid">
<img src="/assets/img/photo.webp" alt="Portrait of Abdallah Abbas" width="280" height="340" loading="lazy">
<div class="about-text"><{tag} class="h-section">About</{tag}>{ABOUT}
<a class="btn btn-secondary" href="/assets/Abdallah-Abbas-CV.pdf" target="_blank" rel="noopener">Download CV</a></div></div>'''


def build():
    hero = '''<section class="hero"><div class="wrap">
<div><h1>I do the thinking,<br>so your users <em>don’t&nbsp;have&nbsp;to.</em></h1>
<p>Hello, I’m Abdallah, a product designer in Berlin who started out as an artist. I turn rules, edge cases and messy flows into products that feel simple.</p>
<div class="actions"><a class="btn btn-primary" href="#work">See my work</a><a class="btn btn-secondary" href="#contact">Get in touch</a></div></div>
<div class="abzu" role="button" tabindex="0" aria-label="Abzu, a character drawn by Abdallah. Click to hear what he says." data-src="/assets/img/">
<div class="bubble" aria-live="polite"></div>
<img class="face" src="/assets/img/abzu-05.webp" alt="" width="212" height="270">
<span class="hair" aria-hidden="true"></span>
</div>
</div></section>'''
    body = hero + f'''
<section class="section work-sec" id="work"><div class="wrap"><h2 class="h-section">Case studies</h2>{project_list()}</div></section>
<section class="section vw-sec"><div class="wrap"><h2 class="h-section">Visual work</h2><p class="lead">Campaigns, branding and my own illustration. It’s where my visual craft comes from.</p>{visual_cards()}</div></section>
<section class="section tint"><div class="wrap">{about_block()}</div></section>
{contact_section()}'''
    page(None, 'Abdallah Abbas, product designer in Berlin. I turn rules, edge cases and messy flows into products that feel simple.', 'Home', body, 'index.html')

    page('Case studies', 'Product design case studies by Abdallah Abbas: Lumen, KiezKeys, Barista Companion and Earthly.', 'Case studies',
         f'<section class="page-title"><div class="wrap"><h1>Case studies</h1></div></section><section class="section" style="padding-top:32px"><div class="wrap">{project_list()}</div></section>',
         'case-studies/index.html')

    page('Visual work', 'Campaigns, branding and illustration by Abdallah Abbas.', 'Visual work',
         f'<section class="page-title vw-list-title"><div class="wrap"><h1>Visual work</h1><p>Campaigns, branding and my own illustration.</p></div></section><section class="section vw-list"><div class="wrap">{visual_cards(" stack")}</div></section>',
         'visual-work/index.html')

    page('About', 'About Abdallah Abbas, product designer in Berlin.', 'About',
         f'<section class="section tint about-page"><div class="wrap">{about_block("h1")}</div></section>', 'about/index.html')

    page('Contact', 'Get in touch with Abdallah Abbas.', 'Contact', contact_section('h1'), 'contact/index.html')
    build_404()


def build_404():
    body = '''<section class="nf"><div class="wrap">
<img src="/assets/img/abzu-02.webp" alt="" width="212" height="270">
<h1>This page doesn’t exist.</h1>
<p>The link may be old or mistyped. Abzu looked everywhere.</p>
<div class="actions"><a class="btn btn-primary" href="/">Go to the home page</a><a class="btn btn-secondary" href="/case-studies">See case studies</a></div>
</div></section>'''
    page('Page not found', 'This page doesn’t exist.', '', body, '404.html')
