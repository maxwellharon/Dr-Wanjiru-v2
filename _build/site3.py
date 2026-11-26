from site2 import *
import voice as _voice
_voice.apply(PM, HUBS)
import html as _h

FLAME = MARK.replace('var(--accent)', '#F1DDD4').replace('var(--bg)', '#3A2420')
CAR = [('glp1-mounjaro-ozempic', 'Weight loss', 'Mounjaro, Ozempic and other GLP-1 pens, prescribed and monitored properly.'),
       ('breast-augmentation', 'Breast', 'Implants chosen for your frame, with scars planned for darker skin.'),
       ('tummy-tuck', 'Body', 'Loose or stretched tummy skin and muscle, repaired and flattened.'),
       ('liposuction', 'Body', 'Contouring stubborn areas. Shaping, not weight loss.'),
       ('breast-reduction', 'Breast', 'Relief from back, neck and shoulder pain, and a lighter shape.'),
       ('botox', 'Skin', 'Softer lines, dosed to leave your expression alone.'),
       ('chemical-peels', 'Skin', 'Peels chosen and primed for melanin-rich skin.'),
       ('hair-loss-women', 'Hair', 'Traction, hormones, iron or postpartum: find the cause first.'),
       ('male-pattern-baldness', 'Hair', 'Treat early, and know honestly what each option can do.'),
       ('keloids', 'Scars', 'Raised scars can be flattened with a plan that includes aftercare.'),
       ('mommy-makeover', 'Body', 'Tummy, breasts and body after children, planned safely.'),
       ('after-weight-loss', 'Weight loss', 'Loose skin, lost volume and hair shedding: what helps.')]

def home():
    badge = ('<div class="badge" aria-hidden="true"><svg class="ring" viewBox="0 0 150 150"><defs><path id="bp" d="M75,75 m-57,0 a57,57 0 1,1 114,0 a57,57 0 1,1 -114,0"/></defs>'
             '<text font-size="10.5" letter-spacing="3.4" fill="currentColor" style="font-family:var(--sans);text-transform:uppercase"><textPath href="#bp">Weight · Body · Skin · Hair · Scars ·</textPath></text></svg>'
             f'<span class="core">{FLAME}</span></div>')
    hero = f'''<section class="hero"><div class="container hero-grid"><div>
<span class="eyebrow reveal">Plastic surgery, said plainly · Upper Hill, Nairobi</span>
<h1 class="reveal d1">The weight comes off. <em>Then what?</em></h1>
<p class="lead reveal d2">I’m Dr. Wanjiru. Pens like Mounjaro and Ozempic can change the number on the scale. Loose skin, thinning hair and a tired face are what they don’t plan for. I look after all of it, from the first injection to the last stitch, and every treatment has its own page so you can read exactly what to expect.</p>
<div class="reveal d3">{btns()}</div>
<div class="member reveal d3"><span>Member of</span><b>KSPRAS</b><b>The Burns Society</b></div></div>
<div class="collage reveal d2">{ph("portrait-woman", "Calm woman at a window", "r34", "c1 float", True, page="index.html")}
{ph("glp1-pen-water", "Injection pen beside a glass of water", "r11", "c2 float d", True, page="index.html")}{ph("face-glow", "Healthy, even-toned skin", "r45", "c3 float e", True, page="index.html")}{badge}</div></div></section>'''
    slides = ''
    for i, (s, cat, txt) in enumerate(CAR):
        d = PM[s]
        MANIFEST.append((d['hero'][0], 'index.html', d['name'], False))
        slides += (f'<a class="slide" href="{s}.html" aria-label="{i+1} of {len(CAR)}: {d["name"]}"><img src="images/ph/{d["hero"][0]}.jpg" alt="" width="800" height="1000" loading="lazy">'
                   f'<div class="s-in"><span class="cat">{cat}</span><h3>{d["name"]}</h3><p>{txt}</p><span class="go">Read the full page <i>→</i></span></div><span class="n">{i+1:02d}</span></a>')
    carousel = (f'<section class="carousel" aria-roledescription="carousel" aria-label="Most requested treatments"><div class="container car-head reveal"><div><span class="eyebrow">Most requested</span><h2>What people are asking me for.</h2></div>'
                f'<div class="car-ctl"><button class="car-btn" data-dir="-1" aria-label="Previous">←</button><button class="car-btn" data-dir="1" aria-label="Next">→</button></div></div>'
                f'<div class="car-track" id="car" tabindex="0">{slides}</div><div class="container"><div class="car-dots" id="car-dots"></div></div></section>')
    paths = [('I want to lose weight', 'Pens such as Mounjaro and Ozempic, a supervised programme, or surgery.', 'weight-loss.html', 'glp1-pen-measure'),
             ('I’ve lost weight and my body has changed', 'Loose skin, lost volume, hair shedding. What helps, and when.', 'after-weight-loss.html', 'abdomen-robe'),
             ('I want to reshape my breasts or body', 'Augmentation, reduction, lift, tummy tuck, liposuction.', 'breast-body.html', 'marking-pen'),
             ('I want better skin', 'Botox, fillers, peels, microneedling and dark marks.', 'face-skin.html', 'skincare-touch'),
             ('My hair is thinning', 'Women and men. Traction alopecia, pattern baldness, transplant.', 'hair.html', 'braids-profile'),
             ('I have a scar, keloid or burn', 'Flatten, soften and release. Burn first aid too.', 'scars-burns.html', 'scar-exam')]
    flow = (f'<section class="section"><div class="container">{sec_head("Start here", "Which of these sounds like you?", "Pick the one closest to how you feel. It leads to a short page, and from there to a page for each treatment.")}'
            f'<div class="grid g3 mt2">' + ''.join(ptile(u, f'{i+1:02d}', t, x, p, 'index.html') for i, (t, x, u, p) in enumerate(paths)) + '</div></div></section>')
    wl = (f'<section class="section section--dark"><div class="container split"><div class="reveal">{ph("glp1-pen-notebook", "Weekly injection pen with notebook and tape measure", "r45", "arch", page="index.html")}</div>'
          f'<div class="reveal d1"><span class="eyebrow">Weight loss, both ways</span><h2>Pens, programmes or surgery. One doctor, start to finish.</h2>'
          f'<p class="lead">GLP-1 medicines like <b>Mounjaro</b>, <b>Ozempic</b>, <b>Wegovy</b> and <b>Saxenda</b> can work very well. They can also take muscle, hair and fullness from your face if nobody is watching, and surgery has its own demands. I plan all of it with you.</p>'
          f'<div class="two-col"><div><h4>Non-surgical</h4><ul class="checks"><li>GLP-1 pens, with assessment and review</li><li>Medical weight-loss programme</li><li>Protein, strength and tracking</li></ul></div>'
          f'<div><h4>Surgical</h4><ul class="checks"><li>Weight-loss surgery options</li><li>Aftercare and recovery</li><li>Body contouring afterwards</li></ul></div></div>'
          f'<div class="btn-row"><a class="btn btn--solid" href="glp1-mounjaro-ozempic.html">GLP-1 pens explained</a><a class="btn" href="weight-loss.html">Whole weight-loss path</a></div></div></div></section>')
    note = (f'<section class="section"><div class="container split"><div class="reveal"><span class="eyebrow">A note from me</span><h2>I would rather you understood than agreed.</h2>'
            f'<p class="lead">I explain what I would do, what I would not do, what it costs you in recovery and risk, and what I would suggest instead. Some of my best consultations end without a procedure.</p>'
            f'<p>You get a written plan, a realistic timeline and a number to reach us on. If you are outside Nairobi, we can start with a virtual consultation and you can fly in or drive up only when it matters.</p><a class="link-arrow" href="about.html">More about me</a></div>'
            f'<div class="reveal d1">{img("about-portrait", "Dr. Wanjiru, plastic and reconstructive surgeon, Upper Hill, Nairobi", "r45", "arch", False)}</div></div></section>')
    promise = (f'<section class="section section--alt"><div class="container">{sec_head("On every page", "Before. After. Aftercare.", "Nothing is left vague. Whatever you are reading about, you will find the same three things.")}'
               f'<div class="grid g3 mt2"><div class="card reveal"><span class="num">01</span><h3>Before the procedure</h3><p>Tests, what to stop, what to buy, and who to have at home.</p></div>'
               f'<div class="card reveal d1"><span class="num">02</span><h3>After the procedure</h3><p>What you will feel and see, day by day and week by week.</p></div>'
               f'<div class="card reveal d2"><span class="num">03</span><h3>Aftercare</h3><p>Practical steps, red flags, and how to keep the result for years.</p></div></div></div></section>')
    well = (f'<section class="section"><div class="container">{sec_head("Beyond the procedure", "Results are kept in the years after.")}<div class="grid g3 mt2">'
            + ptile('womens-wellness.html', '01', 'Women’s wellness', PM['womens-wellness']['quick'][0], PM['womens-wellness']['hero'][0], 'index.html')
            + ptile('ageing-well.html', '02', 'Ageing well', PM['ageing-well']['quick'][0], PM['ageing-well']['hero'][0], 'index.html')
            + ptile('holistic-care.html', '03', 'Care after treatment', PM['holistic-care']['quick'][0], PM['holistic-care']['hero'][0], 'index.html') + '</div></div></section>')
    aff = ''.join(f'<div class="aff-card reveal"><b>{a}</b><span>{d}</span></div>' for a, d in AFFIL)
    affil = f'<section class="section sec-tight section--sand"><div class="container affil"><span class="eyebrow">Professional memberships</span><div class="aff-row">{aff}</div></div></section>'
    journal = (f'<section class="section"><div class="container"><div class="reveal" style="display:flex;justify-content:space-between;align-items:end;gap:2rem;flex-wrap:wrap"><div><span class="eyebrow">Journal</span><h2 style="margin:0">Straight talk, in plain language.</h2></div><a class="link-arrow" href="journal.html">All articles</a></div>'
               f'<div class="grid g3 mt2">{"".join(post_card(s,t,d,m,i) for i,(s,t,d,m) in enumerate(LIVE_ARTICLES))}</div></div></section>')
    faqs = faq([('Where is the clinic and how do I book?', 'The clinic is in Upper Hill, Nairobi. You can book in person, or choose a virtual consultation if you are outside Nairobi or want a first conversation from home. You can also message us on WhatsApp.'),
                ('Do you prescribe Mounjaro and Ozempic?', 'Where they are suitable, yes, after a proper assessment and with follow-up. I will not prescribe by message alone, and I will tell you if a pen is not right for you.'),
                ('Is there a charge for the consultation?', 'The cost of a consultation and of any treatment is explained before you commit, and any plan is put in writing.'),
                ('Are the photographs on the site my results?', 'Images shown as illustrative are not patient results. Real results are shown only with written patient consent.')])
    body = hero + carousel + flow + wl + note + promise + well + affil + journal + f'<section class="section section--alt"><div class="container narrow-x">{sec_head("Quick answers", "Common questions")}<div class="mt2">{faqs}</div></div></section>' + consult_cards()
    return page('index.html', 'Dr. Wanjiru MD | Weight Loss, Breast & Body, Skin, Hair | Upper Hill, Nairobi', 'Plastic and reconstructive surgeon in Upper Hill, Nairobi: GLP-1 weight loss (Mounjaro, Ozempic), breast and body surgery, Botox, peels, hair and scar treatment. Book in person or virtually.', body, [], 'WebPage', '1.0')

def about():
    aff = ''.join(f'<div class="card reveal"><h3>{a}</h3><p>{d}</p></div>' for a, d in AFFIL)
    body = (f'<section class="page-hero"><div class="container page-hero-grid"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-current="page">About</span></nav><span class="eyebrow reveal">About</span>'
            f'<h1 class="reveal d1">Meet Dr. <em>Wanjiru.</em></h1><p class="lead reveal d2">Plastic, reconstructive and aesthetic surgeon. I trained in burn care, and it is why I look at skin, scars and recovery the way I do.</p></div>{img("about-portrait", "Dr. Wanjiru, plastic and reconstructive surgeon", "r34", "arch reveal d2", True)}</div></section>'
            f'<section class="section"><div class="container split"><div class="reveal">{ph("consult-room", "A warm consultation room", "r169", page="about.html")}</div><div class="reveal d1"><span class="eyebrow">In my own words</span><h2>How I practise.</h2>'
            f'<p>[Dr. Wanjiru: replace these paragraphs with your own story: why you chose plastic surgery, what burn care taught you, and what you want every patient to feel when they leave.]</p>'
            f'<p>What I can say is how I work. I listen before I examine, I examine before I suggest, and I tell you the downsides in the same breath as the benefits. I plan scars and recovery for Black skin from the first visit.</p>{btns()}</div></div></section>'
            f'<section class="section section--alt"><div class="container">{sec_head("Principles", "Four things I will always do")}{cards([("Assess first", "A diagnosis before any treatment, and a plan in writing."), ("Plan for your skin", "Technique, strength and aftercare chosen for melanin-rich skin."), ("Say the risks", "Every page and every consultation includes what can go wrong."), ("Stay with you", "Aftercare and maintenance are part of the treatment, not an extra.")])}</div></section>'
            f'<section class="section"><div class="container">{sec_head("Affiliations", "Professional memberships")}<div class="grid g3 mt2">{aff}<div class="card reveal d2"><h3>Medical registration</h3><p>[KMPDC registration number and licence details]</p></div></div></div></section>'
            f'<section class="section"><div class="container">{sec_head("Training", "Qualifications")}<div class="grid g3 mt2"><div class="card reveal"><h3>Medical degree</h3><p>[University · Year]</p></div><div class="card reveal d1"><h3>Plastic &amp; reconstructive surgery</h3><p>[Training · Institution · Year]</p></div><div class="card reveal d2"><h3>Burn care</h3><p>[Fellowship or training details]</p></div></div></div></section>'
            f'<section class="section section--dark"><div class="container"><p class="quote reveal">Healing is not only what happens to the skin. It is what happens to the person in it.<cite>Dr. Wanjiru</cite></p></div></section>' + consult_cards())
    return page('about.html', 'About Dr. Wanjiru MD | Plastic & Reconstructive Surgeon Nairobi', 'Meet Dr. Wanjiru MD, a plastic, reconstructive and aesthetic surgeon in Upper Hill, Nairobi, member of KSPRAS and The Burns Society.', body, [('About', None)], 'AboutPage', '0.7')

def contact():
    opts = ''.join(f'<option>{_h.unescape(g[1])}</option>' for g in GROUPS)
    body = (f'<section class="page-hero"><div class="container"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-current="page">Book a consultation</span></nav><span class="eyebrow reveal">Book</span>'
            f'<h1 class="reveal d1">Book a consultation, <em>in person or virtual.</em></h1><p class="lead reveal d2">Choose what suits you. Both give you my time and a written plan. Prefer to chat first? Message me on WhatsApp on {WA_DISPLAY}.</p>'
            f'<div class="btn-row reveal d3"><a class="btn btn--solid wa-btn" href="{wa()}" target="_blank" rel="noopener">WhatsApp {WA_DISPLAY}</a></div></div></section>'
            f'<section class="section" id="in-person"><div class="container"><div class="grid g2"><div class="card reveal"><span class="num">In person</span><h3>Upper Hill, Nairobi</h3><p>[Building · Floor · Suite]<br>[Parking and access notes]</p><p>[Mon to Sat · opening hours]</p><p>Allow about an hour. Bring your medicines, previous reports and, for weight-loss visits, any pens you are using.</p></div>'
            f'<div class="card reveal d1" id="virtual"><span class="num">Virtual</span><h3>By video call</h3><p>Choose a time that suits you and I will see you by video. Send clear, well-lit photos beforehand if it is about skin, hair, scars or body shape.</p><div class="btn-row"><a class="btn btn--solid" href="{virtual_href()}" target="_blank" rel="noopener">Pick a time for a virtual consult</a></div></div></div></div></section>'
            f'<section class="section section--alt"><div class="container split top"><form class="contact reveal" novalidate>'
            f'<label>Full name<input type="text" name="name" autocomplete="name" required></label><label>Phone / WhatsApp<input type="tel" name="phone" autocomplete="tel" required></label>'
            f'<label>How would you like to meet?<select name="mode"><option>In person</option><option>Virtual</option><option>Not sure yet</option></select></label>'
            f'<label>I’m interested in<select name="topic">{opts}<option>Not sure yet</option></select></label>'
            f'<label>Tell me a little<textarea name="msg" rows="5"></textarea></label><button class="btn btn--solid" type="submit">Send on WhatsApp</button><p class="form-note" role="status"></p></form>'
            f'<div class="reveal d1"><span class="eyebrow">What happens next</span><ol class="steps"><li><h3>You send the form</h3><p>It opens WhatsApp with your message ready to send.</p></li><li><h3>We confirm a time</h3><p>In person or by video, whichever you chose.</p></li><li><h3>You get a written plan</h3><p>Options, timelines, risks and costs, in writing, before you commit.</p></li></ol></div></div></section>')
    return page('contact.html', 'Book a Consultation, In Person or Virtual | Dr. Wanjiru MD Nairobi', 'Book an in-person consultation in Upper Hill, Nairobi, or a virtual consultation with Dr. Wanjiru MD. WhatsApp +254 701 434030.', body, [('Book a consultation', None)], 'ContactPage', '0.8')

def faq_page():
    sets = [('Booking', [('Can I have a virtual consultation?', 'Yes. Virtual consultations are good for a first conversation, GLP-1 questions, follow-up and patients outside Nairobi. If I need to examine you, I will say so.'),
                         ('How do I book?', 'Use the booking page, choose a time for a virtual consult, or message us on WhatsApp on +254 701 434030.'),
                         ('Do you give prices online?', 'No. Costs depend on your assessment and are explained in writing at consultation, before you commit.')]),
            ('Weight loss', [('Do you prescribe Mounjaro and Ozempic?', 'Where suitable, after assessment and with follow-up. I do not prescribe by message alone.'),
                             ('Will I lose hair on a weight-loss pen?', 'Some shedding is common a few months after fast weight loss and usually recovers. Protein, iron and slower loss help, and we check for other causes.'),
                             ('When can I have a tummy tuck after losing weight?', 'Usually when your weight has been stable for a few months. Your plan is set at consultation.')]),
            ('Surgery', [('Will I have visible scars?', 'Every incision leaves a scar. I place them where clothing hides them and plan scar care for darker skin from the start.'),
                         ('How long is recovery?', 'It depends on the operation. Each procedure page has a recovery timeline, and your plan is personal.')]),
            ('Skin and hair', [('Are peels and microneedling safe on dark skin?', 'With the right strength, preparation and sun protection, yes. We start gently.'),
                               ('Can traction alopecia grow back?', 'Often when caught early. Scarred follicles do not regrow, and transplant may be an option.'),
                               ('How long does Botox last?', 'Usually about three to four months.')]),
            ('Scars and burns', [('Can a keloid be removed permanently?', 'Cutting alone often leads to regrowth. A combined plan reduces the chance of it coming back, though no one can promise it will not.'),
                                 ('What should I do first for a burn?', 'Cool under running water for 20 minutes and get medical help. See our burn first aid guide.')])]
    chips = '<button class="chip" data-cat="all" aria-pressed="true">All</button>' + ''.join(f'<button class="chip" data-cat="{k}" aria-pressed="false">{k}</button>' for k, _ in sets)
    items = ''.join(faq(qs, k) for k, qs in sets)
    body = (f'<section class="page-hero"><div class="container"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-current="page">FAQ</span></nav><span class="eyebrow reveal">FAQ</span><h1 class="reveal d1">Straight answers, <em>quickly.</em></h1></div></section>'
            f'<section class="section"><div class="container narrow-x"><input id="faq-search" class="faq-search" type="search" placeholder="Search questions" aria-label="Search questions"><div class="chips">{chips}</div>{items}</div></section>' + consult_cards())
    return page('faq.html', 'FAQ | Dr. Wanjiru MD, Nairobi', 'Answers about consultations, GLP-1 weight loss, surgery, skin, hair and scars from Dr. Wanjiru MD in Upper Hill, Nairobi.', body, [('FAQ', None)], 'FAQPage', '0.6')

def journal():
    cards_ = ''.join(post_card(s, t, d, m, i) for i, (s, t, d, m) in enumerate(LIVE_ARTICLES))
    body = (f'<section class="page-hero"><div class="container"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-current="page">Journal</span></nav><span class="eyebrow reveal">Journal</span>'
            f'<h1 class="reveal d1">Straight talk, in <em>plain language.</em></h1><p class="lead reveal d2">Short guides on burns, GLP-1 weight loss and sun care for Black skin.</p></div></section>'
            f'<section class="section"><div class="container"><div class="grid g3">{cards_}</div></div></section>' + consult_cards())
    return page('journal.html', 'Journal: Burn First Aid, GLP-1 Weight Loss, Sunscreen | Dr. Wanjiru MD', 'Plain-language guides from Dr. Wanjiru MD on burn first aid, GLP-1 weight loss effects on hair and skin, and sunscreen for Black skin.', body, [('Journal', None)], 'CollectionPage', '0.7')

def not_found():
    body = '<section class="hero"><div class="container center"><span class="eyebrow">404</span><h1>This page has <em>moved.</em></h1><p class="lead">Try the home page or the full list of treatments.</p><div class="btn-row" style="justify-content:center"><a class="btn btn--solid" href="index.html">Home</a><a class="btn" href="services.html">All treatments</a></div></div></section>'
    return page('404.html', 'Page not found | Dr. Wanjiru MD', 'Page not found.', body, [], noindex=True)
