"""Builds the static pages of abdallahabbas.work.
Run: python3 src/build.py   (writes .html files into the project root)
Edit page content in src/pages/*.py; shared layout lives here."""
import json, pathlib, html, importlib.util, re, hashlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = (ROOT / 'src/logo.svg').read_text().strip()
LINKS = json.loads((ROOT / 'data/links.json').read_text())
EMAIL = 'abdallahabbas02@gmail.com'

NAV = [('Home', '/'), ('Case studies', '/case-studies'), ('Visual work', '/visual-work'), ('About', '/about'), ('Contact', '/contact')]


def esc(s):
    return html.escape(s, quote=False)


def header(active):
    links = ''.join(
        f'<a href="{href}"{" aria-current=\"page\"" if name == active else ""}>{name}</a>' for name, href in NAV)
    return f'''<header class="site-header"><div class="wrap">
<a class="logo" href="/" aria-label="Abdallah Abbas, home">{LOGO}</a>
<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="nav" aria-label="Main">{links}</nav>
</div></header>'''


def footer():
    return f'''<footer class="site-footer"><div class="wrap">
<div><h3>Location</h3><p class="small">Berlin, Germany</p></div>
<div><a class="logo" href="/" aria-label="Home">{LOGO}</a>
<div class="socials"><a class="social" href="{LINKS['linkedin']}" aria-label="LinkedIn">in</a><a class="social" href="{LINKS['behance']}" aria-label="Behance">Bē</a></div>
<small class="copy">© 2026 Abdallah Abbas</small></div>
<div><h3>Contact</h3><p class="small"><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div></footer>'''


def page(title, desc, active, body, path, extra_head=''):
    full_title = 'Abdallah Abbas · Product Designer' if title is None else f'{title} · Abdallah Abbas'
    url_path = path.replace('index.html', '').rstrip('/').replace('.html', '')
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://www.abdallahabbas.work/assets/og-logo.jpg">
<meta property="og:url" content="https://www.abdallahabbas.work/{url_path}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Jost:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">{extra_head}
</head>
<body>
{header(active)}
<main>
{body}
</main>
{footer()}
<script src="/js/site.js"></script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
    doc = bust(doc)
    doc = no_orphans(doc)
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    print('wrote', path)


def ver(rel):
    f = ROOT / rel.lstrip('/')
    return hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.is_file() else None


def bust(doc):
    """Add ?v=<content hash> to local asset links so browsers fetch changed files at once."""
    def rep(m):
        url = m.group(2)
        v = ver(url)
        return f'{m.group(1)}{url}?v={v}' if v else m.group(0)
    doc = re.sub(r'((?:src|href|poster)=")(/(?:assets|css|js)/[^"?#]+)', rep, doc)
    # image names inside demo JSON
    doc = re.sub(r'("img": ")([^"?]+\.webp)', lambda m: f'{m.group(1)}{m.group(2)}?v={ver("/assets/img/demo/" + m.group(2))}', doc)
    return doc


NB = '\u00a0'


def glue(text):
    """Keep the last words together so no line ends with a word on its own (or two short ones)."""
    words = text.rstrip().split(' ')
    tail = text[len(text.rstrip()):]
    if len(words) < 4:
        return text
    n = 3 if len(' '.join(words[-3:])) <= 32 else 2
    return ' '.join(words[:-n]) + ' ' + NB.join(words[-n:]) + tail


def no_orphans(doc):
    head, sep, body = doc.partition('<body>')
    body = re.sub(r'>([^<>]{12,})(</(?:p|h1|h2|h3|li|dd|figcaption|span|b|div|em)>)',
                  lambda m: '>' + glue(m.group(1)) + m.group(2), body)
    body = re.sub(r'(\d)–(\d)', '\\1–\u2060\\2', body)  # never break inside ranges like 20–30%
    return head + sep + body


# Shared blocks -------------------------------------------------------------

def contact_section(heading_tag='h2'):
    return f'''<section class="contact" id="contact"><div class="wrap contact-grid">
<div class="contact-intro">
<div><{heading_tag}>Let’s talk.</{heading_tag}>
<p class="intro-text">Working on something with tricky rules, messy flows or too many steps? Tell me about it. The hard parts are my favorite.</p></div>
<div><div class="find">Or find me on <a class="social" href="{LINKS['linkedin']}" aria-label="LinkedIn">in</a></div>
<p class="note">Messages go straight to my inbox. I reply within 2 working days.</p></div>
</div>
<form class="form" data-endpoint="https://formspree.io/f/xgayrarl" novalidate>
<input type="hidden" name="_subject" value="New message from your portfolio">
<div class="row"><label>First name<input name="first_name" id="first_name" autocomplete="given-name" placeholder="Your first name"></label>
<label>Last name<input name="last_name" id="last_name" autocomplete="family-name" placeholder="Your last name"></label></div>
<label>Email<input type="email" name="email" id="email" autocomplete="email" placeholder="you@company.com" required></label>
<label>Subject<input name="subject" id="subject" placeholder="What is it about?"></label>
<label>Message<textarea name="message" id="message" placeholder="Write your message" required></textarea></label>
<button class="btn btn-light" type="submit">Send message</button>
<p class="form-status" role="status"></p>
</form>
</div></section>'''


def next_card(label, name, href):
    return f'''<section class="next-sec"><div class="wrap">
<a class="next" href="{href}"><div><div class="lbl">Up next</div><div class="nm">{name}</div></div><span class="btn btn-primary">{label} →</span></a>
</div></section>'''


def details(rows):
    out = ['<div class="details">']
    for title, body in rows:
        out.append(f'<details><summary><span>{title}</span><i class="plus" aria-hidden="true"></i></summary><div class="content">{body}</div></details>')
    out.append('</div>')
    return ''.join(out)


def paras(text):
    return ''.join(f'<p>{p}</p>' for p in text.strip().split('\n\n'))


if __name__ == '__main__':
    import sys; sys.path.insert(0, str(ROOT / 'src'))
    for f in sorted((ROOT / 'src/pages').glob('*.py')):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.build()
