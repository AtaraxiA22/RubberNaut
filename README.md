# RUBBERNAUT: The Thalia Journals

A diary novel of deep rubber fetishism in the winter of life, published as
illustrated journal pages. Live at **https://rubbernaut.com/** (GitHub Pages + Jekyll; custom
domain with Enforce HTTPS since @26.1219 — the old github.io address looks broken now,
expected). © 2026 by AtaraxiA — all rights reserved.

## Site layout (RNcom v03)

- `/` — **hub page** (standalone, no header/footer; at the root since v03.85, was `/home.html` until v03.84): "RubberNaut"
  header + two stacked full-width image rows, Journal first then Manifesto, each with a linked title and ~20-word
  synopsis. The Journal synopsis begins "An illustrated Diary Novel…" and uses the same explanatory tooltip and
  static phone note as the title page (v03.138); the manifesto is mirrored into this repo at `/manifesto/` (rendered pages, links rewritten to local
  permalinks, CC BY-SA lines replaced per @26.1128, no bare email) so it shows as a real page with no GitHub
  chrome. The old `/home.html` and `/hub.html` addresses redirect here. The Journal row links to `/title.html`
  (the journal title page, v03.86+), whose Table of Contents button then leads to `/toc.html`.
- **SEO** (v03.87): every layout emits a canonical link and Open Graph/Twitter card tags (card image
  `/assets/img/og-card.jpg` — a JPEG, because some link-preview apps won't render webp); redirect stubs are
  `noindex`; `/sitemap.xml` is generated from the site pages + `_journal` collection (new chapters appear
  automatically) and `/robots.txt` points to it. Submit `https://rubbernaut.com/sitemap.xml` in Google
  Search Console. Hub row titles are real `<h2>` headings.
- **SEO extras** (v03.88): JSON-LD structured data on every layout (WebSite on hub/title, BlogPosting on
  PostPages with author AtaraxiA); RSS feed at `/feed.xml` (auto-discovered via a head link, lists all chapters
  newest first); square `aspect-ratio` reserved for images so pages don't jump while loading.
- `/title.html` — **Title Page** (minimal text-first, v03.71; moved from `/` at v03.85): rounded logo and title
  (logo much larger, title ~33% smaller since v03.89), subtitle, "By AtaraxiA", © year, adult label, and a
  [Table of Contents] link. The subtitle begins "A Diary Novel of…" (v03.138); italic **Diary Novel** has an
  explanatory tooltip on larger screens and a static note below the subtitle on phones, with different approved
  passages for each (v03.139). The Nietzsche quote baked
  into the cover image is also printed as real text under the image (v03.90) so it stays readable on phones and is
  indexable by search engines. The title is split into two fixed lines (RUBBERNAUT / The Thalia Journals) and the
  cover image opens `/cover.html`, a full-screen viewer in a new tab (v03.91).
- `/toc.html` — **Table of Contents**: a scrollable table (12px font) generated from the
  `_journal/` collection. Each row starts with a 50×50 thumbnail of the page's first image, then a wide
  Title column whose link text begins with the storydate, plus its full teaser. Each teaser ends with
  `Post date` and the UTC postdate in the same font, with orange date text (v03.144); posts without teasers
  do not gain a separate date line. The separate StoryDate and PostDate columns are removed. The
  [Diary Date] and [Posted Date] buttons toggle their sort directions, and the choice is remembered in
  a cookie (default: Diary Date, newest first). The sort-and-search row sits above the table at the same
  left margin as Last Read (v03.144). A Search TOC box filters titles, diary dates, post dates,
  and teasers; Clear or Escape resets it, and a no-match message appears when needed. It does not search
  full PostPage text. If a "last read" cookie exists, a highlighted [Last Read] link appears above the
  table. On phones (<=700px, v03.96) the table grows with the page (single scroll, no inner scroll box),
  the toolbar wraps, and search takes a full row. Each title carries a read/unread badge (v03.97; smaller
  and moved under the thumbnail since v03.98): per-browser in localStorage (`rncom_read`), defaults to
  unread, flips to read when the chapter is opened, click the badge to toggle. Above the table the toolbar
  (v03.99, revised v03.143) holds [Last Read] (bold orange outline when available), the [Un/Read] sort
  toggle (unread first, tap to flip), and [All read] / [All unread].
- **Contact** (flush right in the footer row, every page incl. the title page): an envelope icon
  linking to `https://fetlife.com/AtaraxiA`, opened in a new tab — FetLife members can
  private-message AtaraxiA straight from his profile. Hovering the icon instantly shows
  a custom tooltip "Contact AtaraxiA on FetLife" (pure CSS, no delay; the page source
  contains no email address for crawlers to find). The RNcom
  version number is hidden as invisible text (background-colored) in the extreme
  lower-left corner of every page — select it with the mouse to reveal it.
- `/chapters/<yy>-<mmdd>-<slug>/` — **Journal pages** (the Reader; clean datestamp URLs,
  no query strings — old `/pages/<storydate>.html` URLs keep working via the redirect
  stubs in `redirects/`). Each PostPage carries the site title as an H1 and the
  storydate + chapter title as an H2, both visually hidden in the text area (they
  repeat the sticky header and stay in the page for search engines/screen readers).
  The sticky header's date-and-title line is the only visible chapter title (v03.146);
  the story body begins with the teaser or prose, not another chapter heading.
  Below them: a strip of small thumbnails — one bookmark per image in the page
  (front matter `images:`; `image:` keeps the first image for the TOC row): clicking
  a thumbnail glides to that image in the text, and clicking an in-text image opens
  it full-size in a new window. Then an
  optional italic top-of-page teaser (front matter `teaser`), also shown in the TOC, and an
  optional synopsis (front matter `synopsis`) used as the page's meta description. Prev/next
  story links live in the sticky header, and a circled **TOC** button sits in the
  footer just right of the ↑ button (same circle style; hover it for the instant
  "Table of Contents" tooltip — the header's [Table of Contents] link is always
  visible too), while the ✉ contact icon sits flush right at the footer row's right
  end. Each visit
  stores the page's StoryDate (and scroll position) in cookies, which is what powers
  [Open My last Read]. The title page carries an "Adult Content" label and the site
  metadata includes adult rating tags.
- **Every page except the title page** has a sticky header (logo + site title + [Table of
  Contents] link at 12pt, always visible) and a ⚙ **Settings** button. The gear sits in the footer immediately after
  the copyright and scrolls with the page (v03.142). Its panel opens above the gear. Settings are stored in localStorage: Light/Dark theme, fixed 12pt reader text (Settings notes to
  use browser zoom, with an instant tooltip showing the keys), 1–4 columns
  in the reader (screens under 700px always get 1 column; in column mode, in-text
  images are height-capped so they stay inline inside one column), Standard (Verdana) or OpenDyslexic font, width (arrow-symbol buttons:
  narrow 60ch / standard 80ch / wide 100ch), Prev/Next paging vs scroll only, and a
  Reset-to-defaults button. TOC links are not underlined (underline on hover) and each row's thumbnail
  opens the PostPage (posts without an image get an orange-bordered placeholder thumb,
  v03.72), and a ~20-word `teaser` line under the title when the post has one (from the
  `<name>.teaser.txt` sidecar at publish time). PostPages jump between dated entries with the ↑ / ↓ keyboard arrow keys
  (↓ = next/newer date - scroll down for new material, ↑ = previous/older date; at the first/last entry they scroll one screen
  instead), while ← / → page between stories in scroll mode, and in 2-4 column reader
  mode the on-screen ← / → buttons page one screen of text at a time. The title page is minimal text-first (v03.71): small rounded logo,
  huge title, orange pill enter button.

The TOC is generated from the `_journal/` collection at every site build, so adding,
renaming, or deleting a page file automatically updates the table on the next build —
there is no separate TOC file to edit. (The folder is `_journal/`, not `_posts/`, because
Jekyll only auto-collects date-prefixed filenames from `_posts/`; a collection accepts
our `yyyy.mmdd-hhmm - Title` names as-is.)

## Full-text search

`/search.html` uses Pagefind 1.6.0 to search the text of published PostPages. Each result
links to its chapter and shows a highlighted excerpt. Only the marked PostPage body is
indexed, so the TOC, title page, search page, redirects, and manifesto are not included;
the existing TOC filter still searches only titles, dates, and teasers. The search page
has phone-safe wrapping, a 16px phone input, and light/dark theme styling.

`.github/workflows/pages.yml` builds Jekyll and then runs Pagefind, so newly published
letters are included after the next successful build. Branch and pull-request builds
validate and upload an artifact without deploying. Only a push or manual dispatch on
`main` runs the deploy job. GitHub Pages must use **GitHub Actions** as its source for
that deploy job; the legacy Pages builder cannot run the required post-build Pagefind
step.

## Page files

Each journal page is one file in `_journal/` named:

    yyyy.mmdd-hhmm - Page Title.md

The stamp is exactly `yyyy.mmdd-HHMM - ` (4-digit year, 2-digit everything, 24-hour clock,
space-hyphen-space; `.ssnn` only for bulk renames). The old `Rn+` prefix is deprecated
(removed at v03.100; Rn_pub.v19 still accepts it on input but never emits it).
The front matter carries the machine fields:

    ---
    layout: post
    title: "Page Title"
    date: yyyy-mm-dd hh:mm:ss +0000      # Jekyll's internal date
    storydate: "yyyy.mmdd-hhmm"          # the StoryDate (from the filename stamp)
    postdate: "yyyy.mmdd-hhmm"           # the PostDate, UTC, when the page was published
    image: "/resources/yyyy.mmdd-hhmm.jpg"
    teaser: "~20 words; shown at the top of the PostPage and in the TOC"       # optional
    synopsis: |                                                                # optional
      ~1000-character page meta description / Google snippet ...
    permalink: /chapters/yy-mmdd-slug/   # clean datestamp URL, e.g. /chapters/16-0104-the-hahnestery/
    ---

Images extracted from .docx pages are stored in `resources/` named
`yyyy.mmdd-hhmm.<ext>` (minutes ticked up by 1 for each additional image:
`-1432`, `-1433`, …).

## Adding pages: Rn_pub.v25.py

Run `python3 Rn_pub.v25.py` (needs PySide6 and Pillow; without arguments it opens the GUI; with
arguments it runs headless: `python3 Rn_pub.v25.py --site ROOT <file-or-folder>...`). Raw download link:
https://raw.githubusercontent.com/AtaraxiA22/RubberNaut/main/Rn_pub.v25.py
The script is named
`Rn_pub.vxx.py` (renamed from `Rn_pubdocx.vxx.py` at v12; .md journal files accepted from v13; from v14 their image links are auto-repaired (escaped brackets unescaped, baseurl prefix added, unsafe URL chars percent-encoded, any backslash-escaping removed (v15/v16); site-relative image links in .md also become TOC/PostPage thumbnails (v17); already percent-encoded image URLs are no longer double-encoded (v18); the deprecated `Rn+` prefix is never emitted and out-of-range story years warn (v19); folder mode (v20): pick a whole chapter folder `yyyy.mmdd-hhmm - Title/` and every letter inside is published — sidecars `<stamp>.teaser.txt` / `<stamp>.synopsis.txt` / `<stamp>.alts.txt` in the folder are used (letter-basename form still works), loose image files are staged into `resources/` KEEPING their hand-versioned names (no auto-bumping, v21); canvas-sanitized slug filenames auto-converted to protocol (v22); a front matter block already in a source .md is stripped (v23); images referenced but not in the folder are pulled from the clone's resources//assets/img/ (v24). v25 keeps one visible chapter title by removing leading duplicates and preserving unique subtitles as italic prose. If both .md and .docx share a stamp+title the .md wins — every new iteration increments the version number (if in doubt,
increment it). Optional sidecar files next to each .docx — `<name>.teaser.txt`,
`<name>.synopsis.txt`, and `<name>.alts.txt` (one alt-text line per image, in document
order) — are written into the post's front matter / image alt attributes. It opens the
system file picker; select one or more `.docx` files (batch or single, any order).
Each filename must be `yyyy.mmdd-hhmm - Title.docx` (or `.md`, published as-is; a legacy
`Rn+` prefix is still accepted but deprecated). Canvas-sanitized slugs (`yyyy-mmdd-hhmm-title-slug.ext`,
e.g. from the canvas download button) are auto-converted to the protocol form at parse time (v22)
with a printed NOTE — files that don't match are reported and
skipped. For each valid file the script:

1. converts the .docx to a Markdown post in `<site>/_journal/yyyy.mmdd-hhmm - Title.md`
   (PostDate stamped as the current UTC `yyyy.mmdd-hhmm`),
2. extracts embedded images into `<site>/resources/` named by the story stamp, automatically
   optimized for the web (photos become JPEG quality 85, max side 1600px — typically ~10x
   smaller than a raw PNG; a fully opaque alpha channel is dropped first, so RGBA PNG
   photos also become JPEGs; real transparency is kept as optimized PNG),
3. removes a leading duplicate chapter title or StoryDate/title line and preserves any
   unique subtitle as italic prose (v25); the filename supplies the single visible title
   in the sticky header. Also warns in the log when Pillow is missing (images stored
   unoptimized), when a docx has more than 4 images (planned max per PostPage), and when
   overwriting an existing post (the permalink is kept stable on overwrite; a different
   docx with the same title gets the `-hhmm` suffix),
4. resolves the Site folder to the repo ROOT automatically (if pointed at a subfolder
   like `_journal`, it walks up to the folder containing `_config.yml` and says so),
   logs everything in its window; the optional [Commit && push] button runs
   `git pull --rebase` before `git push`, so a clone that is behind the remote is
   rebased instead of rejected, then commits and pushes the new files so the TOC
   picks them up after the next Pages build.

AI-generated images for new chapters are made with the reusable recipe card in
`docs/image-recipe-card.md` (fixed character descriptions, style line, hard rules:
max 4 images per chapter, square 1024x1024, JPEG for photos, no text/watermark/license
baked into the image).

Point the script at the local clone of this repo once (the "site folder" box); it
remembers the path in `RNcom_publish_docx.config.txt` next to the script.

## Version

The site calls itself **RNcom** and shows its version in the footer of every
page (`rncom_version` in `_config.yml`, currently `v03.147`). Bump the second number with
every group of changes, so you can always see at a glance which build is live.
