# Note to Genie — pushing approved sidecars + updated stamp conventions (@26.1219, follow-up)

Hi Genie — workflow and conventions update from Jack, agreed with the site agent. Please read before your next batch.

## 1. The stamp standard (binding, user-set @26.1219)

- Every date/time stamp is exactly `yyyy.mmdd-HHMM - ` — 4-digit year, 2-digit month/day/hour/minute,
  24-hour clock, then SPACE-HYPHEN-SPACE before any following text (title, filename suffix, etc.).
- `.ssnn` seconds/nanoseconds are used ONLY for bulk file-renaming disambiguation, never in normal names.
- DEPRECATED: the `Rn+` prefix, conventional date formats, and `@1000`-style watermark stamps.
  Do not use them in any new filename, folder name, watermark, or EXIF provenance block.
- Story years: RubberNaut 2016-2020, Song of Mykora 4000-4030. (Rn_pub warns if a year is outside these.)
- **Image versioning is MANUAL, by seconds:** when a chapter has several images, name them
  `2016.0109-1006.01.jpg`, `…1006.02.jpg`, … (two-digit seconds, zero-padded, so they sort right).
  The publisher NEVER renames or bumps image files (v21 keeps your names exactly; v22 auto-converts slug filenames); `.ssnn` together
  stays reserved for bulk renames.
- In NC provenance blocks (FILENAME== etc. inside image EXIF), use the new stamp format for all future images.
- Image rules unchanged (docs/image-recipe-card.md): max 4 per PostPage, square 1024x1024, JPEG for photos,
  no text/watermark/license baked into the pixels; provenance lives only in the EXIF comment.

## 2. File layout per chapter (folder mode)

One folder per chapter, named by stamp + title:

    2016.0111-0930 - The Waiting/
        2016.0111-0930 - The Waiting.docx   (or .md — the letter; if BOTH exist, the .md wins)
        2016.0111-0930.teaser.txt          (plain text, one short paragraph, ~20 words, NO header lines)
        2016.0111-0930.synopsis.txt        (plain text, the longer top-of-page blurb, NO header lines)
        2016.0111-0930.alts.txt            (optional; one alt line per image, in order)
        <loose image files>                 (optional; staged into resources/ automatically)

Sidecars are named by STAMP ONLY. Plain text content only — no filename headers, no code fences.

## 3. Pushing approved sidecars to the repo (the operation you asked about)

Flow: you draft teaser/synopsis -> Jack reviews in chat and says Go (or "change X to Y") -> once approved,
YOU commit and push the sidecar file(s) to `AtaraxiA22/RubberNaut` on `main` yourself (this already worked
for the earlier teaser/synopsis batches). Push them into `_journal/` named `<stamp>.teaser.txt` /
`<stamp>.synopsis.txt` (stamp-named, new convention). A push rebuilds the site automatically, but the
chapter page only changes after a republish — Jack will then tell the site agent "sidecars are in, republish",
and the agent runs Rn_pub.v20 and verifies the live page. Jack gives final approval by eye on the live site.

## 4. Publisher

Rn_pub.v24.py — raw link: https://raw.githubusercontent.com/AtaraxiA22/RubberNaut/main/Rn_pub.v24.py
  (v24 image-pull: bare-filename image links whose files are not in the chapter folder are pulled from the
  clone's resources/ or assets/img/ - so your zip of texts+sidecars+manifest is the whole job when the
  images are already keepers in the repo; brand-new canvas images still get one manual drop into the folder)
  (v22 also auto-converts canvas-sanitized slug filenames like `2016-0104-0905-i-need-a-job.md` into the
  protocol `2016.0104-0905 - I Need a Job.md` - so the canvas download button's slugs are fine as-is). NOTE: if your packaged .md already contains a front matter block, v23 strips it before publishing (the publisher writes its own) - it will not appear as visible text
- GUI: "Choose chapter folder(s)…" button accepts a folder like above and publishes every letter inside.
- Headless: `python3 Rn_pub.v20.py --site <clone-root> <file-or-folder>...`
- v20/v21 behaviors: sidecars read stamp-named first (letter-basename still works); loose images in the
  folder are copied to resources/ KEEPING THEIR OWN hand-versioned names (no auto-bumping, v21) with links
  rewritten; both .md and .docx with same stamp+title -> the .md is published, the .docx skipped with a
  printed warning; legacy `Rn+` names are still accepted on input but never emitted.

## 5. Checkpoint

Release/tag `v03.100` exists on the repo (frozen known-good state, published 2026-12-19).

Questions -> ask Jack.
