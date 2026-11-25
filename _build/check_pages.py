#!/usr/bin/env python3
"""Validate a content file: python3 check_pages.py procs_x.py"""
import sys, os, re, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
PH = {f[:-4] for f in os.listdir(os.path.join(ROOT, 'images', 'ph'))}
SLUGS = set('''glp1-mounjaro-ozempic medical-weight-loss surgical-weight-loss after-weight-loss post-surgery-aftercare breast-augmentation breast-reduction breast-lift gynaecomastia tummy-tuck liposuction mommy-makeover arm-lift
botox dermal-fillers chemical-peels microneedling prp hyperpigmentation keloids scar-revision burn-scar-revision hair-loss-women hair-loss-men traction-alopecia male-pattern-baldness hair-transplant womens-wellness ageing-well holistic-care
burn-first-aid glp1-hair-skin sunscreen-black-skin'''.split())
GROUPS = {'weight-loss', 'breast-body', 'face-skin', 'hair', 'scars-burns', 'wellness'}
BAN = ['journey', 'tapestry', 'elevate', 'unlock', 'unleash', 'delve', 'landscape', 'nuanced', "it's important to note", 'it’s important to note', "whether you're", 'whether you’re',
       'empower', 'seamless', 'cutting-edge', 'state-of-the-art', 'game changer', 'game-changer', 'radiant', 'glow up', 'glow-up', 'transform your', 'best-in-class', 'painless', 'guarantee']
REQ = ['slug', 'group', 'name', 'aka', 'seo_title', 'seo_desc', 'h1', 'lead', 'hero', 'quick', 'glance', 'voice', 'for_you', 'wait_if', 'how', 'photos', 'before', 'during', 'after', 'aftercare', 'keep', 'risks', 'faq', 'related', 'confirm']

def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from strings(v)
    elif isinstance(o, (list, tuple)):
        for v in o: yield from strings(v)

def words(d):
    t = ' '.join(strings({k: v for k, v in d.items() if k not in ('confirm', 'slug', 'group', 'seo_title', 'seo_desc')}))
    return len(re.sub(r'<[^>]+>', ' ', t).split())

def check(path):
    spec = importlib.util.spec_from_file_location('m', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    errs = []; seen = set()
    for d in m.PAGES:
        s = d.get('slug', '?'); p = lambda msg: errs.append(f'[{s}] {msg}')
        for k in REQ:
            if k not in d: p(f'missing {k}')
        if errs and any(e.startswith(f'[{s}] missing') for e in errs): continue
        if s in seen: p('duplicate slug')
        seen.add(s)
        if d['group'] not in GROUPS: p('bad group')
        if len(d['seo_title']) > 64: p(f'seo_title too long {len(d["seo_title"])}')
        if not 120 <= len(d['seo_desc']) <= 165: p(f'seo_desc length {len(d["seo_desc"])}')
        if d['hero'][0] not in PH: p(f'hero photo {d["hero"][0]}')
        if len(d['glance']) != 4: p('glance must have 4')
        if not 3 <= len(d['quick']) <= 5: p('quick 3-5')
        if not 3 <= len(d['how']) <= 5: p('how 3-5')
        if not 3 <= len(d['photos']) <= 4: p('photos 3-4')
        plus = 0
        for ph in d['photos']:
            if len(ph) != 3: p('photo tuple needs 3'); continue
            if ph[0].startswith('+'): plus += 1
            elif ph[0] not in PH: p(f'photo {ph[0]} not in list')
        if plus > 1: p('max one + photo')
        if not 4 <= len(d['before']) <= 6: p('before 4-6')
        if not 4 <= len(d['after']) <= 6: p('after 4-6')
        if not 6 <= len(d['aftercare']) <= 8: p('aftercare 6-8')
        if not 3 <= len(d['keep']) <= 5: p('keep 3-5')
        if not 4 <= len(d['risks']) <= 7: p('risks 4-7')
        if not 5 <= len(d['faq']) <= 7: p('faq 5-7')
        if not 3 <= len(d['related']) <= 4: p('related 3-4')
        for r in d['related']:
            if r not in SLUGS: p(f'related slug {r}')
        for t in d['before'] + d['after']:
            if len(t) != 3: p('timeline tuples need 3')
        txt = ' '.join(strings({k: v for k, v in d.items() if k != 'confirm'}))
        if '—' in txt or '–' in txt: p('contains em/en dash')
        low = txt.lower()
        for b in BAN:
            if b in low: p(f'banned word: {b}')
        if re.search(r'(KSh|Ksh|KES|\$\s?\d)', txt): p('price found')
        w = words(d)
        if w < 1000: p(f'too short: {w} words')
        print(f'{s}: {w} words')
    return errs

if __name__ == '__main__':
    e = check(sys.argv[1])
    if e: print('\n'.join(e)); sys.exit(1)
    print('OK')
