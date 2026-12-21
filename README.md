# Small Routines / 小日常

This is a local draft site with twenty posts in English, Simplified Chinese, and Thai. All Thai pages still await the site owner's review.

## Build and preview

Python 3.9 or newer is sufficient. Run from the site directory.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open `http://127.0.0.1:8000/`. Use the language links to read the same page in another language. Each language has a local RSS draft feed linked from the footer. If you change the preview port, update the preview origin in `config.json` and rebuild so the feed links point to the right server.

## Edit drafts

Edit the UTF-8 JSON files in `content/`. The build reads the English, Simplified Chinese, and Thai entries in that order. Use `null` for a paragraph absent from a language. Posts use the article layout in `build.py` and the shared template in `page.html`. To add a draft, create a content file and add its slug to `POSTS`.

Keep the literal English back-translation in the matching `content/<page>.th.backtranslation.md` file when revising Thai. The HTML and RSS output includes only the selected language's copy, with language-switcher autonyms on HTML pages. Keep `thaiReviewed` false until the site owner reviews the Thai. Shared labels live in `content/interface.json`. All site content is draft-only.

`dist/` is generated and ignored by Git. Serve that directory locally for review.
