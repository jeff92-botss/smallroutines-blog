# Local draft audit · 29 Nov 2026

`python3 build.py` exited **0** and generated 29 files in `dist/` (25 HTML pages, three RSS feeds, and one stylesheet).

| Rule | Result | Evidence |
| --- | --- | --- |
| 1. Restricted names and URLs | PASS | The generated HTML and RSS contained no excluded brand, product, or naming terms in the scan. Copy and local paths were checked for lookalikes. |
| 2. Claims, testimonials, earnings, and supplements | PASS | The English, Simplified Chinese, and Thai drafts and back-translations describe ordinary routines without the prohibited claims or topics. |
| 3. Links and media | PASS | All links target local files. The generated pages have no shop or affiliate links, images, audio, video, embedded content, or remote assets. |
| 4. Languages, Thai back-translation, and review | PASS | All five posts match the full English, Simplified Chinese, and revised Thai drafts. The Thai article pages and RSS items show the literal English back-translations. The Thai homepage, About, and Privacy pages pair their copy with literal English and still carry an awaiting-review label. All nine Thai Markdown companions are in `content/`. The five reviewed Thai posts still carry a draft label. |
| 5. Voice and subject | PASS | The posts use quiet first-person narration about tea, an evening walk, a notebook, desk tidying, and making Sunday fried rice. About gives the Malaysian background and roughly fifteen years in Thailand. The copy contains no employer or bedding references. |
| 6. Personal data | PASS | Copy review found no real names, addresses, phone numbers, or IDs. Country and city names describe the setting. |
| 7. Draft-only handling | PASS | The build and checks ran locally. No deployment, publication, push, external sending, network access, account creation, or spend occurred. |
| Noindex and tracking | PASS | All 25 HTML pages contain `noindex, nofollow`. Generated output has no scripts, event handlers, tracking, cookie or analytics code, remote assets, or CSS imports. |
| Internal links | PASS | Resolved all 270 HTML links and all 33 RSS link and GUID references to generated local files. The check honored the root page’s `<base href="en/">` and checked the language switches, navigation, post links, stylesheet, and feeds. Each RSS feed parsed with five full draft items. |

The five existing site slugs were retained so their internal URLs stay stable. The Simplified Chinese Sunday post retains its fifth paragraph.

## Thai page fixes 29 Nov

| Page or label | Old Thai | New Thai | Literal English gloss |
| --- | --- | --- | --- |
| Home introduction and RSS description | ฉันเขียนถึงสิ่งเล็ก ๆ ที่ทำในแต่ละวัน | ฉันเขียนเกี่ยวกับสิ่งเล็ก ๆ ที่ทำในแต่ละวัน | I write about the small things I do each day. |
| About heading and footer label | เกี่ยวกับ | เกี่ยวกับฉัน | About me |
| About, first paragraph | ฉันมาจากมาเลเซีย ฉันอยู่และทำงานในประเทศไทยมาประมาณสิบห้าปีแล้ว | ฉันมาจากมาเลเซีย อยู่และทำงานในไทยมาประมาณสิบห้าปีแล้ว | I come from Malaysia and have lived and worked in Thailand for about fifteen years now. |
| About, second paragraph | ฉันเป็นคนเงียบ ๆ เวลาที่ได้อยู่คนเดียว ฉันชอบอ่านหนังสือสักสองสามหน้า หรือเขียนอะไรสักสองสามบรรทัด | ฉันเป็นคนเงียบ ๆ เวลาอยู่คนเดียว ชอบอ่านหนังสือสักสองสามหน้า หรือเขียนอะไรไว้ไม่กี่บรรทัด | I’m a quiet person. When I’m alone, I like to read two or three pages of a book or write down a few lines of something. |
| Privacy statement | ฉันไม่ใช้การติดตาม คุกกี้ หรือเครื่องมือวิเคราะห์การเข้าชมในเว็บไซต์นี้ | ฉันไม่ได้ใช้ระบบติดตาม คุกกี้ หรือเครื่องมือวิเคราะห์การเข้าชมบนเว็บไซต์นี้ | I don’t use tracking systems, cookies, or tools for analyzing visits on this website. |

Every Thai page has `thaiReviewed: false` and shows ฉบับร่างภาษาไทย · รอการตรวจทาน (Thai draft · Awaiting review). The Thai RSS uses the same status for all five items. Its review copy now shows that wording and corrects the English subject–verb agreement in the notebook item and the sentence fragment in the desk item.

`python3 build.py` exited **0** and generated 29 files. The check matched visible HTML copy and text attributes, and the RSS channel and item text, to their language sources. It verified all eight Thai pages and the Thai RSS title, description, language code, and five item titles and bodies. The output contained zero back-translations or companion files. The Thai language option appears as ไทย on every page, alongside English and 简体中文.

### Skipped fixes

- Used เกี่ยวกับฉัน (About me) in both places. The reviewer offered เกี่ยวกับผู้เขียน (About the author) as an alternative.
- Added all interface glosses, including ฉบับร่าง (Draft) and ไทย (Thai), to `content/interface.th.backtranslation.md`. Skipped adding fourth entries to `interface.json` so the review copy follows Fitly’s 01:37 instruction to keep back-translations in the Markdown companions.
- Parsed the generated Thai RSS locally in place of inserting XML into the second-opinion packet. Jeff’s review is still pending.
- Kept ฉัน in the site pages as written in the reviewer’s suggested Thai. The existing articles use ผม. A site-wide pronoun change would go beyond the requested fixes.

## Posts 06–20 local draft build · 29 Nov

`python3 build.py` exited **0**. The build reported 74 files, and the on-disk count agreed (70 HTML pages, three RSS feeds, one stylesheet). Each language index links to 20 drafts. Each feed contains 20 full items. All 23 Thai pages and 20 Thai RSS items show ฉบับร่างภาษาไทย · รอการตรวจทาน. All 23 page sources have `thaiReviewed: false`.

All 70 HTML pages have `noindex, nofollow`. Verification resolved 780 HTML links and 123 RSS link/GUID references to local files. The tracking and script scan returned zero matches. The 123 RSS references use the existing loopback preview origin.

### Distribution greps

Run from `blog-site/`. Each scan below returned no matching lines (exit 1).

```sh
rg -in '\b(pm|pm[ -]?international|fit[ -]?line|power[ -]?cocktail|restorate|basics|optimal[ -]?set|activize|proshape|wellness|health|nutrition|energy|sleep|weight loss|performance|beauty|disease|supplements?|income|earnings?|testimonials?)\b|สุขภาพ|โภชนาการ|อาหารเสริม|ลดน้ำหนัก|รายได้|健康|减肥|营养|保健|收入' dist
rg -in '([a-z][a-z0-9+.-]*://|www\.)' dist |
  rg -v '^dist/(en|zh|th)/rss\.xml:[0-9]+: +<(link|guid)>http://127\.0\.0\.1:8000/(en|zh|th)/[a-z-]+\.html</(link|guid)>$'
rg -lF -f /tmp/brief08-backtranslation-patterns.txt dist
rg --files --hidden dist -g '*backtranslation*'
rg -in '<script\b|\son[a-z]+\s*=|@import\b|google-analytics|googletagmanager|fbq\(' dist
```

The back-translation grep used 176 distinct fixed strings from the Markdown companions, including raw and escaped forms. Six complete lines also occur in the normal English sources (including the title “The Loose Button”). Those shared strings were omitted from the fixed-string scan. The language-specific RSS item titles and bodies were checked against their corresponding source entries. The Markdown companions and the Thai RSS review copy remain under `content/`.


## Claude fixes 06-20, 29 Nov

Applied all eight numbered Thai findings, including both sub-edits in 09 p1 and 10 p3, and all three back-translation-only findings. The revised glosses include 07 p1, 09 p1, 11 p5 and 15 p3. The 11 p3 gloss also preserves the repetition and the conjunction in the retained Thai.

### Changes

- `blog-drafts/06-bus-stop-wait.th.md`, `blog-site/content/bus-stop-wait.json`, p2. `เลื่อนหนังสือพิมพ์มาวางตรงที่ผมเพิ่งลุกไปแล้ว` → `เลื่อนหนังสือพิมพ์มาวางไว้แล้วตรงที่ผมเพิ่งลุกออกมา`.
- `blog-drafts/06-bus-stop-wait.th.backtranslation.md`, `blog-site/content/bus-stop-wait.th.backtranslation.md`, `blog-site/content/bus-stop-wait.json`, p2. `had slid the newspaper into the spot I had just left` → `had already slid the newspaper over and put it on the spot I had just got up from`.
- `blog-drafts/07-folding-laundry.th.backtranslation.md`, `blog-site/content/folding-laundry.th.backtranslation.md`, `blog-site/content/folding-laundry.json`, p1. `In the evening at the foot of the bed there is a basket of clothes that have dried on the line.` → `When evening comes, at the foot of the bed there is a basket holding clothes that have already been hung out to dry.`.
- `blog-drafts/08-balcony-plant.th.md`, `blog-site/content/balcony-plant.json`, p2. `ก้นกระถางสากกว่าด้านข้าง` → `เวลายกขึ้นมา จะรู้สึกว่าก้นกระถางสากกว่าด้านข้าง`.
- `blog-drafts/08-balcony-plant.th.backtranslation.md`, `blog-site/content/balcony-plant.th.backtranslation.md`, `blog-site/content/balcony-plant.json`, p2. `The bottom of the pot is rougher than the side.` → `When I lift it, I can feel that the bottom of the pot is rougher than the sides.`.
- `blog-drafts/09-washing-dishes.th.md`, `blog-site/content/washing-dishes.json`, p1. `มื้อนี้ผมกินบะหมี่คลุกซีอิ๊วนิดหน่อย` → `มื้อนี้ผมกินบะหมี่ ใส่ซีอิ๊วนิดหน่อย`.
- `blog-drafts/09-washing-dishes.th.md`, `blog-site/content/washing-dishes.json`, p1. `มีคราบซีอิ๊วแห้งเป็นเส้นอยู่ค่อนขึ้นมาจากก้นชาม` → `มีคราบซีอิ๊วแห้งเป็นเส้นสีเข้ม อยู่สูงจากก้นชามขึ้นมาช่วงหนึ่ง`.
- `blog-drafts/09-washing-dishes.th.backtranslation.md`, `blog-site/content/washing-dishes.th.backtranslation.md`, `blog-site/content/washing-dishes.json`, p1. `For this meal I ate noodles mixed with a bit of soy sauce.` → `For this meal I ate noodles, with a little soy sauce added.`.
- `blog-drafts/09-washing-dishes.th.backtranslation.md`, `blog-site/content/washing-dishes.th.backtranslation.md`, `blog-site/content/washing-dishes.json`, p1. `On the inner surface of the bowl there was a line of dried soy sauce a little way up from the bottom.` → `On the inner surface of the bowl there was a dark line of dried soy sauce, some way up from the bottom of the bowl.`.
- `blog-drafts/09-washing-dishes.th.backtranslation.md`, `blog-site/content/washing-dishes.th.backtranslation.md`, `blog-site/content/washing-dishes.json`, p4. `I saw the reflection of my hand` → `I saw the shadow/reflection of my hand`.
- `blog-drafts/10-fruit-stall.th.md`, `blog-site/content/fruit-stall.json`, p3. `ผมมองเข็มตาชั่งจนนิ่ง` → `ผมมองตาชั่งจนนิ่ง`.
- `blog-drafts/10-fruit-stall.th.md`, `blog-site/content/fruit-stall.json`, p3. `เอาฝรั่งลงก่อน` → `ใส่ฝรั่งลงไปก่อน`.
- `blog-drafts/10-fruit-stall.th.backtranslation.md`, `blog-site/content/fruit-stall.th.backtranslation.md`, `blog-site/content/fruit-stall.json`, p3. `I watched the scale needle until it went still.` → `I watched the scale until it went still.`.
- `blog-drafts/10-fruit-stall.th.backtranslation.md`, `blog-site/content/fruit-stall.th.backtranslation.md`, `blog-site/content/fruit-stall.json`, p3. `with the guava going in first` → `putting the guava in first`.
- `blog-drafts/10-fruit-stall.th.md`, `blog-site/content/fruit-stall.json`, p5. `ผมหมุนอีกลูกให้ด้านแบนวางแนบจานข้างฝรั่ง` → `ผมหมุนลูกที่มีส่วนแบนให้วางได้มั่นคงข้างฝรั่ง`.
- `blog-drafts/10-fruit-stall.th.backtranslation.md`, `blog-site/content/fruit-stall.th.backtranslation.md`, `blog-site/content/fruit-stall.json`, p5. `I turned the other one so the flat side lay against the plate beside the guava.` → `I turned the one with the flat part so that it sat firmly beside the guava.`.
- `blog-drafts/11-sewing-a-button.th.backtranslation.md`, `blog-site/content/sewing-a-button.th.backtranslation.md`, `blog-site/content/sewing-a-button.json`, p3. `Each time the button moved I could feel it, and it stayed under my thumb until I finished sewing the last stitch.` → `Whenever the button moved I could feel it every time, but it still stayed under my thumb until the last stitch was finished.`.
- `blog-drafts/11-sewing-a-button.th.md`, `blog-site/content/sewing-a-button.json`, p5. `คราวนี้แขนเสื้อลอยตามขึ้นมาโดยไม่มีเสียง` → `แล้วแขนเสื้อก็ตามขึ้นมาโดยไม่มีเสียง`.
- `blog-drafts/11-sewing-a-button.th.backtranslation.md`, `blog-site/content/sewing-a-button.th.backtranslation.md`, `blog-site/content/sewing-a-button.json`, p5. `This time the sleeve rose with it without a sound.` → `Then the sleeve came up after it without a sound.`.
- `blog-drafts/15-umbrella-by-the-door.th.md`, `blog-site/content/umbrella-by-the-door.json`, p3. `น้ำไหลลงมาตามรอยเดิม` → `น้ำไหลลงมาตามรอยพับเดิม`.
- `blog-drafts/15-umbrella-by-the-door.th.backtranslation.md`, `blog-site/content/umbrella-by-the-door.th.backtranslation.md`, `blog-site/content/umbrella-by-the-door.json`, p3. `It flowed down the same fold` → `The water flowed down along the same fold`.
- `blog-drafts/19-packing-a-bag.th.backtranslation.md`, `blog-site/content/packing-a-bag.th.backtranslation.md`, `blog-site/content/packing-a-bag.json`, p3. `The water bottle goes in the outside pocket.` → `The water bottle is in the outside pocket.`.
- `blog-drafts/19-packing-a-bag.th.backtranslation.md`, `blog-site/content/packing-a-bag.th.backtranslation.md`, `blog-site/content/packing-a-bag.json`, p5. `and let the handle fall down against the top.` → `and let the carrying loop fall down against the top.`.
- `blog-drafts/20-waiting-for-the-lift.th.md`, `blog-site/content/waiting-for-the-lift.json`, p1. `มีจุดดำเล็ก ๆ บนขอบที่ไม่สว่างขึ้น` → `บนขอบมีจุดดำเล็ก ๆ อยู่จุดหนึ่งซึ่งไม่สว่างตาม`.
- `blog-drafts/20-waiting-for-the-lift.th.backtranslation.md`, `blog-site/content/waiting-for-the-lift.th.backtranslation.md`, `blog-site/content/waiting-for-the-lift.json`, p1. `There is a small black dot on the rim where it does not light up.` → `On the rim there is one small black dot which does not light up along with it.`.

### Skipped Thai suggestions

- 06 p3, holding the package like a plank.
- 06 p1, removing the shake and single occurrence from the sign's sound.
- 07 p1, dropping the reference to hanging clothes out to dry.
- 11 p3, removing repetition and explicitly naming the old thread.
- 13 p3, clarifying the last line's extent relative to the thumb.
- 14 p5, simplifying the wording about where the narrator holds the dustpan.
- 08 p5, rephrasing the repeated wording about the drop of water.
- 17 p5, rephrasing the width of one finger.
- 20 p3, changing the wording for the number dropping by one.
- 11 p1, clarifying that the button flips over to its other side.
- 18 p2, adding “only” and rephrasing the collar seam.
- 09 p5, adding an explicit subject for turning away.
- 08 p3, removing the reference to the inside edge of the pot.
- 08 p2, the optional reddish colour wording and the advisory note on white house paint. Both details remain visible in the gloss.
- 15 p5, the optional word order for the two raised ridges on the mat.

### Local build and distribution greps

`python3 build.py` exited **0** and generated 74 files. Thai and gloss paragraphs match across all 15 draft and site sources. The English and Simplified Chinese draft files and JSON text for posts 06–20 match the pre-run snapshot. All 23 Thai page sources have `thaiReviewed: false`. All 23 Thai HTML pages and 20 Thai RSS items display ฉบับร่างภาษาไทย · รอการตรวจทาน.

Run from `blog-site/`. Both greps returned zero matches (exit 1). The first filters the existing loopback RSS links and GUIDs. The second reads fixed strings derived from all nonblank companion lines, with raw and HTML-escaped forms. Strings shared with the English output were omitted. No back-translation companion files are present in `dist/`.

```sh
rg -in '\b(pm|pm[ -]?international|fit[ -]?line|power[ -]?cocktail|restorate|basics|optimal[ -]?set|activize|proshape|wellness|health|nutrition|energy|sleep|weight loss|performance|beauty|disease|supplements?|income|earnings?|testimonials?)\b|สุขภาพ|โภชนาการ|อาหารเสริม|ลดน้ำหนัก|รายได้|健康|减肥|营养|保健|收入|([a-z][a-z0-9+.-]*://|www\.)' dist |
  rg -v '^dist/(en|zh|th)/rss\.xml:[0-9]+: +<(link|guid)>http://127\.0\.0\.1:8000/(en|zh|th)/[a-z-]+\.html</(link|guid)>$'
rg -lF -f - dist  # stdin contains the back-translation patterns
```
