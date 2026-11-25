"""New site structure: procedure pages, hubs, home, about, contact, FAQ."""
import importlib.util, os, re, html as _h
from lib import *
import lib
from data import ARTICLES

HERE = os.path.dirname(os.path.abspath(__file__))
def _load(f):
    sp = importlib.util.spec_from_file_location(f, os.path.join(HERE, f + '.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.PAGES
PROCS = _load('procs_weight') + _load('procs_body') + _load('procs_skin') + _load('procs_hair')
PM = {d['slug']: d for d in PROCS}
GMAP = {g[0]: g for g in GROUPS}
NAMES = {s: n for g in GROUPS for s, n in g[3]}
LIVE_ARTICLES = [a for a in ARTICLES if a[0] in ('burn-first-aid', 'glp1-hair-skin', 'sunscreen-black-skin')]
ART_THUMB = {'burn-first-aid': 'cool-water', 'glp1-hair-skin': 'hair-strand', 'sunscreen-black-skin': 'sunscreen-arm'}

def L(d): return d['name']
def btns(extra=''):
    return (f'<div class="btn-row"><a class="btn btn--solid" href="contact.html#in-person">Book in person</a>'
            f'<a class="btn" href="{virtual_href()}" target="_blank" rel="noopener">Book virtually</a>{extra}</div>')

def ptile(href, n, title, text, photo, slug_page='', cls=''):
    MANIFEST.append((photo.lstrip('+'), slug_page, title, photo.startswith('+')))
    return (f'<a class="tile reveal {cls}" href="{href}"><img src="images/ph/{photo}.jpg" alt="" width="800" height="1000" loading="lazy" decoding="async">'
            f'<span class="n">{n}</span><span class="go">↗</span><div class="in"><h3>{title}</h3><p>{text}</p></div></a>')

def checks(items, no=False):
    return f'<ul class="checks{" no" if no else ""}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

def tl(steps):
    return '<div class="timeline">' + ''.join(f'<div class="step reveal"><span class="when">{w}</span><h3>{t}</h3><p>{x}</p></div>' for w, t, x in steps) + '</div>'

def cards(items, numbered=True):
    return '<div class="grid g3 mt2">' + ''.join(
        f'<div class="card reveal d{i%3}">' + (f'<span class="num">{i+1:02d}</span>' if numbered else '') + f'<h3>{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate(items)) + '</div>'

def sec_head(eyebrow, h, lead=''):
    return f'<div class="reveal maxch"><span class="eyebrow">{eyebrow}</span><h2>{h}</h2>{"<p class=lead>"+lead+"</p>" if lead else ""}</div>'

# ------------------------------------------------------------------ procedure page
def proc_page(d):
    s = d['slug']; gk, gn, gu, _ = GMAP[d['group']]
    LB = dict(before='Before the procedure', during='The procedure', after='After the procedure', aftercare='Aftercare', keep='Keeping your results', risks='Risks, said plainly')
    LB.update(d.get('labels') or {})
    gnp = _h.unescape(gn)
    crumbs = [(gnp, gu), (d['name'], None)]
    cr = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span><a href="{gu}">{gn}</a></span><span aria-current="page">{d["name"]}</span></nav>')
    hero = (f'<section class="page-hero"><div class="container page-hero-grid"><div>{cr}<span class="eyebrow reveal">{d["aka"]}</span><h1 class="reveal d1">{d["h1"]}</h1>'
            f'<p class="lead reveal d2">{d["lead"]}</p><div class="reveal d3">{btns()}</div></div>'
            f'{ph(d["hero"][0], d["hero"][1], "r34", "arch reveal d2", True, page=s)}</div></section>')
    glance = '<div class="glance reveal">' + ''.join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in d['glance']) + '</div>'
    quick = (f'<section class="section sec-tight"><div class="container quick-grid"><div class="quick-box reveal"><span class="eyebrow">In a hurry?</span><h3>The short version</h3>{checks(d["quick"])}'
             f'<a class="link-arrow" href="#before">Read the full detail</a></div>{glance}</div></section>')
    jump_items = [('overview', 'Overview'), ('before', LB['before']), ('during', LB['during']), ('after', LB['after']), ('aftercare', LB['aftercare']), ('keep', LB['keep']), ('risks', 'Risks'), ('faq', 'Questions')]
    jump = '<nav class="jump" aria-label="On this page"><div class="container">' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in jump_items) + '</div></nav>'
    voice = (f'<section class="section" id="overview"><div class="container voice-grid"><div class="reveal"><span class="eyebrow">From Dr. Wanjiru</span><blockquote class="voice-q">{d["voice"]}</blockquote>'
             f'<p class="sign"><span class="brand-mark">{MARK}</span><span>Dr. Wanjiru MD<small>Plastic, reconstructive &amp; aesthetic surgeon</small></span></p></div>'
             f'<div class="reveal d1 fit"><div><h3>This may suit you if</h3>{checks(d["for_you"])}</div><div><h3>Let’s wait or think again if</h3>{checks(d["wait_if"], True)}</div></div></div></section>')
    how = f'<section class="section section--alt"><div class="container">{sec_head("How it works", "What to understand before you decide")}{cards(d["how"])}</div></section>'
    shots = ''.join(f'<figure class="shot reveal d{i%3}">{ph(p[0], p[2], "r11", page=s, note=p[1])}<figcaption><b>What you are looking at</b>{p[1]}</figcaption></figure>' for i, p in enumerate(d['photos']))
    photos = f'<section class="section"><div class="container">{sec_head("In pictures", "Seeing what actually happens")}<div class="shots n{len(d["photos"])} mt2">{shots}</div></div></section>'
    cmp_ = ''
    if d.get('compare'):
        c = d['compare']
        cmp_ = f'<section class="section section--alt"><div class="container">{sec_head("At a glance", c["title"])}<div class="mt2">{table(c["head"], c["rows"])}</div></div></section>'
    before = f'<section class="section" id="before"><div class="container">{sec_head("01", LB["before"])}{tl(d["before"])}</div></section>'
    during = (f'<section class="section section--dark" id="during"><div class="container split top"><div class="reveal"><span class="eyebrow">02</span><h2>{LB["during"]}</h2></div>'
              f'<div class="reveal d1 prose-dark">{"".join(f"<p>{p}</p>" for p in d["during"])}</div></div></section>')
    after = f'<section class="section" id="after"><div class="container">{sec_head("03", LB["after"])}{tl(d["after"])}</div></section>'
    aftercare = (f'<section class="section section--alt" id="aftercare"><div class="container">{sec_head("04", LB["aftercare"], "Keep this page open on your phone. These are the things I would tell you at the bedside.")}'
                 f'<div class="grid g2 mt2">' + ''.join(f'<div class="care reveal d{i%2}"><span class="tick">✓</span><div><h3>{t}</h3><p>{x}</p></div></div>' for i, (t, x) in enumerate(d['aftercare'])) + '</div></div></section>')
    keep = f'<section class="section" id="keep"><div class="container">{sec_head("05", LB["keep"], "Results are a habit as much as a procedure. This is how you hold on to them.")}{cards(d["keep"])}</div></section>'
    extra = ''.join(f'<section class="section"><div class="container narrow-x"><div class="reveal prose"><h2>{h}</h2>{b}</div></div></section>' for h, b in d.get('extra') or [])
    risks = (f'<section class="section section--alt" id="risks"><div class="container narrow-x"><div class="reveal"><span class="eyebrow">Be informed</span><h2>{LB["risks"]}</h2>'
             f'<ul class="checks no">' + ''.join(f'<li>{r}</li>' for r in d['risks']) + '</ul></div></div></section>')
    fq = f'<section class="section" id="faq"><div class="container narrow-x">{sec_head("Questions", "Things people ask me")}<div class="mt2">{faq(d["faq"])}</div></div></section>'
    rel = [r for r in d['related']]
    rl = []
    for r in rel:
        if r in PM: rl.append((f'{r}.html', PM[r]['name'], PM[r]['aka']))
        else:
            a = [x for x in ARTICLES if x[0] == r]
            if a: rl.append((f'{r}.html', a[0][1], a[0][2]))
    related_ = related(rl, 'Keep reading') if rl else ''
    disc = '<section class="section sec-tight"><div class="container"><p class="disclaimer">This page is educational and is not a substitute for a consultation. Your plan, timelines and risks are personal and are agreed with you in writing. Individual results vary. Images are illustrative.</p></div></section>'
    body = hero + quick + jump + voice + how + photos + cmp_ + before + during + after + aftercare + keep + extra + risks + fq + consult_cards() + related_ + disc
    return page(f'{s}.html', d['seo_title'], d['seo_desc'], body, crumbs, 'MedicalWebPage', '0.8')

# ------------------------------------------------------------------ hubs
HUBS = {
 'weight-loss': dict(
  seo_title='Weight Loss in Nairobi: GLP-1 Pens, Medical & Surgical | Dr. Wanjiru MD',
  seo_desc='Mounjaro, Ozempic and other GLP-1 weight-loss pens, medical programmes and weight-loss surgery in Nairobi, with aftercare and body contouring after weight loss.',
  eyebrow='Weight loss, surgical and non-surgical', h1='Lose weight safely, and look after what <em>happens next.</em>',
  lead='I am a plastic surgeon, so I see both ends of weight loss: how people lose it, and what it does to skin, breasts, hair and face afterwards. This is the whole path in one place, from the first assessment to keeping the result.',
  hero=('glp1-pen-notebook', 'Weekly injection pen, notebook and tape measure'),
  intro=['Pens like Mounjaro and Ozempic have changed weight loss, and they have also created a lot of confusion and a lot of risky buying. Whether you choose a medicine, a supervised programme or surgery, the same four things apply: assess first, lose weight in a way your body can cope with, protect muscle, hair and skin on the way down, and plan for the reshaping and maintenance afterwards.'],
  steps=[('Assess', 'Your history, bloods, medicines, goals and what you have already tried.', 'medical-weight-loss'), ('Lose', 'A GLP-1 pen, a supervised programme, or surgery. Often a combination.', 'glp1-mounjaro-ozempic'),
         ('Protect', 'Protein, strength work, hair and skin care, and aftercare if you had surgery.', 'post-surgery-aftercare'), ('Reshape &amp; keep', 'Deal with loose skin and volume loss, then hold the result for years.', 'after-weight-loss')],
  faqs=[('Is it safe to buy Mounjaro or Ozempic on my own?', 'I would not. These are prescription medicines that need a check of your history first, and counterfeit pens are a real problem. Buy only through a licensed pharmacy on a prescription, and tell me what you are already using.'),
        ('Which is better, a pen or surgery?', 'Neither is better for everyone. It depends on how much weight, your health, your history, and what you want long term. We go through both honestly at consultation.'),
        ('I have lost a lot of weight and my skin is loose. Is that fixable?', 'Usually yes, in stages. Some of it improves with strength training and skin treatments, and some needs surgery such as a tummy tuck or arm lift once your weight has been stable for a while.')]),
 'breast-body': dict(
  seo_title='Breast & Body Surgery Nairobi: Augmentation, Reduction, Tummy Tuck | Dr. Wanjiru MD',
  seo_desc='Breast augmentation, breast reduction, breast lift, tummy tuck, liposuction, mommy makeover and arm lift in Nairobi with a plastic surgeon who plans for darker skin.',
  eyebrow='Breast and body surgery', h1='Surgery planned around your body, your skin and your <em>scars.</em>',
  lead='Every procedure here has its own page with what to do before, what the procedure involves, what recovery looks like, and how to look after it. Read the one that interests you, or start with a consultation.',
  hero=('marking-pen', 'Surgical marking pen and tape measure'),
  intro=['I plan scars carefully because Black skin can heal thick or dark if it is not looked after. We talk about that on day one, not after the operation. If you have lost weight, had children, or are unhappy with a part of your body, start with the page that matches how you feel and then book a consultation.'],
  steps=[], faqs=[('Can I have more than one procedure at once?', 'Sometimes. Combining procedures saves recovery time but adds risk, and some combinations are not safe together. I will tell you what I would and would not do in one sitting.'),
                  ('Do I need to be at a certain weight?', 'For body contouring, a stable weight matters. For a tummy tuck especially, I want you at or close to a weight you can keep.')]),
 'face-skin': dict(
  seo_title='Botox, Fillers, Chemical Peels & Skin Treatments Nairobi | Dr. Wanjiru MD',
  seo_desc='Botox, dermal fillers, chemical peels, microneedling, PRP and treatment for dark marks and melasma in Nairobi, chosen and dosed for Black and melanin-rich skin.',
  eyebrow='Face and skin', h1='Skin treatments that respect how <em>your</em> skin behaves.',
  lead='Dark skin heals differently. It marks easily, and the wrong peel or laser can leave a patch that lasts longer than the problem you came with. These treatments are chosen and dosed with that in mind.',
  hero=('microneedling', 'Microneedling pen used on the face'),
  intro=['Start with what bothers you: lines that make you look tired, volume you have lost, dark marks, rough texture or acne scars. Each page tells you exactly what the treatment does, how often it needs repeating, and what to do afterwards.'],
  steps=[], faqs=[('Are peels and microneedling safe on dark skin?', 'They can be, with the right strength, proper preparation and strict sun protection. The risk is dark marks afterwards, which is why we start gently.'),
                  ('How do I know what I actually need?', 'Many people come for one thing and leave with a better plan. Book a consultation or send clear, well-lit photos for a virtual review.')]),
 'hair': dict(
  seo_title='Hair Loss Treatment Nairobi: Women, Men, Traction Alopecia | Dr. Wanjiru MD',
  seo_desc='Hair loss care for women and men in Nairobi: traction alopecia, male pattern baldness, PRP and hair transplant for Afro-textured hair.',
  eyebrow='Hair', h1='Hair loss, looked at properly for <em>women and men.</em>',
  lead='Hair loss is rarely one thing. In women it is often tension, hormones, iron or thyroid. In men it is usually pattern baldness. Either way the first step is the same: find the actual cause before treating it.',
  hero=('trichoscopy', 'Dermoscope examining a scalp'),
  intro=['Pick the page that fits you. I look at the scalp under magnification, check bloods when needed, and only then talk about treatment. If it is too late for regrowth in one area, I will say so and tell you what can still be done.'],
  steps=[], faqs=[('Can traction alopecia grow back?', 'Often, if it is caught early and the tension stops. Once the follicles are scarred, regrowth is unlikely and a transplant may be the option.'),
                  ('Is hair loss after weight loss normal?', 'It is common, usually a few months after fast weight loss, and often recovers. We check iron, protein and thyroid so it does not drag on.')]),
 'scars-burns': dict(
  seo_title='Keloid, Scar & Burn Scar Treatment Nairobi | Dr. Wanjiru MD',
  seo_desc='Keloid treatment, scar revision, burn scar release and burn first aid in Nairobi from a plastic and reconstructive surgeon with burn care at the centre of her practice.',
  eyebrow='Scars and burns', h1='Scars can change. Raised ones can be <em>flattened.</em>',
  lead='Burn care is where my training began and it still shapes how I treat every scar. Raised, tight, dark or pitted, scars respond to a plan, and the plan depends on the type.',
  hero=('scar-exam', 'Gloved hands examining a forearm scar'),
  intro=['Keloids are raised scars that grow beyond the original wound. They are not contagious and they are nobody’s fault. They are manageable, and they are better treated early, with more than one method, than cut out alone.'],
  steps=[], faqs=[('What should I do first for a burn?', 'Cool it under running water for 20 minutes, remove rings and tight clothing, cover loosely with clean cling film, and get medical help. Our burn first aid guide has the full steps.'),
                  ('Can old scars still be improved?', 'Often yes. Timing affects which treatment we choose, not whether help is possible.')]),
 'wellness': dict(
  seo_title='Women’s Wellness, Ageing Well & Holistic Care Nairobi | Dr. Wanjiru MD',
  seo_desc='Women’s wellness, ageing well and holistic aftercare in Nairobi: how to keep your results, look after your skin, hair and body through every stage of life.',
  eyebrow='Wellness', h1='Looking after the result, and the <em>person.</em>',
  lead='A procedure is a moment. Health is the years after it. These pages are about the habits and checkups that keep your results, your skin and your body well through every stage of life.',
  hero=('portrait-woman', 'A calm woman at a window'),
  intro=['Women’s wellness covers the big changes: pregnancy, postpartum, perimenopause. Ageing well is about skin, hair, muscle and sun through the decades. Holistic care is the maintenance plan for everything else you do with me.'],
  steps=[], faqs=[('Do I need to see you after every treatment?', 'Yes, at the review times we agree. Follow-up is where small problems are caught early and where maintenance is planned.'),
                  ('What if I only want advice, not a procedure?', 'That is a perfectly good reason to come. Many of the best consultations end with no procedure at all.')]),
}

def hub_page(key):
    g = GMAP[key]; h = HUBS[key]; gk, gn, gu, items = g
    crumbs = [(_h.unescape(gn), None)]
    cr = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-current="page">{gn}</span></nav>'
    hero = (f'<section class="page-hero"><div class="container page-hero-grid"><div>{cr}<span class="eyebrow reveal">{h["eyebrow"]}</span><h1 class="reveal d1">{h["h1"]}</h1>'
            f'<p class="lead reveal d2">{h["lead"]}</p><div class="reveal d3">{btns()}</div></div>{ph(h["hero"][0], h["hero"][1], "r34", "arch reveal d2", True, page=gu)}</div></section>')
    intro = f'<section class="section sec-tight"><div class="container narrow-x reveal prose">{"".join(f"<p>{p}</p>" for p in h["intro"])}</div></section>'
    path = ''
    if h['steps']:
        path = (f'<section class="section section--dark"><div class="container">{sec_head("The path", "Four steps, in this order")}<ol class="path mt2">' + ''.join(
            f'<li class="reveal d{i}"><span>{i+1:02d}</span><h3>{t}</h3><p>{x}</p><a class="link-arrow" href="{u}.html">Go to this page</a></li>' for i, (t, x, u) in enumerate(h['steps'])) + '</ol></div></section>')
    tiles = ''
    for i, (s, n) in enumerate(items):
        if s in PM:
            d = PM[s]; txt = d['quick'][0]; photo = d['hero'][0]
        else:
            a = [x for x in ARTICLES if x[0] == s][0]; txt = a[2]; photo = ART_THUMB.get(s, 'cool-water')
        tiles += ptile(f'{s}.html', f'{i+1:02d}', n, txt, photo, gu)
    grid = f'<section class="section"><div class="container">{sec_head("Every treatment, one page each", "Choose the one that fits you")}<div class="grid g3 mt2">{tiles}</div></div></section>'
    fq = f'<section class="section section--alt"><div class="container narrow-x">{sec_head("Quick answers", "Before you read further")}<div class="mt2">{faq(h["faqs"])}</div></div></section>'
    extra = h.get('extra', '')
    body = hero + intro + path + grid + extra + fq + consult_cards()
    return page(gu, h['seo_title'], h['seo_desc'], body, crumbs, 'CollectionPage', '0.9')

def services():
    rows = ''
    for gk, gn, gu, items in GROUPS:
        rows += f'<div class="svc-col reveal"><h3><a href="{gu}">{gn}</a></h3><ul>' + ''.join(f'<li><a href="{s}.html">{n}</a><small>{PM[s]["aka"] if s in PM else "Guide"}</small></li>' for s, n in items) + '</ul></div>'
    az = sorted([(n, s) for _, _, _, it in GROUPS for s, n in it], key=lambda x: re.sub('<.*?>|&amp;', '', x[0]).lower())
    body = (f'<section class="page-hero"><div class="container"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-current="page">All treatments</span></nav><span class="eyebrow reveal">All treatments</span>'
            f'<h1 class="reveal d1">Everything I offer, <em>in one clear list.</em></h1><p class="lead reveal d2">Six areas, one page for every procedure. Each page tells you what to do before, what happens, what recovery looks like and how to look after the result.</p></div></section>'
            f'<section class="section"><div class="container"><div class="svc-grid">{rows}</div></div></section>'
            f'<section class="section section--alt"><div class="container">{sec_head("A to Z", "Know the name already?")}<div class="az mt2">' + ''.join(f'<a href="{s}.html">{n}</a>' for n, s in az) + '</div></div></section>' + consult_cards())
    return page('services.html', 'All Treatments | Weight Loss, Breast, Body, Skin, Hair | Dr. Wanjiru MD', 'Every treatment offered by Dr. Wanjiru MD in Nairobi, from GLP-1 weight loss and breast surgery to Botox, peels, hair loss and scar treatment.', body, [('All treatments', None)], 'CollectionPage', '0.9')
