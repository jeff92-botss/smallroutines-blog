"""Render the live multilingual site (smallroutines.com) from UTF-8 JSON and a shared HTML template."""
import json
import re
from datetime import date
from html import escape
from pathlib import Path
from string import Template
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
LANGUAGES = ("en", "zh", "th")
HTML_LANG = {"en": "en", "zh": "zh-Hans", "th": "th"}
OG_LOCALE = {"en": "en_US", "zh": "zh_CN", "th": "th_TH"}
LANGUAGE_NAMES = ("English", "简体中文", "ไทย")
POSTS = (
    "morning-tea",
    "walk-home",
    "a-few-pages",
    "desk-notes",
    "rice-and-egg",
    "bus-stop-wait",
    "folding-laundry",
    "balcony-plant",
    "washing-dishes",
    "fruit-stall",
    "sewing-a-button",
    "cleaning-glasses",
    "train-reading",
    "sweeping-the-floor",
    "umbrella-by-the-door",
    "phone-call-home",
    "shoe-shelf",
    "ironing-a-shirt",
    "packing-a-bag",
    "waiting-for-the-lift",
)
PAGES = ("index", "about", "privacy", *POSTS)

AI_CRAWLERS = (
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web",
    "PerplexityBot", "Google-Extended", "Googlebot", "Bingbot",
    "Applebot-Extended", "CCBot",
)


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


LABELS = read_json("content/interface.json")
CONTENT = {slug: read_json(f"content/{slug}.json") for slug in PAGES}
CONFIG = read_json("config.json")
ORIGIN = CONFIG["previewOrigin"].rstrip("/")
TEMPLATE = Template((ROOT / "page.html").read_text(encoding="utf-8"))
LASTMOD = max(
    date.fromtimestamp((ROOT / f"content/{slug}.json").stat().st_mtime).isoformat()
    for slug in PAGES
)
SITE_NAME = "Small Routines"


def page_url(slug, language):
    return f"{ORIGIN}/{language}/{slug}.html"


def root_url():
    return f"{ORIGIN}/"


def paragraphs(slug, index):
    return [p[index] for p in CONTENT[slug]["paragraphs"] if p[index] is not None]


def summarize(text, limit=160):
    text = " ".join(text.split())
    sentence = first_sentence(text)
    if len(sentence) <= limit + 40:
        return sentence
    if len(text) <= limit:
        return text
    # Cut at the last sentence end or space inside the limit.
    cut = text[:limit]
    for sep in ("。", ". ", "! ", "? "):
        pos = cut.rfind(sep)
        if pos > limit // 2:
            return cut[: pos + len(sep)].strip()
    pos = cut.rfind(" ")
    return (cut[:pos] if pos > 0 else cut).strip() + "…"


def description(slug, index):
    return summarize(paragraphs(slug, index)[0])


def alternates_for(slug, root_page=False):
    links = []
    for language in LANGUAGES:
        links.append((language, page_url(slug, language)))
    links.append(("x-default", root_url() if slug == "index" else page_url(slug, "en")))
    return links


def json_ld(slug, index, canonical):
    language = LANGUAGES[index]
    brand = CONTENT["index"]["title"][index]
    site_id = f"{ORIGIN}/#website"
    blog_id = f"{page_url('index', language)}#blog"
    if slug == "index":
        graph = [
            {
                "@type": "WebSite",
                "@id": site_id,
                "url": root_url(),
                "name": SITE_NAME,
                "alternateName": [CONTENT["index"]["title"][1], CONTENT["index"]["title"][2]],
                "description": CONTENT["index"]["paragraphs"][0][index],
                "inLanguage": [HTML_LANG[l] for l in LANGUAGES],
            },
            {
                "@type": "Blog",
                "@id": blog_id,
                "url": canonical,
                "name": brand,
                "description": CONTENT["index"]["paragraphs"][0][index],
                "inLanguage": HTML_LANG[language],
                "isPartOf": {"@id": site_id},
                "blogPost": [
                    {
                        "@type": "BlogPosting",
                        "headline": CONTENT[p]["title"][index],
                        "url": page_url(p, language),
                    }
                    for p in POSTS
                ],
            },
        ]
    elif CONTENT[slug].get("post"):
        graph = [
            {
                "@type": "BlogPosting",
                "@id": f"{canonical}#post",
                "headline": CONTENT[slug]["title"][index],
                "description": description(slug, index),
                "url": canonical,
                "mainEntityOfPage": canonical,
                "inLanguage": HTML_LANG[language],
                "articleBody": "\n\n".join(paragraphs(slug, index)),
                "isPartOf": {"@id": blog_id},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": LABELS["home"][index],
                     "item": page_url("index", language)},
                    {"@type": "ListItem", "position": 2, "name": CONTENT[slug]["title"][index],
                     "item": canonical},
                ],
            },
        ]
    else:
        graph = [
            {
                "@type": "WebPage",
                "@id": f"{canonical}#page",
                "name": CONTENT[slug]["title"][index],
                "description": description(slug, index),
                "url": canonical,
                "inLanguage": HTML_LANG[language],
                "isPartOf": {"@id": site_id},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": LABELS["home"][index],
                     "item": page_url("index", language)},
                    {"@type": "ListItem", "position": 2, "name": CONTENT[slug]["title"][index],
                     "item": canonical},
                ],
            },
        ]
    data = {"@context": "https://schema.org", "@graph": graph}
    text = json.dumps(data, ensure_ascii=False, indent=2)
    return text.replace("</", "<\\/")


def render_page(slug, index, root_page=False):
    language = LANGUAGES[index]
    page = CONTENT[slug]
    brand = CONTENT["index"]["title"]
    heading = brand if slug == "index" else page["title"]
    body = "\n".join(f"<p>{escape(p)}</p>" for p in paragraphs(slug, index))
    content = f"<h1>{escape(heading[index])}</h1>\n{body}"
    if page.get("post"):
        content = f"<article>\n{content}\n</article>"
    if slug == "index":
        items = "\n".join(
            f'<li><a href="{post}.html">{escape(CONTENT[post]["title"][index])}</a></li>'
            for post in POSTS
        )
        content += f'\n<h2>{escape(LABELS["posts"][index])}</h2>\n<ul>\n{items}\n</ul>'

    switches = []
    for alternate, name in zip(LANGUAGES, LANGUAGE_NAMES):
        current = ' aria-current="page"' if alternate == language else ""
        label = f'<span lang="{alternate}">{name}</span>'
        switches.append(
            f'<a href="../{alternate}/{slug}.html" hreflang="{alternate}"{current}>{label}</a>'
        )
    languages = f'<nav aria-label="{escape(LABELS["language"][index])}">{"".join(switches)}</nav>'
    footer = "<nav>" + "".join(
        f'<a href="{target}">{escape(LABELS[label][index])}</a>'
        for label, target in (
            ("home", "index.html"), ("about", "about.html"),
            ("privacy", "privacy.html"), ("rss", "rss.xml")
        )
    ) + "</nav>"

    canonical = root_url() if root_page else page_url(slug, language)
    alts = alternates_for(slug)
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{code}" href="{url}">' for code, url in alts
    )
    og_alternates = "\n".join(
        f'  <meta property="og:locale:alternate" content="{OG_LOCALE[l]}">'
        for l in LANGUAGES if l != language
    )
    title = escape(heading[index])
    og_title = title if slug == "index" else f"{title} · {escape(brand[index])}"
    return TEMPLATE.substitute(
        language=HTML_LANG[language], root="..", title=title if slug == "index" else og_title,
        feed_title=escape(LABELS["rss"][index]), brand=escape(brand[index]),
        languages=languages, content=content, footer=footer,
        description=escape(description(slug, index), quote=True),
        canonical=canonical, alternates=alternates, og_alternates=og_alternates,
        site_name=SITE_NAME, og_title=og_title,
        og_type="article" if page.get("post") else "website",
        og_locale=OG_LOCALE[language],
        jsonld=json_ld(slug, index, canonical),
    )


def render_feed(index):
    language = LANGUAGES[index]
    base = f"{ORIGIN}/{language}"
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = LABELS["rss"][index]
    ET.SubElement(channel, "link").text = f"{base}/index.html"
    ET.SubElement(channel, "description").text = CONTENT["index"]["paragraphs"][0][index]
    ET.SubElement(channel, "language").text = HTML_LANG[language]
    for slug in POSTS:
        post = CONTENT[slug]
        item = ET.SubElement(channel, "item")
        url = f"{base}/{slug}.html"
        ET.SubElement(item, "title").text = post["title"][index]
        ET.SubElement(item, "link").text = url
        ET.SubElement(item, "guid").text = url
        ET.SubElement(item, "description").text = "\n\n".join(paragraphs(slug, index))
    ET.indent(rss)
    return ET.tostring(rss, encoding="unicode", xml_declaration=True) + "\n"


def render_robots():
    lines = ["User-agent: *", "Allow: /", ""]
    for bot in AI_CRAWLERS:
        lines += [f"User-agent: {bot}", "Allow: /", ""]
    lines += [f"Sitemap: {ORIGIN}/sitemap.xml", ""]
    return "\n".join(lines)


def render_sitemap():
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    xhtml = "http://www.w3.org/1999/xhtml"
    ET.register_namespace("", ns)
    ET.register_namespace("xhtml", xhtml)
    urlset = ET.Element(f"{{{ns}}}urlset")

    def add(loc, slug):
        url = ET.SubElement(urlset, f"{{{ns}}}url")
        ET.SubElement(url, f"{{{ns}}}loc").text = loc
        ET.SubElement(url, f"{{{ns}}}lastmod").text = LASTMOD
        for code, href in alternates_for(slug):
            ET.SubElement(url, f"{{{xhtml}}}link", rel="alternate", hreflang=code, href=href)

    add(root_url(), "index")
    for language in LANGUAGES:
        for slug in PAGES:
            add(page_url(slug, language), slug)
    ET.indent(urlset)
    return ET.tostring(urlset, encoding="unicode", xml_declaration=True) + "\n"


def first_sentence(text):
    text = " ".join(text.split())
    m = re.search(r"[.!?](?=\s|$)|。", text)
    return text[: m.end()].strip() if m else text


def render_llms(full=False):
    out = [f"# {CONTENT['index']['title'][0]} / {CONTENT['index']['title'][2]}", ""]
    out += ["> " + " ".join(CONTENT["index"]["paragraphs"][0]), ""]
    out += [
        f"{SITE_NAME} is a personal blog of short notes about everyday routines, "
        "published in English, Simplified Chinese, and Thai. Each page is available in all three languages.",
        "",
        "## Pages",
        "",
    ]
    for slug in ("index", "about", "privacy"):
        name = "Home" if slug == "index" else CONTENT[slug]["title"][0]
        desc = " / ".join(CONTENT[slug]["paragraphs"][0])
        out.append(
            f"- [{name}]({page_url(slug, 'en')}) ([中文]({page_url(slug, 'zh')}), [ไทย]({page_url(slug, 'th')})): {desc}"
        )
    out += ["", "## Posts", ""]
    for slug in POSTS:
        t = CONTENT[slug]["title"]
        if full:
            desc = " ".join(paragraphs(slug, 0))
        else:
            desc = first_sentence(paragraphs(slug, 0)[0])
        out.append(
            f"- [{t[0]}]({page_url(slug, 'en')}) · [{t[1]}]({page_url(slug, 'zh')}) · [{t[2]}]({page_url(slug, 'th')}): {desc}"
        )
    out += ["", "## Feeds and files", ""]
    for language, name in zip(LANGUAGES, LANGUAGE_NAMES):
        out.append(f"- [RSS feed ({name})]({ORIGIN}/{language}/rss.xml)")
    out.append(f"- [Sitemap]({ORIGIN}/sitemap.xml)")
    if full:
        out += ["", "## Full text by language", ""]
        for index, language in enumerate(LANGUAGES):
            out += [f"### {LANGUAGE_NAMES[index]}", ""]
            for slug in ("about", "privacy", *POSTS):
                out += [f"#### [{CONTENT[slug]['title'][index]}]({page_url(slug, language)})", ""]
                out += [p + "\n" for p in paragraphs(slug, index)]
    return "\n".join(out).rstrip() + "\n"


def build():
    outputs = {"style.css": (ROOT / "style.css").read_text(encoding="utf-8")}
    # The root serves the English homepage with links resolved from its language directory.
    outputs["index.html"] = render_page("index", 0, root_page=True).replace(
        '<meta charset="utf-8">', '<meta charset="utf-8">\n  <base href="en/">', 1
    )
    for index, language in enumerate(LANGUAGES):
        for slug in PAGES:
            outputs[f"{language}/{slug}.html"] = render_page(slug, index)
        outputs[f"{language}/rss.xml"] = render_feed(index)
    outputs["robots.txt"] = render_robots()
    outputs["sitemap.xml"] = render_sitemap()
    outputs["llms.txt"] = render_llms(full=False)
    outputs["llms-full.txt"] = render_llms(full=True)
    outputs["CNAME"] = "smallroutines.com\n"
    outputs[".nojekyll"] = ""
    for name, contents in outputs.items():
        target = ROOT / "dist" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(contents, encoding="utf-8")
    print(f"Built {len(outputs)} files in dist/.")


if __name__ == "__main__":
    build()
