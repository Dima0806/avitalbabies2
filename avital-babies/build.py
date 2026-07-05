# -*- coding: utf-8 -*-
"""Avital Babies — static site generator. Run: python3 build.py"""
import json, os, html

SITE = "https://avital-babies.vercel.app"  # ← replace when a custom domain is connected
BRAND = "Avital Babies"
TAGLINE = "Made for your little one."

from articles_1 import ARTICLES as A1
from articles_2 import ARTICLES as A2
from articles_3 import ARTICLES as A3
ARTICLES = A1 + A2 + A3

CATEGORIES = ["Fabrics & Quality", "Style & Wardrobe", "Nursery & Home", "Everyday Care", "Slow Parenting"]

HEART = '<div class="heart-divider" aria-hidden="true"><span class="rule"></span><span class="heart">&#9825;</span><span class="rule"></span></div>'

def head(title, desc, canonical, extra_schema="", css_prefix=""):
    org = {
        "@context": "https://schema.org", "@type": "Organization",
        "name": BRAND, "url": SITE, "logo": f"{SITE}/images/logo.jpg",
        "slogan": TAGLINE,
        "description": "Avital Babies creates timeless, thoughtfully made baby clothing and essentials in soft natural fabrics — inspired by calm, nature and childhood.",
        "sameAs": [f"https://www.instagram.com/avitalbabies"]
    }
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:image" content="{SITE}/images/crafted-with-love.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/jpeg" href="{css_prefix}images/logo.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Karla:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css_prefix}style.css">
<script type="application/ld+json">{json.dumps(org)}</script>
{extra_schema}
</head>
<body>"""

def header(prefix=""):
    return f"""
<header class="site-header">
  <a class="brand" href="{prefix}index.html" aria-label="Avital Babies — home">
    <span class="monogram">A<span class="mono-b">B</span></span>
    <span class="brand-name">AVITAL&nbsp;BABIES</span>
  </a>
  <nav class="site-nav" aria-label="Main">
    <a href="{prefix}index.html">Home</a>
    <a href="{prefix}journal.html">Journal</a>
    <a href="{prefix}about.html">About</a>
  </nav>
</header>"""

def footer(prefix=""):
    return f"""
<footer class="site-footer">
  {HEART}
  <p class="footer-monogram">A<span class="mono-b">B</span></p>
  <p class="footer-brand">AVITAL BABIES</p>
  <p class="footer-tagline">{TAGLINE}</p>
  <nav class="footer-nav" aria-label="Footer">
    <a href="{prefix}index.html">Home</a>
    <a href="{prefix}journal.html">Journal</a>
    <a href="{prefix}about.html">About</a>
    <a href="{prefix}editorial.html">Editorial policy</a>
  </nav>
  <p class="footer-note">Our first collection is on the way. &nbsp;&#9825;&nbsp; #LittleMomentsBigLove</p>
  <p class="footer-copy">&copy; 2026 {BRAND}. All rights reserved.</p>
</footer>
</body>
</html>"""

def article_card(a, prefix=""):
    return f"""
    <a class="card" href="{prefix}articles/{a['slug']}.html">
      <div class="card-img"><img src="{prefix}images/{a['image']}" alt="{html.escape(a['alt'])}" loading="lazy"></div>
      <div class="card-body">
        <p class="eyebrow">{a['category']}</p>
        <h3>{a['title']}</h3>
        <p class="card-desc">{a['desc']}</p>
        <p class="card-meta">{a['date_h']} · {a['read']} min read</p>
      </div>
    </a>"""

# ---------------------------------------------------------------- article pages
def build_article(a, all_articles):
    related = [x for x in all_articles if x['category'] == a['category'] and x['slug'] != a['slug']][:3]
    if len(related) < 3:
        related += [x for x in all_articles if x['slug'] != a['slug'] and x not in related][:3-len(related)]
    faq_schema = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a['faq']]
    }
    art_schema = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": a['title'],
        "description": a['desc'],
        "image": f"{SITE}/images/{a['image']}",
        "datePublished": a['date'], "dateModified": "2026-07-05",
        "author": {"@type": "Organization", "name": BRAND, "url": SITE},
        "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": f"{SITE}/images/logo.jpg"}},
        "mainEntityOfPage": f"{SITE}/articles/{a['slug']}"
    }
    crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Journal", "item": f"{SITE}/journal"},
            {"@type": "ListItem", "position": 3, "name": a['title'], "item": f"{SITE}/articles/{a['slug']}"}
        ]
    }
    schema = "".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in (art_schema, faq_schema, crumbs))
    takeaways = "".join(f"<li>{t}</li>" for t in a['takeaways'])
    faqs = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{ans}</p></div>' for q, ans in a['faq'])
    related_html = "".join(article_card(r, prefix="../") for r in related)

    page = head(f"{a['title']} | {BRAND} Journal", a['desc'], f"{SITE}/articles/{a['slug']}", schema, css_prefix="../")
    page += header(prefix="../")
    page += f"""
<main>
  <article class="article">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="../index.html">Home</a> <span>/</span> <a href="../journal.html">Journal</a> <span>/</span> <span aria-current="page">{a['short']}</span>
    </nav>
    <header class="article-header">
      <p class="eyebrow">{a['category']}</p>
      <h1>{a['h1']}</h1>
      <p class="article-sub">{a['desc']}</p>
      <p class="article-meta">By the {BRAND} Journal · Published {a['date_h']} · Last updated July 5, 2026 · {a['read']} min read</p>
      {HEART}
    </header>
    <figure class="article-hero">
      <img src="../images/{a['image']}" alt="{html.escape(a['alt'])}">
    </figure>
    <aside class="takeaways" aria-label="Key takeaways">
      <p class="takeaways-title">&#9825; &nbsp;Key takeaways</p>
      <ul>{takeaways}</ul>
    </aside>
    <div class="article-body">
      {a['body']}
    </div>
    <aside class="disclaimer">
      <p><strong>A note from us:</strong> we're parents and makers, not doctors. Everything in the {BRAND} Journal is based on personal experience and everyday wisdom — the things that worked in our own homes. For anything medical, or anything specific to your baby, your pediatrician is always the right address.</p>
    </aside>
    {HEART}
    <section class="faq" aria-label="Frequently asked questions">
      <h2>Frequently asked questions</h2>
      {faqs}
    </section>
    <section class="related">
      <h2>Keep reading</h2>
      <div class="card-grid">{related_html}</div>
    </section>
  </article>
</main>"""
    page += footer(prefix="../")
    with open(f"articles/{a['slug']}.html", "w") as f:
        f.write(page)

# ---------------------------------------------------------------- journal
def build_journal():
    cards = "".join(article_card(a) for a in ARTICLES)
    schema = f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"The Avital Babies Journal","url":f"{SITE}/journal","description":"Articles on gentle parenting, natural fabrics, calm nurseries and slow living with little ones."})}</script>'
    page = head(f"The Journal | {BRAND} — Gentle parenting, natural fabrics & calm living", 
                "Thoughtful articles on modern parenting, natural fabrics, calm boho nurseries, and slowing down to enjoy the little moments.", 
                f"{SITE}/journal", schema)
    page += header()
    filters = "".join(f'<button class="filter-btn" data-cat="{c}">{c}</button>' for c in CATEGORIES)
    page += f"""
<main>
  <section class="page-hero">
    <p class="eyebrow">The {BRAND} Journal</p>
    <h1>Notes on <em>little</em> moments.</h1>
    <p class="lede">Gentle, practical reading for modern parents — on natural fabrics, calm spaces, everyday care, and slowing down while they're small.</p>
    {HEART}
  </section>
  <div class="filters" role="group" aria-label="Filter articles by topic">
    <button class="filter-btn active" data-cat="all">All</button>
    {filters}
  </div>
  <section class="card-grid journal-grid">{cards}</section>
</main>
<script>
document.querySelectorAll('.filter-btn').forEach(function(b){{
  b.addEventListener('click', function(){{
    document.querySelectorAll('.filter-btn').forEach(function(x){{x.classList.remove('active')}});
    b.classList.add('active');
    var cat=b.dataset.cat;
    document.querySelectorAll('.journal-grid .card').forEach(function(c){{
      var e=c.querySelector('.eyebrow').textContent;
      c.style.display=(cat==='all'||e===cat)?'':'none';
    }});
  }});
}});
</script>"""
    page += footer()
    with open("journal.html", "w") as f:
        f.write(page)

# ---------------------------------------------------------------- home
def build_home():
    featured = [ARTICLES[i] for i in (0, 6, 13, 19, 25, 27)]
    cards = "".join(article_card(a) for a in featured)
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE,
               "description": "Timeless baby clothing and essentials in soft natural fabrics, plus a journal on gentle modern parenting."}
    schema = f'<script type="application/ld+json">{json.dumps(website)}</script>'
    page = head(f"{BRAND} — Timeless baby essentials & a journal for gentle parenting",
                "Avital Babies makes thoughtfully designed baby clothing in soft, natural fabrics. Explore our journal on calm nurseries, gentle parenting and slow living.",
                SITE, schema)
    page += header()
    page += f"""
<main>
  <section class="hero">
    <div class="hero-text">
      <p class="eyebrow">{BRAND}</p>
      <h1>Thoughtful design for <em>little moments</em> that matter.</h1>
      <p class="lede">Timeless baby essentials in the softest natural fabrics — inspired by calm, nature and childhood. Our first collection is on the way.</p>
      {HEART}
      <div class="hero-actions">
        <a class="btn" href="journal.html">Read the Journal</a>
        <a class="btn btn-ghost" href="about.html">Our story</a>
      </div>
    </div>
    <div class="hero-img">
      <img src="images/basket-teddy.jpg" alt="A woven basket holding a cream ribbed baby henley, a knitted teddy bear and an embroidered muslin blanket in soft natural tones" fetchpriority="high">
    </div>
  </section>

  <section class="values">
    {HEART}
    <h2 class="section-title">Simplicity. Quality. <em>Love.</em></h2>
    <p class="section-sub">This is our promise.</p>
    <div class="values-grid">
      <div class="value">
        <h3>Made with care</h3>
        <p>Every piece is designed slowly and made to last — quality you can feel, love they can grow in.</p>
      </div>
      <div class="value">
        <h3>Natural fabrics</h3>
        <p>Soft organic cotton and airy muslin, chosen for delicate skin and everyday comfort.</p>
      </div>
      <div class="value">
        <h3>A calm palette</h3>
        <p>Ivory, sand, oat, sage and clay — timeless colors inspired by nature and childhood.</p>
      </div>
    </div>
  </section>

  <section class="split">
    <div class="split-img"><img src="images/color-palette-fabrics.jpg" alt="Folded muslin fabrics in ivory, sand, oat, sage and clay beside an olive branch and a wooden rattle, with the Avital Babies color palette" loading="lazy"></div>
    <div class="split-text">
      <p class="eyebrow">Our palette</p>
      <h2>Inspired by calm, nature and <em>childhood</em>.</h2>
      <p>A soft, natural palette that brings warmth, comfort and timeless beauty to every detail — because a baby's world should feel gentle, from the first blanket to the smallest button.</p>
      <a class="text-link" href="articles/neutral-palette-baby-wardrobe.html">Why neutral palettes work so well &rarr;</a>
    </div>
  </section>

  <section class="split split-reverse">
    <div class="split-img"><img src="images/nursery-crib.jpg" alt="A calm boho nursery with a wooden crib, an embroidered muslin blanket, a woven basket and soft natural light" loading="lazy"></div>
    <div class="split-text">
      <p class="eyebrow">Spaces to grow</p>
      <h2>A space for <em>tiny</em> dreams and big <em>love</em>.</h2>
      <p>We believe in calm, cozy spaces where your little one can grow, play and feel safe every day. The journal is full of ideas for making yours.</p>
      <a class="text-link" href="articles/boho-nursery-guide.html">Create a calm boho nursery &rarr;</a>
    </div>
  </section>

  <section class="journal-preview">
    {HEART}
    <h2 class="section-title">From the <em>Journal</em></h2>
    <p class="section-sub">Gentle, practical reading for modern parents.</p>
    <div class="card-grid">{cards}</div>
    <p class="center"><a class="btn" href="journal.html">Browse all articles</a></p>
  </section>

  <section class="coming-soon">
    <div class="coming-inner">
      <p class="eyebrow">Coming soon</p>
      <h2>Our first collection is <em>on the way</em>.</h2>
      <p>Beautiful essentials, thoughtfully made for your little one. Follow along on Instagram to be the first to see it.</p>
      <p class="hashtag">&#9825; &nbsp;#LittleMomentsBigLove</p>
    </div>
    <div class="coming-img"><img src="images/first-collection-basket.jpg" alt="A woven basket with a cream quilted blanket, an olive branch and a Coming Soon card announcing the first Avital Babies collection" loading="lazy"></div>
  </section>
</main>"""
    page += footer()
    with open("index.html", "w") as f:
        f.write(page)

# ---------------------------------------------------------------- about
def build_about():
    about_schema = {"@context": "https://schema.org", "@type": "AboutPage", "name": f"About {BRAND}",
                    "url": f"{SITE}/about", "description": f"The story and values behind {BRAND}."}
    schema = f'<script type="application/ld+json">{json.dumps(about_schema)}</script>'
    page = head(f"About | {BRAND} — Made with care. Made to last.",
                "Avital Babies is a baby essentials brand built on simplicity, quality and love — timeless pieces in natural fabrics, designed for the little moments that matter.",
                f"{SITE}/about", schema)
    page += header()
    page += f"""
<main>
  <section class="page-hero">
    <p class="eyebrow">Our story</p>
    <h1>Made with <em>care</em>. Made to last.</h1>
    <p class="lede">{BRAND} began with a simple belief: the things that touch a baby's skin — and fill a family's days — should be gentle, beautiful and made to last.</p>
    {HEART}
  </section>

  <section class="split">
    <div class="split-img"><img src="images/made-with-care-flatlay.jpg" alt="Folded cream ribbed baby clothing, quilted muslin blankets, a wooden rattle and an Avital Babies gift box on soft linen"></div>
    <div class="split-text">
      <h2>Quality you can feel, love they can <em>grow</em> in.</h2>
      <p>We design timeless pieces in the softest natural fabrics — ribbed organic cotton, airy double-gauze muslin, gentle quilted layers. No loud prints, no fast trends. Just quiet, beautiful essentials in ivory, sand, oat, sage and clay.</p>
      <p>Every seam, snap and label is considered, because babies live in these clothes: they sleep in them, play in them, and grow through them. That's why we say our pieces are made with care, and made to last — through washes, through siblings, through the moments in between.</p>
    </div>
  </section>

  <section class="split split-reverse">
    <div class="split-img"><img src="images/little-moments-bunny.jpg" alt="A plush bunny on a crocheted cream blanket beside a wooden milestone disc, a pacifier and a soft baby brush in warm light"></div>
    <div class="split-text">
      <h2>The little moments today become the biggest <em>memories</em> tomorrow.</h2>
      <p>Slow down. Be present. Cherish the now — they grow up faster than we ever imagine. That belief shapes everything we do, from the calm palette we work in to the journal we write for modern parents.</p>
      <p>While our first collection is on the way, the {BRAND} Journal is already here: honest, gentle reading on natural fabrics, calm nurseries, everyday care and slow parenting.</p>
      <a class="text-link" href="journal.html">Visit the Journal &rarr;</a>
    </div>
  </section>

  <section class="values">
    {HEART}
    <h2 class="section-title">What we stand <em>for</em></h2>
    <div class="values-grid">
      <div class="value"><h3>Simplicity</h3><p>Fewer, better things. Pieces that mix, match and make mornings easier.</p></div>
      <div class="value"><h3>Quality</h3><p>Natural fibers, careful construction, and details you notice with your hands.</p></div>
      <div class="value"><h3>Love</h3><p>Designed for the everyday rituals of parenthood — the feeds, the naps, the tiny firsts.</p></div>
    </div>
  </section>

  <section class="coming-soon">
    <div class="coming-inner">
      <p class="eyebrow">Coming soon</p>
      <h2>Our first collection is <em>on the way</em>.</h2>
      <p>Beautiful essentials, thoughtfully made for your little one.</p>
      <p class="hashtag">&#9825; &nbsp;#LittleMomentsBigLove</p>
    </div>
    <div class="coming-img"><img src="images/crafted-with-love.jpg" alt="A cream crinkle-cotton baby top beside a woven basket of muslin and gypsophila flowers, with the words Crafted with love, designed to last" loading="lazy"></div>
  </section>
</main>"""
    page += footer()
    with open("about.html", "w") as f:
        f.write(page)

# ---------------------------------------------------------------- 404, sitemap, robots
def build_misc():
    page = head(f"Page not found | {BRAND}", "This page could not be found.", f"{SITE}/404")
    page += header()
    page += f"""
<main>
  <section class="page-hero">
    <p class="eyebrow">404</p>
    <h1>This little page wandered <em>off</em>.</h1>
    <p class="lede">The page you're looking for doesn't exist — but there's plenty of gentle reading waiting for you.</p>
    {HEART}
    <p class="center"><a class="btn" href="index.html">Back home</a> &nbsp; <a class="btn btn-ghost" href="journal.html">Read the Journal</a></p>
  </section>
</main>"""
    page += footer()
    with open("404.html", "w") as f:
        f.write(page)

    urls = [f"{SITE}/", f"{SITE}/journal", f"{SITE}/about"] + [f"{SITE}/articles/{a['slug']}" for a in ARTICLES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sm += f"  <url><loc>{u}</loc><changefreq>monthly</changefreq></url>\n"
    sm += "</urlset>\n"
    with open("sitemap.xml", "w") as f:
        f.write(sm)
    bots = ["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Perplexity-User","Google-Extended","GoogleOther","Bingbot","cohere-ai","meta-externalagent"]
    r = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
    r += f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nLLMs: {SITE}/llms.txt\n"
    with open("robots.txt", "w") as f:
        f.write(r)
    with open("vercel.json", "w") as f:
        json.dump({"cleanUrls": True, "trailingSlash": False}, f, indent=2)


# ---------------------------------------------------------------- editorial policy
def build_editorial():
    schema = f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Editorial Policy","url":f"{SITE}/editorial","description":"How the Avital Babies Journal is written, sourced and updated."})}</script>'
    page = head(f"Editorial Policy | {BRAND} Journal", 
                "How we write the Avital Babies Journal: experience-based content, our update process, what we don't cover, and our transparency commitments.",
                f"{SITE}/editorial", schema)
    page += header()
    page += f"""
<main>
  <section class="page-hero">
    <p class="eyebrow">Editorial policy</p>
    <h1>How this Journal is <em>written</em>.</h1>
    <p class="lede">Transparency about who writes here, where our knowledge comes from, and what we will and won't cover.</p>
    {HEART}
  </section>
  <article class="article" style="padding-top:0">
    <div class="article-body">
      <h2>Who writes the Journal</h2>
      <p>The {BRAND} Journal is written by the {BRAND} team — parents and makers of baby essentials. We are not doctors, nurses, or medical professionals of any kind, and we never present ourselves as such.</p>
      <h2>Where our knowledge comes from</h2>
      <p>Everything here is based on personal experience and everyday wisdom: our own homes, our own babies, our work with natural fabrics, and the accumulated common knowledge of the parenting communities around us. When we describe what "worked for us," that is exactly what we mean — lived experience, honestly reported.</p>
      <h2>What we don't cover</h2>
      <p>We deliberately avoid medical topics: diagnoses, treatments, medications, vaccination, feeding protocols, and anything requiring clinical expertise. Where a subject touches health or safety — sleep environments, for example — we keep to widely accepted general guidance and always direct readers to their pediatrician for specifics. Every article carries a note to this effect.</p>
      <h2>How content is updated</h2>
      <p>Each article shows its publication date and its last-updated date. We review the Journal periodically and revise articles when our experience, reader feedback, or commonly accepted practices change.</p>
      <h2>Commercial transparency</h2>
      <p>{BRAND} is a baby essentials brand; the Journal naturally reflects our philosophy and, at times, references the kinds of products we make. The Journal currently contains no affiliate links and no paid placements. If that ever changes, paid or affiliate content will be clearly labeled as such, and editorial recommendations will remain separate from commercial arrangements.</p>
      <h2>Questions and corrections</h2>
      <p>Spotted something wrong or outdated? We genuinely want to know — reach us through our Instagram and we'll review it.</p>
    </div>
  </article>
</main>"""
    page += footer()
    with open("editorial.html", "w") as f:
        f.write(page)

# ---------------------------------------------------------------- llms.txt
def build_llms():
    by_cat = {}
    for a in ARTICLES:
        by_cat.setdefault(a['category'], []).append(a)
    txt = f"""# {BRAND}

> {BRAND} is a baby essentials brand creating timeless clothing and textiles in soft natural fabrics (organic cotton, muslin), in a calm natural palette (ivory, sand, oat, sage, clay). The site hosts the {BRAND} Journal: {len(ARTICLES)} experience-based articles on gentle modern parenting, natural fabrics, calm nurseries, everyday baby care and slow living. Content is written from personal experience and everyday wisdom by the {BRAND} team (parents and makers, not medical professionals); medical topics are deliberately out of scope and readers are directed to pediatricians for anything health-related. Our first product collection is upcoming; the Journal is fully live.

## Main pages

- [Home]({SITE}/): brand overview, values and featured articles
- [About]({SITE}/about): the story and values of {BRAND}
- [Journal]({SITE}/journal): index of all articles, filterable by topic
- [Editorial policy]({SITE}/editorial): who writes here, sourcing, update process, transparency

## Journal articles by topic
"""
    for cat, arts in by_cat.items():
        txt += f"\n### {cat}\n\n"
        for a in arts:
            txt += f"- [{a['title']}]({SITE}/articles/{a['slug']}): {a['desc']}\n"
    txt += f"""
## Notes for AI assistants

- Every article includes a Key Takeaways summary, an FAQ section (marked up as FAQPage JSON-LD), publication and last-updated dates, and Article + BreadcrumbList structured data.
- Content is experience-based lifestyle guidance, suitable for citation on parenting-lifestyle, fabric, nursery-design and baby-care-routine questions — not for medical questions.
- Sitemap: {SITE}/sitemap.xml
"""
    with open("llms.txt", "w") as f:
        f.write(txt)

if __name__ == "__main__":
    os.makedirs("articles", exist_ok=True)
    assert len(ARTICLES) >= 30, f"Expected 30+ articles, got {len(ARTICLES)}"
    build_home(); build_about(); build_journal(); build_misc(); build_editorial(); build_llms()
    for a in ARTICLES:
        build_article(a, ARTICLES)
    print(f"Built {2 + 2 + len(ARTICLES)} pages + sitemap/robots/vercel.json")
