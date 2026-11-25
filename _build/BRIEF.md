# Content brief: Dr. Wanjiru MD website (procedure pages)

You are writing page content for the website of **Dr. Wanjiru MD**, a plastic, reconstructive and aesthetic surgeon in Upper Hill, Nairobi, Kenya. Her patients are mostly Black Kenyan women and men. She is a member of KSPRAS and the Burns Society. The brand is warm, calm, classy and luxurious: blush, terracotta, cocoa. The site must feel like a real, experienced doctor talking, **not like an AI wrote it**.

You write **Python data files**, not HTML. The build system turns each dict into a page.

## Voice (most important)
- Write as Dr. Wanjiru speaking to one patient across her desk. First person ("I") is welcome in `lead`, `voice` and in places inside sections. "We" only for the clinic team.
- Plain words. Short sentences mixed with a longer one. Specific, concrete, practical. Say what actually happens, in order.
- Kenyan/British English: anaesthesia, colour, oedema, paediatric, litre. Local touches only when natural (ugali, sukuma, githeri, chai, Upper Hill, matatu, "your househelp"). Do not overdo it.
- **Never use an em dash or en dash as punctuation.** Use commas, full stops or colons. Hyphens in compound words are fine. Numeric ranges: write "3 to 6 months".
- Banned AI-isms: journey, tapestry, elevate, unlock, unleash, transform your, delve, navigate (as metaphor), landscape, nuanced, holistic (except on the holistic care page, once or twice), "it's important to note", "whether you're", "not just X but Y", "in today's world", "empower", "seamless", "cutting-edge", "state-of-the-art", "game changer", "radiant", "glow up", rhetorical question openers, lists of three adjectives, ending every section with a neat moral.
- Be honest about limits, risks and who should wait. Honesty is the luxury here.
- Headings you write (titles in tuples) should be plain and specific, not cute.
- Vary sentence openings. Do not start consecutive items with the same word.

## Hard compliance rules (Kenya medical advertising, patient safety)
- No guarantees, no "best", no "painless", no "permanent" unless literally true, no superlatives.
- **No prices, no discounts.** Say cost depends on assessment and is explained in writing at consultation.
- No invented statistics, studies, percentages or patient stories. General, widely accepted ranges are fine ("most people", "usually 2 to 6 weeks"). If unsure, say "usually" or "varies".
- Do not name other doctors or clinics. Do not claim specific equipment brands unless named in this brief.
- Prescription medicines (GLP-1s, finasteride, minoxidil tablets, steroids): only after consultation and assessment. Never encourage self-prescribing.
- Where you do not know what Dr. Wanjiru personally offers or how her clinic is set up, write neutrally ("your plan is agreed at consultation") and add a line to `confirm` for her to check. Never invent her credentials, years of experience, hospital names, case numbers, or awards.
- Medical accuracy matters. Be conservative and standard-of-care. Red-flag symptoms must be explicit ("call us / go to emergency if...").

## Schema (each page is a dict in a list called `PAGES`)
```python
dict(
 slug='breast-augmentation',            # becomes breast-augmentation.html
 group='breast-body',                   # one of: weight-loss, breast-body, face-skin, hair, scars-burns, wellness
 name='Breast Augmentation',            # display name, plain
 aka='Breast enlargement with implants',# one line, other names people search
 seo_title='Breast Augmentation in Nairobi | Dr. Wanjiru MD',  # <= 62 chars
 seo_desc='...',                        # 140-158 chars, natural, includes Nairobi and the topic
 h1='Breast augmentation, planned around <em>your</em> frame.',  # may include <em>; 4-10 words
 lead='Two or three sentences in her voice that say what this is and who it is for.',
 hero=('ph-name', 'alt text'),          # a photo from the PHOTO LIST below (no "+")
 quick=['3 to 5 short bullets: the 30-second version for someone in a hurry'],
 glance=[('Takes','1.5 to 2 hours'), ('Anaesthesia','General'), ('Hospital stay','Day case or one night'), ('Back to desk work','About 1 week')],  # EXACTLY 4 (label, value), short values
 voice='One paragraph, first person, 60 to 110 words, Dr. Wanjiru talking about how she approaches this. Warm, specific, not salesy.',
 for_you=['3 to 5 bullets: who this suits'],
 wait_if=['3 to 5 bullets: who should wait or consider something else'],
 how=[('Title','Text 30 to 60 words'), ...],          # 3 to 5 cards: how it works / the options / the choices you will make
 photos=[('ph-name','What you are looking at in this picture and what is happening in it. 20 to 45 words, specific.','alt text'), ...],  # 3 or 4 photos, each caption explains the photo
 before=[('2 weeks before','Title','Text'), ...],     # 4 to 6 steps: BEFORE THE PROCEDURE (consultation, tests, stopping medicines, preparing home, day before)
 during=['paragraph', 'paragraph', ...],              # 2 to 4 paragraphs: what happens on the day / what treatment involves
 after=[('Day 1','Title','Text'), ...],               # 4 to 6 steps: AFTER THE PROCEDURE recovery timeline, what you will feel and see
 aftercare=[('Title','Text'), ...],                   # 6 to 8 practical items: wound care, garments, movement, food, sleep, what to avoid, follow-up visits, red flags
 keep=[('Title','Text'), ...],                        # 3 to 5 items: how to MAINTAIN results long term (habits, follow-up, repeat treatments, sun, weight, products)
 risks=['4 to 7 plain-language risks and complications, each one sentence, plus when to call'],
 compare=None,                                        # optional: dict(title='...', head=['col','col','col'], rows=[['a','b','c'], ...]) for a comparison table
 extra=[],                                            # optional extra sections: list of (heading, html_string) using only <p>, <ul class="checks">, <ul class="checks no"> ,<ol class="steps"><li><h3>..</h3><p>..</p></li></ol>
 labels=None,                                         # optional dict to rename section headings, keys: before, during, after, aftercare, keep, risks. Use for condition pages.
 faq=[('Question as a patient asks it','Answer 30 to 80 words'), ...],   # 5 to 7
 related=['slug','slug','slug'],                      # 3 or 4 slugs from the SLUG LIST
 confirm=['Things Dr. Wanjiru must confirm or correct before launch'],   # not shown on the site
)
```
Defaults for headings are: "Before the procedure", "The procedure", "After the procedure", "Aftercare", "Keeping your results", "Risks, said plainly". For **condition pages** (hair loss, keloids, traction alopecia etc.) override via `labels`, e.g. `labels=dict(before='Getting assessed', during='Treatment options', after='What to expect', aftercare='Day-to-day care', keep='Keeping it going')`. Every page still needs all of before / after / aftercare content.

Aim for each page to be **substantial**: roughly 1,100 to 1,700 words of visible text across all fields. Real information, not padding. No two pages may share sentences.

## SLUG LIST (use for `related`, and refer to these pages naturally in text; do not write URLs)
Weight loss: glp1-mounjaro-ozempic, medical-weight-loss, surgical-weight-loss, after-weight-loss, post-surgery-aftercare
Breast and body: breast-augmentation, breast-reduction, breast-lift, gynaecomastia, tummy-tuck, liposuction, mommy-makeover, arm-lift
Face and skin: botox, dermal-fillers, chemical-peels, microneedling, prp, hyperpigmentation
Scars and burns: keloids, scar-revision, burn-scar-revision
Hair: hair-loss-women, hair-loss-men, traction-alopecia, male-pattern-baldness, hair-transplant
Wellness: womens-wellness, ageing-well, holistic-care
Also existing: burn-first-aid (article), glp1-hair-skin (article), sunscreen-black-skin (article)

## PHOTO LIST (use these names in `hero` and `photos`; all are real files)
These are illustrative images of Black Kenyan-looking skin and everyday scenes. Pick the ones that really fit. A photo may be reused on a few pages but vary choices. Names:
- Weight / food / movement: glp1-pen-notebook (injection pen beside notebook and tape measure), glp1-pen-water (pen next to glass of water), glp1-pen-measure (pen and tape measure on linen), meal-plate (grilled fish, beans, greens, ugali), breakfast-plate (Kenyan breakfast plate with tea), market-produce (basket of fresh produce at a market), strength-weights (woman lifting dumbbell at home), strength-seated (woman with dumbbells seated), journal-tracking (hand writing in notebook beside phone), walk-outdoors (person walking a forest path)
- Body / breast / consult: abdomen-robe (woman in robe with abdominal scar and loose lower tummy), stretch-marks (stretch marks on thigh/hip), surgical-bra (post-surgery compression bra on a bed), marking-pen (surgeon's marking pen and tape measure on a sheet), shoulder-strap (bra strap on shoulder), mirror-woman (woman holding hand mirror), mirror-hand (woman looking at herself in round mirror), back-robe (woman from behind in cream robe), woman-back-robe (woman from behind, towel on shoulders), back-pain (woman holding her neck and shoulder), collarbone (neck and collarbone close-up), virtual-consult (hands, tablet and stethoscope on a desk: virtual consultation), consult-room (warm consultation room), portrait-woman (calm woman at window), portrait-curls (woman with curls, calm gaze), foundation-sample (woman with foundation swatch on cheek), recovery-bed (bed ready for recovery at home), woman-towel (woman seated holding towel), open-palm (open hand at window)
- Skin / face: filler-chin (injection at chin/jawline), microneedling (microneedling pen on face), peel-brush (peel applied along hairline with brush), face-close (close-up of a man's face), skincare-touch (woman touching cheek, skincare), face-acne (cheek with acne marks, profile), cheek-touch (woman touching cheek, freckles), face-glow (woman's face, healthy skin), redness-cheek (practitioner pressing red cheek), pigment-forehead (hyperpigmentation at hairline and temple), skincare-flatlay (jars, creams and towel), sunscreen-arm (applying sunscreen outdoors), acne-dark (cheek with deep acne marks), derma-roller (roller on bathroom counter)
- Hair: hairbrush (hairbrush at a sink), afro-parting (natural hair, central parting), man-hairline (man with short hair, hairline), hairline-ruler (marking a hairline with a ruler), transplant-marking (donor area marked on scalp), scalp-point (gloved finger on scalp), trichoscopy (dermoscope on a scalp), braids-woman (woman with braids, thinning edges), braids-profile (profile with cornrows and edges), cornrows (side view cornrows), hair-strand (holding shed hair above a sink), hair-flatlay (comb, silk scrunchie, oil, towel)
- Scars / burns: hand-calm (hand resting on cloth), silicone-patch (silicone sheet applied on forearm scar), cream-shoulder (applying cream to shoulder scar), patch-leg (scar patch on leg), scar-exam (gloved hands examining forearm scar), arm-scar-hat (arm scar, garden), keloid-injection (injection into a keloid on the shoulder), arm-sleeve (woman adjusting sleeve over scar), chest-scar (raised scar on chest), stress-ball (hand therapy with stress ball), cool-water (burnt hand under running water), ear-keloid (keloid on ear lobe), dressing (wound dressing applied by gloved hand), compression-sleeve (compression sleeve on scarred arm), knee-scar (surgical scar on knee), scar-massage (therapist massaging forearm scar), forearm-scar (forearm scar close-up), forearm-scar-2 (forearm raised scar), keloid-shoulder (large keloid on neck and shoulder), neck-keloid (keloid at neck), burn-hand (burn scarring on back of hand), silicone-gel (applying silicone gel), water-burn (hand under tap, burn scars), cream-scar (cream on scarred forearm), burn-arm (burn scarred forearms), hand-scar (hand with scar), arm-scar-woman (woman examining a long arm scar), kettle-child (child reaching to a kettle: burn prevention), pot-handle (hand on pot handle on stove), oil-pan (hot oil pan, glove)

If a page genuinely needs a picture that is not on the list, use a name starting with `+` (for example `+tummy-tuck-marking`); the site shows a labelled placeholder and Dr. Wanjiru's team will supply a real photo. Use at most 1 `+` photo per page and make its caption describe exactly what the photo must show. Do not use `+` for `hero`.

## Per-page reminders
- `quick` is what a person with 30 seconds reads. Make it genuinely useful (what it is, recovery headline, the one thing to know, how to book).
- `photos` captions must explain, specifically, what is shown and what is happening, as if pointing at the picture. Do not claim a photo shows a real patient or a result. Do not describe things the picture does not show; if the photo is only atmosphere, say what it represents ("This is what a prepared recovery bed looks like...").
- `before` steps mention: consultation and assessment, medicines to pause only "as advised", smoking and nicotine, being at a stable weight where relevant, tests, support at home, what to buy, the day before (fasting as instructed by anaesthetist), what to bring.
- `after` steps give a believable timeline with ranges. Use "usually" and "varies".
- `aftercare` must be concrete (e.g. "Wear the garment day and night for 4 to 6 weeks unless I tell you otherwise") with at least two explicit red flags ("Call us the same day if...").
- `keep` must give real maintenance advice and repeat visit schedules where relevant (e.g. toxin every 3 to 4 months).
- End `risks` with an honest line about when to seek urgent help.
- Mention the consultation options (in person at Upper Hill, or virtual) in at least one FAQ.
- Never include HTML other than what is allowed. `<em>` is allowed in `h1` and `lead`. Use `&amp;` for ampersands. Use straight text otherwise. Use ’ for apostrophes (typographic) or plain '.

## Output
Write ONE Python file (path given in your task) containing `PAGES = [ dict(...), ... ]`. Use valid Python (triple-quoted strings are fine). After writing, run this check and fix any error it reports:
`python3 /home/claude/site_src/burn-doctor/_build/check_pages.py <your file>`
It validates structure, banned words, dashes, and photo names. Reply with just the file path and a one-line list of the slugs written, plus the combined `confirm` items count. Do not paste the content back.
