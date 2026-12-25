from build import page, next_card
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent


def img(name, alt, eager=False):
    p = ROOT / 'assets/img/visual' / name
    w, h = Image.open(p).size
    return f'<img src="/assets/img/visual/{name}" alt="{alt}" width="{w}" height="{h}"{"" if eager else " loading=\"lazy\""}>'


def gallery_page(slug, title, intro, items, nxt):
    body = f'''<section class="page-title"><div class="wrap"><h1>{title}</h1>{f"<p>{intro}</p>" if intro else ""}</div></section>
<section class="section" style="padding-top:32px;padding-bottom:0"><div class="wrap gallery">{"".join(items)}</div></section>
{next_card('Next project', nxt[0], nxt[1])}'''
    page(title, f'{title}: visual work by Abdallah Abbas.', 'Visual work', body, f'visual-work/{slug}/index.html')


def build():
    noon = [img('noon-1.webp', 'Noon logo on yellow', True)] + [img(f'noon-{i}.webp', 'Noon campaign design') for i in range(2, 8)] \
        + ['<img src="/assets/img/visual/noon-8.gif" alt="Animated Noon campaign banner" loading="lazy" width="1280" height="266">'] \
        + [img(f'noon-{i}.webp', 'Noon campaign banner') for i in range(9, 18)]
    gallery_page('noon', 'Noon', 'E-commerce campaigns and advertisements, designed for Noon’s website and app.', noon, ('Shababco &amp; WE', '/visual-work/shababco'))

    shab = [img('shababco-1.webp', 'Shababco and WE billboard', True)] + [img(f'shababco-{i}.webp', 'Shababco Volume 6 design') for i in range(2, 6)]
    gallery_page('shababco', 'Shababco &amp; WE', 'Social media and event designs for Shababco Volume 6, sponsored by WE, at Walk of Cairo.', shab, ('El Waksa', '/visual-work/el-waksa'))

    story = '''<div class="story">
<video controls playsinline preload="metadata" poster="/assets/img/visual/waksa-1.webp" width="1280" height="720"><source src="/assets/video/el-waksa.mp4" type="video/mp4"></video>
<details><summary>Read the story</summary><div class="content">
<p>Cairo is burning, and Abzu has one job: find a plate of koshary for his grandma’s birthday. In a post-apocalyptic Egypt where food is scarce, that small wish turns into a fight. With his bird Horus at his side, he battles enemies, discovers powers he never knew he had, and keeps running.</p>
<p>El Waksa (“The Crisis”) is an animated series I created, from the story to the characters.</p></div></details></div>'''
    waksa = [story, img('waksa-1.webp', 'El Waksa key art'), img('waksa-2.webp', 'El Waksa scene'), img('waksa-3.webp', 'El Waksa scene'),
             '<div class="pair">' + img('waksa-4.webp', 'El Waksa character art') + img('waksa-5.webp', 'El Waksa character art') + '</div>']
    gallery_page('el-waksa', 'El Waksa', 'An animated story series of my own creation.', waksa, ('Noon', '/visual-work/noon'))
