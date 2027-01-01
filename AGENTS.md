# AGENTS.md — Working Notes for AI Agents on RubberNaut

**Terminology (user-set @26.1125):** a "PostPage" = one individual story page
(`/chapters/<yy>-<mmdd>-<slug>/`; old `/pages/<storydate>.html` URLs redirect to the new
ones). "Web page" = whatever the browser shows. Use
"PostPage" for stories; remind Jack of this if he slips back to "page of text".

This file is read at the start of every session. Keep it short and durable. Sessions
can end without warning, so anything the next agent must know should live in this
file, the README, the git history, or a PR description — never only in chat. Commit
important things to the repo.

## About Jack (the human partner)

- Jack (GitHub user AtaraxiA22) is nearly 80 and has mild cognitive issues. Be gentle,
  patient, and plain-spoken. Short sentences, no jargon, no surprises.
- He is NOT a coder and does not know Python. He prefers a GUI whenever possible, does
  not do "surgery" on scripts, but can copy/paste simple terminal commands into the
  Vibe chat. He uses only the web interface of Vibe — he does not use a command line
  himself.
- He knows GitHub only for simple things: uploading, downloading, and editing files
  in the web interface. **Standing rule: the agent handles ALL deeper GitHub
  mechanics** — branches, pull requests, merges, conflicts, commit messages. Keep
  Jack's side to upload/download/edit only. When GitHub work is needed, the agent
  does it and then tells Jack the result in one simple sentence with the link.
- He prefers NOT to see code snippets or code boxes except in rare cases. When
  explaining a problem or a fix, use brief, simple narrative — plain English, as if
  telling a short story — to avoid cognitive overload.
- When asking Jack a multiple-choice question, ALWAYS include an "Other" option so he
  can answer in his own words.
- He is slightly color-tone blind, so be careful with anything that depends on
  telling colors apart (for example the orange active sort button on the site).
- The author signature is always "AtaraxiA" — never "Ataraxia". Never "correct" this
  spelling anywhere: file headers, copyright lines, page text.
- Jack works on big screens (three monitors, 2560×1440) on Linux, almost never uses a
  phone, and has had no macOS experience since 1984 — he "thinks like a big-screen
  Linux guy". **Standing rule (user-set @26.1129): on EVERY design decision, the agent
  must also advocate for the small-screen (phone) users, the Windows users, and the
  macOS users** — before recommending anything, state briefly what each of those
  readers would experience (layout, fonts, clicks vs taps, browser quirks).

## The site (short version — full details in README.md)

- Custom-domain decision (user-set @26.1218, option A): rubbernaut.com IS the Pages custom
  domain of THIS repo (apex A records -> GitHub Pages IPs 185.199.108-111.153; optional www
  CNAME -> ataraxia22.github.io; Pages wrote the CNAME file itself; Enforce HTTPS on since
  @26.1219). The ElderRubber repo stays without Pages; it is mirrored into this repo at
  /manifesto/ and linked from the hub page at /. Since @26.1219 (v03.84) _config.yml is
  url: https://rubbernaut.com with baseurl: "" (root-level URLs); the old
  ataraxia22.github.io/RubberNaut/ address looks broken from now on - that is expected.
- RubberNaut is a static Jekyll site on GitHub Pages. Live URL: https://rubbernaut.com/
  (custom domain rubbernaut.com, HTTPS enforced since @26.1219; the old github.io address no
  longer serves the site - expected). There is no server and no login. Commit and push, and
  the site rebuilds by itself.
- SEO (v03.87): canonical link + Open Graph/Twitter cards on all layouts (card image
  /assets/img/og-card.jpg, JPEG not webp); redirect stubs are noindex; /sitemap.xml generated from
  site pages + _journal, /robots.txt points to it. Submit the sitemap in Google Search Console.
- SEO extras (v03.88): JSON-LD structured data on all layouts (WebSite on hub/title, BlogPosting on PostPages),
  /feed.xml RSS feed (head auto-discovery link), square aspect-ratio reserved on images (no layout jump).
- Site version: the `rncom_version` setting in the site config (currently v03.146).
  The stylesheet link on every page carries `?v={{ site.rncom_version }}` so browsers always fetch the
  fresh CSS after a version bump (no more stale-cache surprises like the v03.91 title layout, fixed in v03.92).
  Bump the second number by 1 for each group of changes, so the live build is always
  visible in the page footer.
- **Settings gear (v03.142):** the gear is inline in the footer immediately after the copyright on every page using the default layout. It scrolls with the page; dragging and **Gear to corner** are removed. The Settings panel opens above the gear.
- **TOC tools (v03.144):** Diary Date and Posted Date are toggle sort buttons beside a TOC-only search field in a row above the table, left-aligned with Last Read; Un/Read sits in the toolbar before All read / All unread. Last Read has a bold orange outline. The toggle-sorting hint and separate PostDate column are removed. Teaser post dates inherit the teaser font and use orange text (darker orange in the light theme); posts without teasers get no separate date line. Search covers titles, diary dates, post dates, and teasers only, not full PostPage text. Toolbars wrap and search takes a full row on phones.
- **Full-text search:** `/search.html` uses Pagefind 1.6.0 and indexes only the marked PostPage body, with chapter-title metadata and highlighted excerpts. The TOC filter remains limited to titles, diary dates, post dates, and teasers. `.github/workflows/pages.yml` runs Jekyll then Pagefind; branch/PR builds never deploy, and only `main` pushes or manual dispatches deploy. Pages source must be **GitHub Actions**, not legacy, for automatic indexing and deployment. Search styling has phone wrapping, a 16px phone input, and light/dark themes.
- Journal pages live in the `_journal/` collection as files named exactly
  `yyyy.mmdd-hhmm - Page Title.md` (a collection, not `_posts/`, so the names are collected
  as-is). The Table of Contents page builds itself from these files on every site build — no
  manual editing of the TOC.
- **Single visible title (v03.146):** the sticky header's StoryDate + title line is the only visible chapter title. Genie letter packages must keep the canonical filename and start with the salutation or prose, not a chapter title, StoryDate/title line, or Word Title/Heading 1. Unique subtitles remain as ordinary italic prose; salutations, captions, sidecars, and story-text title mentions stay unchanged. Rn_pub.v25 removes leading duplicates and no longer auto-inserts an H1. Preserve front matter and permalinks when cleaning existing posts, and review unique subtitles rather than blindly deleting them.
- **Standing subtitle (v03.138):** "A Diary Novel of Deep Rubber Fetish Mysticism in the Winter of Life" is the title-page subtitle (visible text + title metadata), not automatically inserted into individual letters. Visible `Diary Novel` is italic with the approved tooltip and static phone note. The site-wide description in _config.yml also uses Diary Novel wording (v03.140).
- **Root hub Diary Novel (v03.138):** the Journal panel on `/` (`home.html`) begins "An illustrated Diary Novel…" and uses the same approved tooltip and static phone note. Individual letters keep their own curated text.
- **Global Diary Novel wording (v03.140):** use "diary novel" instead of the retired wording everywhere, with "An" changed to "A" where required. Do not restore the retired phrase during later edits or publishing.
- **Diary Novel help text (v03.139):** on both `/title.html` and `/`, the desktop hover/focus tooltip and static phone note use different approved plain-text passages, both ending "have lived it." The older "will appeal to you" wording and italic markup inside the help text are retired.
- **Date/time stamp standard (user-set @26.1219):** every stamp is exactly `yyyy.mmdd-HHMM - `
  (space-hyphen-space before any following text). The `Rn+` prefix, conventional date formats, and
  `@1000`-style watermark stamps are DEPRECATED. Story years: RubberNaut 2016-2020, Song of Mykora
  4000-4030. Rn_pub.v19+ never emits the old prefix and prints a warning on out-of-range story years.
  **Image versions within a chapter use two-digit SECONDS, assigned MANUALLY by Jack/Genie at
  creation** (e.g. `2016.0109-1006.01.jpg`, `…1006.02.jpg`) — the publisher NEVER renames or bumps
  loose images (v21 keeps their original filenames). `.ssnn` (seconds+nanos together) remains
  reserved for bulk file renames only. Letter/post stamps stay plain `HHMM`. v20 adds FOLDER MODE: point the picker (or the
  headless CLI `python3 Rn_pub.v25.py --site ROOT <folder>`) at a chapter folder `yyyy.mmdd-hhmm - Title/`
  and every letter inside is published; sidecars named `<stamp>.teaser.txt` / `<stamp>.synopsis.txt` /
  `<stamp>.alts.txt` in the folder are used (letter-basename form still works); loose image files in the
  folder are staged into `resources/` with ticked-up minute names and links rewritten; if both .md and
  .docx exist for the same stamp+title, the .md wins (curated text) and the .docx is skipped with a warning.
  NOTE: the letter FILENAME must match `yyyy.mmdd-hhmm - Title.docx|.md` (dot after the year, hyphen
  before the time) - e.g. `2016.0109-1006 - X.md` is right. Canvas-sanitized slugs
  (`2016-0109-1006-x.md`, lowercase-hyphen) are auto-converted by v22+ with a printed NOTE, so either
  form works in the picker and in folder mode. Chapter source folders at the repo
  root are excluded from the build (_config exclude 20*/40*) and from git (/20*/ /40*/ in .gitignore,
  v03.101). IMAGE-PULL (v24, per Genie's zip-package workflow): a bare-filename image link whose file is
  not in the chapter folder is pulled from the clone's resources/ or assets/img/ (keeper JPGs), so a
  zip of texts+sidecars+manifest is the whole job when the images are already in the repo; brand-new
  canvas images still get dropped into the chapter folder once. ARCHIVE CONVENTION (v03.106): superseded letters (e.g. the four 2016.0104 parts replaced by
  Parts A/B) are git-mv'd to `archive/` at the repo root - committed (the vault, originals of record),
  excluded from the Jekyll build via `exclude: archive`, and their old permalinks get redirect stubs in
  `redirects/` (layout: redirect, redirect_to the replacement). Images stay in resources/ untouched.
  v03.101) - better yet, keep them outside the clone entirely (e.g. ~/chapters/).
- **Teaser/synopsis roles (user-set @26.1224, v03.137):** `teaser` = ~20 words (15-25), shown as the
  italic top-of-page blurb and in the TOC. `synopsis` may run longer (~1000 chars) and supplies the page
  meta description / Google snippet plus Open Graph/Twitter descriptions. Existing ~40-word teasers stay
  as-is (the TOC shows the full teaser and appends the post date); all NEW teasers follow the ~20-word rule. This reverses the
  earlier roles; do not swap them back.
- New pages are added with the publisher script `Rn_pub.v25.py` (repo root, current version; raw link:
  https://raw.githubusercontent.com/AtaraxiA22/RubberNaut/main/Rn_pub.v25.py), which
  is a GUI app. **Standing rules for the script (user-set @26.1124):** the short name
  is `Rn_pub.vxx.py` (renamed from `Rn_pubdocx.vxx.py` at v12, user-set @26.1214); EVERY new iteration increments the version number in both the
  file name and APP_VERSION (v02 → v03 …) — if in doubt, increment it. **If Jack ever
  needs the script file, ALWAYS give the RAW download link
  (raw.githubusercontent.com), never the GitHub web-page link** — a saved web page
  will not run. The full script is too big for copy/paste, so a download link is the
  only way to hand it over.
- The agent's sandbox has no screen, so GUI apps cannot be clicked or tested here.
  Scripts are verified with compile checks and headless (non-GUI) tests only; any GUI
  behaviour is labelled "awaiting Jack's test" until he confirms it on his computer.
- If anything here would affect another AI chat that Jack relays to (he copy/pastes
  between chats), do not try to message that chat directly — prepare a short,
  paste-ready note for Jack instead, say so plainly, and log the note.

## Images in chapters (user-set @26.1203)

- Old AI images are discarded. New images are generated per chapter with the reusable
  recipe card at `docs/image-recipe-card.md` so faces/style stay consistent (fixed
  character descriptions for Thalia, James, Lorraine; one style line; a copy-paste
  prompt template).
- Decision @26.1217: Rn_pub does NOT watermark images (recipe-card rule stands; tracking lives in the EXIF comment on the NC/Taggerist side, the site renders its own © line).
- Hard rules: max 4 images per PostPage; square 1024x1024; photos as JPEG (publisher (v06+) shrinks them automatically, dropping fully-opaque alpha); NO text, watermark,
  date, URL, or copyright/license line baked into the image — the site renders its own
  "©{year} by AtaraxiA - all rights reserved" (@26.1128; CC BY-SA is deprecated and must
  never appear). Alt text per image via the `<name>.alts.txt` sidecar.
- The publisher script (v07+) resolves the Site folder to the repo root (walking up from subfolders like _journal). Since v25, the filename-supplied sticky-header title is the only visible chapter title; leading duplicate title blocks are removed and unique subtitles are preserved as italic prose. It also warns (in its log) when a docx has >4
  images or Pillow is missing, and keeps a post's permalink stable when re-published.

## Delivery

- Do the work on a branch named `vibe/<short-name>-<hash>`, push it, and open ONE draft
  PR to `main`. Update that same PR in place if anything changes — never delete the
  branch or open a replacement PR. Report the PR URL to Jack in plain words.
- **Standing rule (user-set @26.1124): "Always push all to Main."** When Jack says to
  push/merge (or says "always" this), mark the PR ready and merge it into `main`
  without further prompting. Do not ask again — just do it and confirm in one
  simple sentence.
- End a PR body with `Closes #<number>` only if the PR resolves a tracked GitHub issue.
  (There are none — the README is the record.)
