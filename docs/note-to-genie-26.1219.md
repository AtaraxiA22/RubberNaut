# Note to Genie (Taggerist) — FYI, @26.1219 — prepared for Jack to paste

FYI from today's RubberNaut site work (Jack via the site agent):

- **rubbernaut.com is live.** Custom domain on GitHub Pages with HTTPS enforced. NameCheap DNS: four apex A records to the GitHub Pages IPs (185.199.108-111.153), www CNAME to ataraxia22.github.io., plus Google's verification TXT. The old ataraxia22.github.io/RubberNaut address still forwards automatically, so old links keep working. Site config is now url https://rubbernaut.com with baseurl "" (root-level URLs). Site version v03.84+, currently v03.93.
- **Hub page is the site root.** rubbernaut.com/ now shows the two-row hub (Journal + Manifesto). The journal title page moved to /title.html; the old /home.html and /hub.html addresses redirect to /. The hub's Journal row links to the title page first.
- **SEO basics are in.** Canonical tag on every page, Open Graph/Twitter link-preview cards (card image is a JPEG: /assets/img/og-card.jpg), auto-generated /sitemap.xml (new chapters appear automatically) + /robots.txt, noindex on redirect stubs, h2 headings on the hub, JSON-LD structured data (WebSite / BlogPosting by AtaraxiA), and an RSS feed at /feed.xml. Google Search Console: domain property verified, sitemap submitted — 22 pages, status Success.
- **Images: recipe-card rules unchanged** — max 4 per PostPage, square 1024x1024, JPEG for photos, NO text/watermark/license baked into the image; provenance lives in the EXIF comment on your side. Note: the "Almost a Week" image was re-encoded from a 1.5MB PNG to a 190KB JPEG today and its EXIF provenance block (FILENAME_NC etc.) was preserved in the new file — verified present in the served bytes.
- **Stamp standard (NEW, user-set @26.1219):** every date/time stamp is exactly `yyyy.mmdd-HHMM - ` (space-hyphen-space; `.ssnn` only for bulk file renames). `Rn+`, conventional date formats, and `@1000`-style watermark stamps are DEPRECATED. Story years: RubberNaut 2016-2020, Song of Mykora 4000-4030. Please use the new stamp format in NC provenance blocks (FILENAME== etc.) for all future images. The site repo was de-prefixed at v03.100 and the publisher is now:
- **Publisher is now Rn_pub.v19.py** (raw link: https://raw.githubusercontent.com/AtaraxiA22/RubberNaut/main/Rn_pub.v19.py — accepts legacy Rn+ inputs but never emits the prefix; warns on out-of-range story years). All 12 current chapters carry teaser:/synopsis: front matter from the sidecars. Since your last look: .md sources accepted as-is (v13+); .md image links auto-repaired (v14-v16: unescape, percent-encode, and now the baseurl prefix is empty since the domain switch); site-relative image links in .md become the TOC thumbnail + PostPage thumbs strip via image:/images: front matter (v17); v18: already percent-encoded image URLs are no longer double-encoded (%2520 bug fixed).

**IMPORTANT for future PostPages — give each journal page a synopsis/teaser (SEO):**
Each PostPage should carry a short ~20-word teaser so Google shows a per-page snippet in search results instead of the generic site description:

- Put it in a sidecar file named exactly like the source file minus its extension, sitting next to the .docx/.md: e.g. `Rn+2016.0109-1701 - The Five O'Clock Bell.teaser.txt` (and/or `.synopsis.txt`). Rn_pub.v19 reads these automatically and writes them into the PostPage front matter as `teaser:` / `synopsis:`.
- `teaser:` shows under the title in the Table of Contents AND becomes the page's meta description — that meta description is what Google uses as the search-result snippet, so this is the main per-page SEO lever.
- `synopsis:` shows as a blockquote at the top of the PostPage itself (nice for readers, neutral for SEO).
- Without a teaser, every chapter falls back to the site-wide description in Google results — weaker rankings for chapter-specific searches.
- Keep teasers factual and ~20 words, no big spoilers; the adult rating is already handled site-wide by the RTA meta label, so don't put age text in teasers.

Anything unclear, ask Jack.
