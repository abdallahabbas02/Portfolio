"""Visual work galleries. Frame sizes come from Figma 'Visual N · Web 1440' and '· Phone 393'."""
from build import page, next_card


def img(name, alt, web, phone, eager=False, fit='cover', bg=None):
    style = f'--ar:{web[0]}/{web[1]};--arm:{phone[0]}/{phone[1]};object-fit:{fit}' + (f';background:{bg}' if bg else '')
    return f'<img src="/assets/img/visual/{name}" alt="{alt}" width="{web[0]}" height="{web[1]}" style="{style}"{"" if eager else " loading=\"lazy\""}>'


def group(items):
    return '<div class="g-group">' + ''.join(items) + '</div>'


def gallery_page(slug, title, items, nxt, intro=''):
    body = f'''<section class="page-title vw-title"><div class="wrap"><h1>{title}</h1>{intro}</div></section>
<section class="vw-gallery"><div class="wrap gallery">{"".join(items)}</div></section>
{next_card('Next project', nxt[0], nxt[1])}'''
    page(title.replace('&amp;', '&'), f'{title.replace("&amp;", "&")}: visual work by Abdallah Abbas.', 'Visual work', body, f'visual-work/{slug}/index.html')


BANNER = ((1280, 267), (315, 66))


def build():
    noon = [
        img('noon-1.webp', 'Noon logo on yellow', (1280, 717), (315, 315), True, 'contain', '#fbe819'),
        img('noon-2.webp', 'Noon gaming campaign page', (1280, 595), (315, 146)),
        group([img('noon-3.webp', 'PlayStation console bundles banner', *BANNER), img('noon-4.webp', 'PlayStation games banner', *BANNER)]),
        img('noon-5.webp', 'Noon gaming campaign visual', (1280, 993), (315, 244)),
        img('noon-6.webp', 'Samsung and LG TVs campaign', (1280, 609), (315, 150)),
        img('noon-7.webp', 'Umbro new arrival campaign', (1280, 609), (315, 150)),
        img('noon-8.gif', 'Animated Galaxy chocolate banner', (1280, 266), (315, 66)),
        group([img(f'noon-{i}.webp', 'Noon campaign banner', *BANNER) for i in range(9, 18)]),
    ]
    gallery_page('noon', 'Noon', noon, ('Shababco &amp; WE', '/visual-work/shababco'))

    shab = [
        img('shababco-1.webp', 'Shababco and WE billboard', (1280, 717), (315, 315), True),
        img('shababco-2.webp', 'Shababco Volume 6 design', (1280, 1024), (315, 252)),
        img('shababco-3.webp', 'Shababco Volume 6 design', (1280, 675), (315, 166)),
        img('shababco-4.webp', 'Shababco Volume 6 design', (1280, 716), (315, 176)),
        img('shababco-5.webp', 'Shababco Volume 6 design', (1280, 1374), (315, 338)),
    ]
    gallery_page('shababco', 'Shababco &amp; WE', shab, ('El Waksa', '/visual-work/el-waksa'))

    story_text = '''<p>Cairo is burning, and Abzu has one job: find a plate of koshary for his grandma’s birthday. In a post-apocalyptic Egypt where food is scarce, that small wish turns into a fight. With his bird Horus at his side, he battles enemies, discovers powers he never knew he had, and keeps running.</p>
<p>El Waksa (“The Crisis”) is an animated series I created, from the story to the characters.</p>'''
    video = f'''<div class="story">
<video controls playsinline preload="metadata" poster="/assets/img/visual/waksa-1.webp" width="1280" height="720"><source src="/assets/video/el-waksa.mp4" type="video/mp4"></video>
<details class="story-panel"><summary>Read the story<i aria-hidden="true"></i></summary><div class="content">{story_text}</div></details></div>'''
    waksa = [video,
             img('waksa-1.webp', 'El Waksa key art', (1280, 717), (315, 315)),
             img('waksa-2.webp', 'El Waksa scene', (1280, 906), (315, 223)),
             img('waksa-3.webp', 'El Waksa scene', (1280, 906), (315, 223)),
             '<div class="pair">' + img('waksa-4.webp', 'El Waksa character art', (628, 628), (315, 315)) + img('waksa-5.webp', 'El Waksa character art', (628, 628), (315, 315)) + '</div>']
    first, second = story_text.split('\n')
    phone_story = f'<div class="body collapsible phone-story">{first}<div class="more-body">{second}</div><button class="more-btn" type="button" aria-expanded="false">Read more<i aria-hidden="true"></i></button></div>'
    gallery_page('el-waksa', 'El Waksa', waksa, ('Noon', '/visual-work/noon'), phone_story)
