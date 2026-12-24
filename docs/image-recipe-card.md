# Image Recipe Card — RubberNaut chapters

One page to reuse for EVERY AI-generated image, so the faces and style stay
consistent from chapter to chapter. Jack generates the images himself (NC account,
1 image = 1 credit; at the 4-per-chapter limit, thousands of credits last a very
long time). Old images are ignored — only images made with this card go into a .docx.

## 1. The cast (never changes — paste this into every prompt)

- **Thalia Koster** — woman, about 50, silver-gray hair in a frayed ponytail, weary
  eyes, gray jacket over a white shirt, blue jeans, carrying a duffel bag.
- **James Hahn** — man, early 70s, silver hair in a ponytail, full gray beard,
  scarred back of one hand, blue jacket over a vintage Moody Blues t-shirt.
- **Lorraine Hahn** — woman, late 60s-70s, gray hair, glasses, brown jacket,
  always seated in a wheelchair.

Recurring places and props: the Thorpton public library; the Hahnestery (a house deep
in rainforest, stone fireplace with "TO THINE OWN SELF BE TRUE" over it, wooden deck
overlooking a waterfall); James's ancient forest-green Toyota pickup truck.

## 2. The style line (edit once, then keep it)

Photorealistic, soft overcast Pacific-Northwest daylight, muted natural colors,
square 1024x1024.

## 3. Hard rules (these protect the site)

1. **Maximum 4 images per chapter** (PostPage). The publisher warns if there are more.
2. Save photos as **JPEG**, not PNG. (The publisher also shrinks images automatically
   when Pillow is installed — v06 even converts PNG photos with a useless fully-opaque
   alpha channel.)
3. **No text of any kind baked into the image** — and note (decision @26.1217): Rn_pub will NEVER add a watermark; images stay pixel-clean. Provenance/tracking for the NC/Taggerist side lives in the JPEG EXIF comment, not in pixels; the site renders its own copyright line at view time. — no captions, no dates, no URLs, no
   watermarks, no signatures, and NO copyright or license line. The site adds its own
   "© year by AtaraxiA - all rights reserved" line when the page is rendered. The old
   "Creative Commons BY-SA" wording is deprecated and must never appear, in images
   or anywhere else (@26.1128).
4. Give every image a one-line plain description (alt text) for screen readers — put
   them in a sidecar file `<docxname>.alts.txt`, one line per image in the same order
   as the images appear in the document.

## 4. Copy-paste prompt template for NC

Fill in the SCENE bracket, keep everything else:

    Photorealistic illustration, soft overcast Pacific-Northwest daylight, muted
    natural colors, square 1024x1024.
    Characters (keep their faces exactly as described): [paste the cast section above;
    include only the characters in this scene, described the same way every time].
    Scene: [one or two sentences describing what is happening, where, and what the
    characters are doing].
    Negative prompt: text, words, letters, watermark, logo, signature, date, URL,
    copyright, license notice, frame, border.

## 5. Workflow per chapter

1. Name the file exactly `yyyy.mmdd-hhmm - Title.docx` — stamp format `yyyy.mmdd-HHMM - `
   (the old `Rn+` prefix is deprecated). A canvas-sanitized slug (`yyyy-mmdd-hhmm-title-slug.md`) is also accepted - v22 auto-converts it to the protocol form.
2. Optionally put the chapter **title as the first line** (Title style). With publisher
   v07 this is automatic: if the .docx has no Title-styled line, the title from the
   filename is inserted at the top of the story anyway.
3. Embed at most 4 images, in the order they should appear in the text.
4. Optional: `<docxname>.alts.txt` with one alt-text line per image; also optional
   `<docxname>.teaser.txt` (top-of-page and TOC blurb) and `<docxname>.synopsis.txt` (search meta description).
5. Run `Rn_pub.v24.py` (raw link:
   https://raw.githubusercontent.com/AtaraxiA22/RubberNaut/main/Rn_pub.v24.py).
   The picker accepts .docx and .md files (a .md named yyyy.mmdd-hhmm - Title.md is
   published as-is) — or pick a whole chapter folder `yyyy.mmdd-hhmm - Title/` containing
   the letter plus `<stamp>.teaser.txt` / `<stamp>.synopsis.txt` sidecars and loose image
   files (staged into resources/ automatically; if both .md and .docx are present, the
   .md wins).
   Set the Site folder to the TOP folder of your RubberNaut clone (v08 auto-corrects
   if you point at a subfolder),
   choose the .docx, convert, then commit & push.
