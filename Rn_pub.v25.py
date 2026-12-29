#!/usr/bin/env python3
# Rn_pub v25: the filename supplies the single visible chapter title; duplicate leading
#   title blocks are removed and unique subtitles are preserved as italic prose.
# Rn_pub v24: .md-published entries now also get thumbnails - image links found in the
#   .md (site-relative ones, after fix_md_images) are collected into the 'image:'/'images:'
#   front matter, so the TOC row and the PostPage thumb strip work for .md posts exactly
#   like for .docx posts. External http(s) images are not collected.
# Rn_pub v16: fix_md_images unescapes ANY number of backslashes before brackets
#   (\[ , \\[ ... all become plain brackets) and only percent-encodes site-relative
#   destinations - absolute http(s):// URLs are left untouched.
# Rn_pub v15: fix_md_images now percent-encodes unsafe chars in image destinations
#   (space -> %20 etc.) instead of wrapping them in <...> - Jekyll/kramdown parses the
#   classic ![alt](url "title") form reliably, so no stray brackets in the URL.
# Rn_pub v14: .md image links are repaired at publish time (fix_md_images): escaped
#   brackets \[ \] are unescaped, site-relative paths get the _config.yml baseurl
#   prefix (baseurl is read from the site folder), existing {{ ... | relative_url }}
#   image paths are converted to plain baseurl paths, and destinations with spaces
#   are wrapped in <...> - so images in /assets/img/ or /resources/ actually render.
# Rn_pub v13: the file picker and publish() now also accept .md journal files
#   (picker filter "*.docx *.md", button "Choose journal file(s)..."); a .md file
#   named Rn+yyyy.mmdd-hhmm - Title.md is published as-is (markdown body, no image
#   extraction) - NAME_RE and read_sidecar accept .md too.
# Rn_pub v12: renamed from Rn_pubdocx.vxx.py to the shorter Rn_pub.vxx.py (user-set
#   @26.1214); version still increments per iteration (v11 -> v12), file name and
#   APP_VERSION match, window title shows "Rn_pub <ver>".
# Rn_pubdocx v11: the Commit&&push button first ABORTS any stuck rebase
#   (git rebase --abort when .git/rebase-merge exists), so a conflicted rebase left
#   behind by an earlier run can never wedge the button ("not currently on a branch").
#   .gitignore now excludes *.docx and stray Rn_pubdocx.v*.py copies, so 'git add -A'
#   only ever sweeps real site content.
# Rn_pubdocx v10: the Commit&&push button stages EVERYTHING ('git add -A') before
#   committing, so the working tree is always clean when 'git pull --rebase' runs -
#   previously an unrelated modified/untracked file in the clone (e.g. the freshly
#   downloaded script itself) made the rebase refuse with "You have unstaged changes"
#   and the push was then rejected. Order now: add -A -> commit if staged -> pull
#   --rebase -> push.
# Rn_pubdocx v09: the Commit&&push button now runs 'git pull --rebase' BEFORE 'git push',
#   so a local clone that is behind the remote (e.g. after the agent pushed site updates)
#   no longer fails with "rejected: fetch first" - it rebases the local publish commit on
#   top of the latest main and pushes. If there is nothing new to commit, it just pushes.
# Rn_pubdocx v08: the Site folder is resolved to the repo ROOT automatically - if it is
#   pointed at a subfolder (e.g. .../_journal), the script walks up to the nearest folder
#   containing _config.yml, says so in the log, and saves the corrected path. This avoids
#   the doubled _journal/_journal write and the "not a git clone" error on push.
# Rn_pubdocx v06: re-publishing (overwriting) an existing post no longer moves its URL -
#   the post's own current permalink is excluded from the collision set. Also:
#   optimize_image drops a FULLY OPAQUE alpha channel before deciding, so
#   PNG photos with a useless opaque alpha are stored as small JPEGs, not fat PNGs.
#   publish() now prints warnings: Pillow missing (images stored unoptimized), more than
#   4 images in one docx (planned max per PostPage), and no Title heading at the top.
#   New optional sidecar '<name>.alts.txt' - one alt-text line per image, in document
#   order - overrides the title fallback for image alt text. The GUI log shows the
#   warnings (convert() captures publish()'s stdout into the log).
# Rn_pubdocx v05: front matter now also carries an 'images:' list with every extracted
#   image in document order, so each PostPage can show a thumbnail strip whose thumbs
#   jump to the matching image in the text. 'image:' stays as the first image (TOC thumb).
# Rn_pubdocx v04: chapter URLs move to the clean datestamp scheme /chapters/yy-mmdd-slug/
#   (if that slug is already taken by another post, the -hhmm time slot is appended).
#   Optional sidecar files next to the .docx — '<name>.teaser.txt' (~20 words, used in the
#   TOC and as the page meta description) and '<name>.synopsis.txt' (~1000-char italic
#   top-of-page blurb) — become the post's 'teaser' and 'synopsis' front-matter fields.
# Rn_pubdocx v03: extracted images are now auto-optimized for the web (photos become JPEG
#   quality 85, max side 1600px; PNG kept only when the image has transparency). Needs Pillow;
#   without it, images are stored unchanged.
# Rn_pubdocx v02: renamed from RNcom_publish_docx.v01.py to the shorter name (Chief's request).
#   Version rule (Chief): every new iteration of this script increments the version (v02 -> v03 ...);
#   if in doubt, increment. File name and APP_VERSION always match.
# RNcom_publish_docx v01: GUI publisher for RUBBERNAUT: The Thalia Journals — pick one or
#   more .docx journal pages (system Open dialog, batch or single, any order), each named
#   'Rn+yyyy.mmdd-hhmm - Title.docx'; converts them to site posts in <site>/_journal/, extracts
#   embedded images to <site>/resources/ named by the story stamp (minutes +1 per extra image,
#   any old .ss seconds slot chopped off), and stamps postdate as the current UTC yyyy.mmdd-hhmm.
#   Docx parsing uses only the standard library (a .docx is a zip of XML); PySide6 is used for
#   the GUI only — the conversion core (parse_docx_name / docx_to_markdown / publish) is importable
#   and testable without it.
# (c) 2026 by AtaraxiA — All rights reserved.
# Rn_pubdocx v01: initial version (formerly RNcom_publish_docx.v01.py).

import os
import re
import sys
import zipfile
import datetime
import contextlib
import io
import xml.etree.ElementTree as ET
from urllib.parse import unquote

APP_VERSION = "v25"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(SCRIPT_DIR, "RNcom_publish_docx.config.txt")

NAME_RE = re.compile(
    r"^(?:(?P<sni>[A-Za-z]{1,6}\+))?"  # v19: Rn+-style prefix optional (deprecated)
    r"(?P<y>\d{4})\.(?P<mo>\d{2})(?P<d>\d{2})-"
    r"(?P<h>\d{2})(?P<mi>\d{2})"
    r"(?P<ss>\.\d+)?"                      # optional legacy seconds slot — chopped off
    r" - (?P<title>.+?)"
    r"\.(docx|md)$",
    re.IGNORECASE,
)


SLUG_RE = re.compile(
    r"^(?:(?P<sni>[A-Za-z]{1,6}\+))?"
    r"(?P<y>\d{4})-(?P<mo>\d{2})(?P<d>\d{2})-(?P<h>\d{2})(?P<mi>\d{2})"
    r"-(?P<title>.+?)"
    r"\.(?P<ext>docx|md)$",
    re.IGNORECASE,
)


def slug_to_title(slug):
    """Canvas-sanitized slug -> readable title: hyphens become spaces, words capitalized
    (small words stay lowercase except as the first word)."""
    small = {"a", "an", "the", "and", "or", "of", "in", "on", "at", "to", "for", "with", "from", "by"}
    out = []
    for i, w in enumerate(slug.split("-")):
        if i == 0 or w.lower() not in small:
            out.append(w[:1].upper() + w[1:])
        else:
            out.append(w.lower())
    return " ".join(out)


def parse_letter_name(base):
    """v22: parse a letter filename into (sni, stamp, title, ext). Accepts the protocol form
    'yyyy.mmdd-hhmm - Title.ext' (legacy 'Rn+' prefix ok) AND canvas-sanitized slugs
    'yyyy-mmdd-hhmm-title-slug.ext' (converted to the protocol form, with a NOTE printed).
    Returns None if neither matches."""
    m = NAME_RE.match(base)
    if m:
        y, mo, d, h, mi = (int(m.group(k)) for k in ("y", "mo", "d", "h", "mi"))
        try:
            datetime.datetime(y, mo, d, h, mi)
        except ValueError:
            return None
        stamp = "%04d.%02d%02d-%02d%02d" % (y, mo, d, h, mi)
        ext = base.rsplit(".", 1)[1].lower()
        return (m.group("sni") or "", stamp, m.group("title").strip(), ext)
    m = SLUG_RE.match(base)
    if m:
        y, mo, d, h, mi = (int(m.group(k)) for k in ("y", "mo", "d", "h", "mi"))
        try:
            datetime.datetime(y, mo, d, h, mi)
        except ValueError:
            return None
        stamp = "%04d.%02d%02d-%02d%02d" % (y, mo, d, h, mi)
        title = slug_to_title(m.group("title").strip())
        ext = m.group("ext").lower()
        print("NOTE: sanitized filename '%s' converted to protocol '%s - %s.%s'" % (base, stamp, title, ext))
        return ("", stamp, title, ext)
    return None


W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def parse_docx_name(filename):
    """
# Rn_pub v24: image-pull fallback - a bare-filename image link whose file is not in the chapter folder is pulled from the clone's resources/ or assets/img/ (keeper JPGs), so a zip of texts+sidecars alone is enough when the images are already in the repo; brand-new images still get dropped into the folder once (see the manifest).
# Rn_pub v23: a front matter block already present in a source .md is stripped before publishing (publish writes its own canonical front matter) so it never renders as visible text.
# Rn_pub v22: canvas-sanitized filenames (yyyy-mmdd-hhmm-title-slug.ext, lowercase-hyphen slugs from the
#   canvas export) are auto-converted to the protocol form yyyy.mmdd-hhmm - Title.ext at parse time
#   (parse_letter_name), in file mode AND folder mode; a NOTE is printed for each conversion.
Validate a letter filename. Returns (sni, stamp, title) or raises ValueError. Accepts the protocol
form 'yyyy.mmdd-hhmm[.ss] - Title.docx|.md' (legacy 'Rn+' prefix ok) and, since v22, canvas-sanitized
slugs 'yyyy-mmdd-hhmm-title-slug.ext' (auto-converted)."""
    parsed = parse_letter_name(os.path.basename(filename))
    if not parsed:
        raise ValueError("filename must be 'yyyy.mmdd-hhmm - Title.docx' or '.md' (legacy 'Rn+' prefix still accepted but deprecated; canvas-sanitized 'yyyy-mmdd-hhmm-title-slug.ext' slugs are auto-converted)")
    sni, stamp, title, _ext = parsed
    y = int(stamp[:4])
    if y not in range(2016, 2021) and y not in range(4000, 4031):
        print("WARNING: story year %04d outside known ranges (RubberNaut 2016-2020, Song of Mykora 4000-4030)" % y)
    return sni, stamp, title


def stamp_to_dt(stamp):
    return datetime.datetime.strptime(stamp, "%Y.%m%d-%H%M")


def dt_to_stamp(dt):
    return dt.strftime("%Y.%m%d-%H%M")


def bump_minutes(stamp, n):
    return dt_to_stamp(stamp_to_dt(stamp) + datetime.timedelta(minutes=n))


def utc_postdate(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return now.strftime("%Y.%m%d-%H%M")


def yaml_quote(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def fname_safe(title):
    return re.sub(r'[\\/:*?"<>|]', "-", title).strip()


def slugify(title):
    """URL slug from a chapter title: lowercase, non-alphanumerics become dashes."""
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s or "chapter"


def chapter_permalink(stamp, title, taken=()):
    """Clean chapter URL: /chapters/yy-mmdd-slug/ (trailing slash serves as a clean URL,
    no query string). If the slug is already taken, append the -hhmm time slot."""
    dt = stamp_to_dt(stamp)
    slug = slugify(title)
    url = "/chapters/%02d-%02d%02d-%s/" % (dt.year % 100, dt.month, dt.day, slug)
    if url in taken:
        url = "/chapters/%02d-%02d%02d-%s-%02d%02d/" % (dt.year % 100, dt.month, dt.day, slug, dt.hour, dt.minute)
    return url


def existing_permalinks(site_root):
    """Permalinks already used by posts in <site_root>/_journal/ (for collision handling)."""
    taken = set()
    jdir = os.path.join(site_root, "_journal")
    if os.path.isdir(jdir):
        for fn in sorted(os.listdir(jdir)):
            if not fn.endswith(".md"):
                continue
            try:
                with open(os.path.join(jdir, fn), encoding="utf-8") as f:
                    for line in f:
                        if line.startswith("permalink:"):
                            taken.add(line.split(":", 1)[1].strip())
                            break
            except OSError:
                pass
    return taken


def read_sidecar(docx_path, kind):
    """Optional sidecar text next to the .docx: '<name>.teaser.txt' / '<name>.synopsis.txt'.
    Returns the stripped text, or None if the sidecar does not exist."""
    base = re.sub(r"\.(docx|md)$", "", docx_path, flags=re.IGNORECASE)
    p = base + "." + kind + ".txt"
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            return f.read().strip()
    return None


def _local(tag):
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def docx_to_markdown(docx_path):
    """Parse a .docx (zip of XML) with the stdlib only.
    Returns (blocks, images) where blocks is a list of ('p'|'h1'..'h6'|'img', text, rid)
    in document order, and images maps rId -> (ext, bytes)."""
    with zipfile.ZipFile(docx_path) as z:
        doc = ET.fromstring(z.read("word/document.xml"))
        rels = {}
        try:
            rel_root = ET.fromstring(z.read("word/_rels/document.xml.rels"))
            for rel in rel_root:
                if _local(rel.tag) == "Relationship":
                    rels[rel.get("Id")] = rel.get("Target")
        except KeyError:
            pass
        images = {}
        for rid, target in rels.items():
            if "/media/" in ("/" + target) or target.startswith("media/"):
                ext = os.path.splitext(target)[1].lstrip(".").lower() or "png"
                member = "word/" + target if not target.startswith("/") else target.lstrip("/")
                try:
                    images[rid] = (ext, z.read(member))
                except KeyError:
                    pass

        blocks = []
        body = None
        for child in doc:
            if _local(child.tag) == "body":
                body = child
                break
        if body is None:
            return [], images
        for p in body:
            if _local(p.tag) != "p":
                continue
            style = ""
            ppr = p.find(W_NS + "pPr")
            if ppr is not None:
                ps = ppr.find(W_NS + "pStyle")
                if ps is not None:
                    style = ps.get(W_NS + "val") or ""
            text = ""
            img_rids = []
            for r in p.findall(W_NS + "r"):
                rpr = r.find(W_NS + "rPr")
                bold = italic = False
                if rpr is not None:
                    for flag, is_bold in ((W_NS + "b", True), (W_NS + "i", False)):
                        el = rpr.find(flag)
                        if el is not None and el.get(W_NS + "val") not in ("0", "false", "off"):
                            if is_bold:
                                bold = True
                            else:
                                italic = True
                for el in r.iter():
                    lt = _local(el.tag)
                    if lt == "t":
                        t = el.text or ""
                        if bold:
                            t = "**" + t + "**"
                        if italic:
                            t = "*" + t + "*"
                        text += t
                    elif lt == "br":
                        text += "  \n"
                    elif lt == "blip":
                        rid = el.get(R_NS + "embed") or el.get(R_NS + "link")
                        if rid and rid in images:
                            img_rids.append(rid)
            text = text.strip()
            if img_rids and not text:
                for rid in img_rids:
                    blocks.append(("img", "", rid))
            elif img_rids:
                for rid in img_rids:
                    blocks.append(("img", text, rid))
                text = ""
            if text:
                sm = re.match(r"(?i)^heading(\d)$", style)
                if sm:
                    blocks.append(("h" + sm.group(1), text, None))
                elif style.lower() == "title":
                    blocks.append(("h1", text, None))
                else:
                    blocks.append(("p", text, None))
        return blocks, images


def liquid_guard(text):
    """Keep literal {{ or {% in journal prose from being read as Liquid."""
    if "{{" in text or "{%" in text:
        return "{% raw %}" + text + "{% endraw %}"
    return text


def build_post_md(sni, stamp, title, blocks, images, site_root, postdate,
                  teaser=None, synopsis=None, permalink=None, alts=None, md_images=None):
    """Render the _journal/*.md content. Returns (post_text, image_files) where image_files
    maps rid -> (relpath_from_site_root, filename). 'alts' (optional) is a list of
    alt-text lines, one per image in document order (from the '<name>.alts.txt' sidecar);
    it overrides the fallback alt (the chapter title) for each image."""
    image_files = {}
    lines = []
    img_idx = 0
    for i, (kind, text, rid) in enumerate(blocks):
        if kind == "img":
            ext = images[rid][0]
            img_stamp = bump_minutes(stamp, sum(1 for k, _, r in blocks[:i + 1] if k == "img") - 1)
            name = "%s%s.%s" % (sni, img_stamp, ext)
            image_files[rid] = ("resources/" + name, name)
            alt = title if not text else text
            if alts and img_idx < len(alts) and alts[img_idx].strip():
                alt = alts[img_idx].strip()
            img_idx += 1
            lines.append("![%s]({{ '/resources/%s' | relative_url }})" % (alt, name))
        elif kind.startswith("h"):
            n = int(kind[1])
            lines.append("#" * n + " " + liquid_guard(text))
        else:
            lines.append(liquid_guard(text))
    body = "\n\n".join(lines)
    dt = stamp_to_dt(stamp)
    date_line = dt.strftime("%Y-%m-%d %H:%M:%S +0000")
    fm = ["---", "layout: post", "title: %s" % yaml_quote(title), "date: %s" % date_line,
          "storydate: %s" % yaml_quote(stamp), "postdate: %s" % yaml_quote(postdate)]
    if image_files:
        first = image_files[next(iter(image_files))]
        fm.append("image: %s" % yaml_quote("/" + first[0]))
        fm.append("images:")
        for relpath, _name in image_files.values():
            fm.append("  - %s" % yaml_quote("/" + relpath))
    elif md_images:
        # .md post: use its site-relative image links as TOC thumb + PostPage thumbs
        fm.append("image: %s" % yaml_quote(md_images[0]))
        fm.append("images:")
        for p in md_images:
            fm.append("  - %s" % yaml_quote(p))
    if teaser:
        fm.append("teaser: %s" % yaml_quote(teaser))
    if synopsis:
        fm.append("synopsis: |")
        for ln in synopsis.splitlines():
            fm.append("  " + ln)
    fm.append("permalink: %s" % (permalink or chapter_permalink(stamp, title)))
    fm.append("---")
    return "\n".join(fm) + "\n\n" + body + "\n", image_files


try:
    from PIL import Image
    import io
    HAVE_PIL = True
except Exception:
    HAVE_PIL = False

MAX_IMG_SIDE = 1600


def optimize_image(ext, data):
    """Recompress an extracted image for the web. Returns (ext, data).
    Photos become JPEG q85 (max side MAX_IMG_SIDE); images with transparency stay optimized PNG.
    Without Pillow, or on any decode error, returns the original unchanged."""
    if not HAVE_PIL:
        return ext, data
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
        has_alpha = im.mode in ("RGBA", "LA", "PA") or (im.mode == "P" and "transparency" in im.info)
        if has_alpha and im.mode != "P":
            # a FULLY OPAQUE alpha channel carries no information - drop it so the
            # photo can be stored as a small JPEG instead of a fat PNG
            try:
                if im.getchannel("A").getextrema()[0] == 255:
                    has_alpha = False
            except Exception:
                pass
        if im.width > MAX_IMG_SIDE or im.height > MAX_IMG_SIDE:
            im.thumbnail((MAX_IMG_SIDE, MAX_IMG_SIDE), Image.LANCZOS)
        if has_alpha:
            if im.mode != "RGBA":
                im = im.convert("RGBA")
            buf = io.BytesIO()
            im.save(buf, "PNG", optimize=True)
            return "png", buf.getvalue()
        im = im.convert("RGB")
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=85, optimize=True)
        return "jpg", buf.getvalue()
    except Exception:
        return ext, data


def md_to_blocks(text):
    """Turn a plain .md manuscript into blocks: '#'-prefixed single-line paragraphs
    become headings, the rest become plain paragraphs. Markdown image syntax inside
    paragraphs passes through untouched (no image extraction from .md)."""
    blocks = []
    for para in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in para.splitlines() if l.strip()]
        if not lines:
            continue
        first = lines[0].lstrip()
        hm = re.match(r"^(#{1,6})\s+(.*)$", first)
        if hm and len(lines) == 1:
            blocks.append(("h%d" % len(hm.group(1)), hm.group(2).strip(), None))
        else:
            blocks.append(("p", para.strip(), None))
    return blocks


def site_baseurl(site_root):
    """baseurl from the site's _config.yml (e.g. '/RubberNaut'), or '' if absent."""
    try:
        with open(os.path.join(site_root, "_config.yml"), encoding="utf-8") as f:
            for line in f:
                if line.startswith("baseurl:"):
                    return line.split(":", 1)[1].strip().strip('"').strip("'")
    except OSError:
        pass
    return ""


IMG_MD_RE = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")


def fix_md_images(text, base):
    """Make image links in a plain .md manuscript actually render on the built site:
    unescape '\\[' '\\]' (which print literally), prefix site-relative paths with the
    baseurl, convert {{ ... | relative_url }} destinations to plain baseurl paths,
    and percent-encode unsafe destination chars (spaces -> %20)."""
    # unescape any number of backslashes before a bracket (\[ , \\[ ...) so the
    # image syntax is recognized no matter how the editor escaped it
    text = re.sub(r"\\+(?=[\[\]])", "", text)

    def repl(m):
        alt, inner = m.group(1), m.group(2).strip()
        title = ""
        tm = re.search(r'\s+("[^"]*")\s*$', inner)
        if tm:
            title = tm.group(1)
            dest = inner[:tm.start()].strip()
        else:
            dest = inner
        if dest.startswith("<") and dest.endswith(">"):
            dest = dest[1:-1]
        pm = re.match(r"\{\{\s*[\'\"]([^\'\"]+)[\'\"][^}]*relative_url[^}]*\}\}", dest)
        if pm:
            dest = pm.group(1)
        if re.match(r"(?i)^https?://", dest):
            new = dest  # absolute web URL: leave untouched
        else:
            new = (base.rstrip("/") + "/" + dest.lstrip("/")) if base else ("/" + dest.lstrip("/"))
            # percent-encode anything unsafe in a site-relative destination (spaces -> %20 etc.);
            # kramdown parses the classic ![alt](url "title") form reliably
            # v18: keep existing %XX sequences as-is (single-encoded URLs stay single-encoded)
            new = re.sub(r"%[0-9A-Fa-f]{2}|[^A-Za-z0-9\-._~+@/']", lambda mm: mm.group(0) if mm.group(0).startswith("%") else "%%%02X" % ord(mm.group(0)), new)
        out = "![%s](%s" % (alt, new)
        if title:
            out += " " + title
        return out + ")"

    return IMG_MD_RE.sub(repl, text)



def list_letter_files(folder):
    """v20 folder mode: letter files in a folder as (stamp, title, ext, path), sorted by stamp.
    If both .md and .docx exist for the same stamp+title, the .md wins (curated text) and the
    .docx is skipped with a warning."""
    found = {}
    for fn in sorted(os.listdir(folder)):
        p = os.path.join(folder, fn)
        if not os.path.isfile(p):
            continue
        parsed = parse_letter_name(fn)
        if not parsed:
            continue
        _sni, stamp, title, ext = parsed
        key = (stamp, title.lower())
        if key in found:
            if ext == "md" and found[key][2] == "docx":
                print("WARNING: folder has both .md and .docx for '%s - %s' - publishing the .md, skipping the .docx" % (stamp, title))
                found[key] = (stamp, title, "md", p)
            else:
                print("WARNING: duplicate letter file '%s' - skipping" % fn)
        else:
            found[key] = (stamp, title, ext, p)
    return [found[k] for k in sorted(found)]


def read_sidecar_any(path, stamp, kind):
    """v20 sidecar lookup: stamp-named file first (folder mode: <stamp>.<kind>.txt in the same
    folder), then the letter-basename form (file mode: <letter-base>.<kind>.txt)."""
    d = os.path.dirname(path)
    base = os.path.splitext(os.path.basename(path))[0]
    for cand in (os.path.join(d, stamp + "." + kind + ".txt"),
                 os.path.join(d, base + "." + kind + ".txt")):
        if os.path.exists(cand):
            with open(cand, encoding="utf-8") as f:
                return f.read().strip()
    return None


def resolve_loose_images(text, folder, stamp, site_root=None):
    """v20/v21/v24 folder mode: rewrite bare-filename image links (files sitting in `folder`,
    or keepers pulled from the clone's resources/ / assets/img/ since v24) to
    /resources/<original-name> and stage the copies with their ORIGINAL names (no auto-versioning;
    image versions are assigned manually as two-digit .ss seconds). Returns (text, [(src, res_name)])."""
    copies = []
    n = [0]
    def repl(mm):
        alt, inner = mm.group(1), mm.group(2).strip()
        tm = re.search(r'\s+("[^"]*")\s*$', inner)
        dest = inner[:tm.start()].strip() if tm else inner
        title = tm.group(1) if tm else None
        if re.match(r"(?i)^https?://", dest) or dest.startswith(("{{", "<", "/")):
            return mm.group(0)
        src = os.path.join(folder, dest)
        if not os.path.isfile(src):
            # v24: the image may be a keeper already living in the clone - pull it from resources/ or assets/img/
            pulled = None
            if site_root:
                for d in ("resources", os.path.join("assets", "img")):
                    cand = os.path.join(site_root, d, os.path.basename(dest))
                    if os.path.isfile(cand):
                        pulled = (cand, d)
                        break
            if not pulled:
                return mm.group(0)
            print("NOTE: image '%s' not in the chapter folder - pulling keeper from %s/" % (os.path.basename(dest), pulled[1]))
            src = pulled[0]
        # v21: keep the hand-versioned source filename as-is (e.g. 2016.0109-1006.01.jpg) - NO bumping
        base = os.path.basename(dest)
        res = re.sub(r"[^A-Za-z0-9._+-]", "-", base)
        copies.append((src, res))
        out = "![%s](/resources/%s" % (alt, res)
        if title:
            out += " " + title
        return out + ")"
    return IMG_MD_RE.sub(repl, text), copies


def publish_path(path, site_root, postdate=None, src_folder=None):
    """v20: accept a file OR a folder. A folder is scanned for letter files
    (yyyy.mmdd-hhmm - Title.docx/.md); every letter in it is published, sidecars are read
    stamp-named from the folder, loose images are staged into resources/."""
    if os.path.isdir(path):
        src_folder = path
        letters = list_letter_files(path)
        if not letters:
            raise ValueError("no letter files (yyyy.mmdd-hhmm - Title.docx/.md) found in %s" % path)
        posts = []
        for stamp, title, ext, p in letters:
            posts.append(publish(p, site_root, postdate=postdate, src_folder=src_folder))
        return posts
    return [publish(path, site_root, postdate=postdate, src_folder=src_folder)]


def title_key(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.casefold()))


def contains_title(text, title):
    needle = title_key(title)
    if not needle:
        return False
    return (" " + needle + " ") in (" " + title_key(text) + " ")


def duplicate_subtitle(text, title):
    working = re.sub(r"(?i)\s*[—–-]\s*a letter to marla\s*$", "", text).strip()
    match = re.search(r"(?i),\s*or\s*:\s*(.+)$", working)
    if not match:
        return ""
    subtitle = match.group(1).strip().strip("*_ ").strip()
    if not subtitle or contains_title(subtitle, title) or contains_title(title, subtitle):
        return ""
    return subtitle


def is_duplicate_title_block(kind, text, stamp, title):
    if kind not in ("h1", "p") or not contains_title(text, title):
        return False
    if kind == "p" and ("![" in text or "\n" in text):
        return False
    if title_key(text) == title_key(title) or duplicate_subtitle(text, title):
        return True
    return stamp in text or "a letter to marla" in text.casefold()


def clean_leading_title_blocks(blocks, stamp, title):
    cleaned = list(blocks)
    if not cleaned:
        return cleaned
    kind, text, rid = cleaned[0]
    if not is_duplicate_title_block(kind, text, stamp, title):
        return cleaned
    subtitle = duplicate_subtitle(text, title)
    if subtitle:
        cleaned[0] = ("p", "*%s*" % subtitle, rid)
        print("NOTE: kept unique subtitle as italic prose: %s" % subtitle)
        index = 1
    else:
        cleaned.pop(0)
        print("NOTE: removed duplicate chapter title from the story body")
        index = 0
    if index < len(cleaned):
        kind, text, rid = cleaned[index]
        if is_duplicate_title_block(kind, text, stamp, title):
            subtitle = duplicate_subtitle(text, title)
            if subtitle:
                cleaned[index] = ("p", "*%s*" % subtitle, rid)
                print("NOTE: kept unique subtitle as italic prose: %s" % subtitle)
            else:
                cleaned.pop(index)
                print("NOTE: removed duplicate StoryDate/title line from the story body")
    return cleaned


def publish(docx_path, site_root, postdate=None, src_folder=None):
    """Convert one .docx into a site post + extracted images. Returns the post path."""
    sni, stamp, title = parse_docx_name(docx_path)
    sni = ""  # v19: deprecated prefix is never written to file names (post .md or resources/*)
    md_images = []
    loose_copies = []
    if re.search(r"\.md$", docx_path, re.IGNORECASE):
        base = site_baseurl(site_root)
        with open(docx_path, encoding="utf-8") as f:
            raw = f.read()
        # v23: if the source .md already carries a front matter block, strip it - publish()
        # writes its own canonical front matter, so a leftover one would render as visible text
        raw = re.sub(r"\A\s*---\n.*?\n---\s*\n?", "", raw, count=1, flags=re.S)
        if src_folder:
            raw, loose_copies = resolve_loose_images(raw, src_folder, stamp, site_root)
        fixed = fix_md_images(raw, base)
        blocks = md_to_blocks(fixed)
        images = {}
        for mm in IMG_MD_RE.finditer(fixed):
            inner = mm.group(2).strip()
            tm = re.search(r'\s+("[^"]*")\s*$', inner)
            dest = inner[:tm.start()].strip() if tm else inner
            if dest.startswith("<") and dest.endswith(">"):
                dest = dest[1:-1]
            if re.match(r"(?i)^https?://", dest) or dest.startswith("{{"):
                continue  # external or already-liquid: not a site thumbnail
            p = unquote(dest)
            if base and p.startswith(base + "/"):
                p = p[len(base):]  # back to site-root-relative "/assets/img/..."
            md_images.append(p)
    else:
        blocks, images = docx_to_markdown(docx_path)
    if not HAVE_PIL:
        print("WARNING: Pillow is not installed - images will be stored unoptimized")
    img_count = sum(1 for k, _, _r in blocks if k == "img") + len(md_images)
    if img_count > 4:
        print("WARNING: %d images in this docx (planned max is 4 per PostPage)" % img_count)
    blocks = clean_leading_title_blocks(blocks, stamp, title)
    images = {rid: optimize_image(e, d) for rid, (e, d) in images.items()}
    postdate = postdate or utc_postdate()
    teaser = read_sidecar_any(docx_path, stamp, "teaser")
    synopsis = read_sidecar_any(docx_path, stamp, "synopsis")
    alts_raw = read_sidecar_any(docx_path, stamp, "alts")
    alts = alts_raw.splitlines() if alts_raw else None
    posts_dir = os.path.join(site_root, "_journal")
    res_dir = os.path.join(site_root, "resources")
    os.makedirs(posts_dir, exist_ok=True)
    os.makedirs(res_dir, exist_ok=True)
    fname = "%s%s - %s.md" % (sni, stamp, fname_safe(title))
    post_path = os.path.join(posts_dir, fname)
    taken = existing_permalinks(site_root)
    if os.path.exists(post_path):
        print("WARNING: overwriting existing post %s" % post_path)
        # re-publishing the same post must NOT move its URL: its own current permalink
        # is not a collision
        try:
            with open(post_path, encoding="utf-8") as f:
                for line in f:
                    if line.startswith("permalink:"):
                        taken.discard(line.split(":", 1)[1].strip())
                        break
        except OSError:
            pass
    permalink = chapter_permalink(stamp, title, taken=taken)
    post_text, image_files = build_post_md(sni, stamp, title, blocks, images, site_root, postdate,
                                           teaser=teaser, synopsis=synopsis, permalink=permalink, alts=alts, md_images=md_images)
    with open(post_path, "w", encoding="utf-8") as f:
        f.write(post_text)
    for rid, (relpath, name) in image_files.items():
        ext, data = images[rid]
        with open(os.path.join(site_root, relpath), "wb") as f:
            f.write(data)
    for src, res in loose_copies:
        with open(src, "rb") as f:
            data = f.read()
        ext = res.rsplit(".", 1)[1].lower()
        ext, data = optimize_image(ext, data)
        with open(os.path.join(site_root, "resources", res), "wb") as f:
            f.write(data)
        print("staged loose image %s -> resources/%s" % (os.path.basename(src), res))
    return post_path


# ---------------------------------------------------------------- GUI (PySide6, optional)

try:
    from PySide6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
        QPushButton, QLineEdit, QPlainTextEdit, QFileDialog, QLabel,
    )
    HAVE_QT = True
except Exception:
    HAVE_QT = False


def load_site_from_config():
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("SITE:"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return ""


def save_site_to_config(site):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        f.write("SITE: %s\n" % site)


def resolve_site(site):
    """The site folder must be the repo ROOT (the folder that contains _config.yml,
    _journal/, resources/, .git). If it points at a subfolder such as .../_journal,
    walk up (max 4 levels) to the nearest ancestor containing _config.yml.
    Returns (resolved_path, note) - note is None when no adjustment was needed."""
    cur = os.path.abspath(site)
    if os.path.isfile(os.path.join(cur, "_config.yml")):
        return cur, None
    for _ in range(4):
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
        if os.path.isfile(os.path.join(cur, "_config.yml")):
            return cur, "site folder adjusted up to the repo root: %s" % cur
    return os.path.abspath(site), ("WARNING: %s does not look like the site repo root "
                                   "(no _config.yml found in it or its parents)" % site)


_WindowBase = QMainWindow if HAVE_QT else object


class PublisherWindow(_WindowBase):
    def __init__(self):
        if not HAVE_QT:
            raise RuntimeError("PySide6 is not installed; GUI unavailable")
        super().__init__()
        self.setWindowTitle("Rn_pub %s" % APP_VERSION)
        self.resize(720, 520)
        self.docx_files = []
        self.folder_of = {}
        central = QWidget(self)
        self.setCentralWidget(central)
        lay = QVBoxLayout(central)

        lay.addWidget(QLabel("Site folder (local clone of the site repo):"))
        row = QHBoxLayout()
        self.site_edit = QLineEdit(load_site_from_config())
        browse = QPushButton("Browse…")
        browse.clicked.connect(self.pick_site)
        row.addWidget(self.site_edit)
        row.addWidget(browse)
        lay.addLayout(row)

        pick = QPushButton("Choose journal file(s)…")
        pick.clicked.connect(self.pick_docx)
        lay.addWidget(pick)

        pickf = QPushButton("Choose chapter folder(s)…  (yyyy.mmdd-hhmm - Title/)")
        pickf.clicked.connect(self.pick_folder)
        lay.addWidget(pickf)

        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        lay.addWidget(self.log)

        btns = QHBoxLayout()
        self.conv_btn = QPushButton("Convert && publish to site")
        self.conv_btn.clicked.connect(self.convert)
        self.commit_btn = QPushButton("Commit && push site")
        self.commit_btn.clicked.connect(self.commit_push)
        btns.addWidget(self.conv_btn)
        btns.addWidget(self.commit_btn)
        lay.addLayout(btns)

    def say(self, msg):
        self.log.appendPlainText(msg)

    def pick_site(self):
        d = QFileDialog.getExistingDirectory(self, "Site folder")
        if d:
            self.site_edit.setText(d)
            save_site_to_config(d)

    def pick_folder(self):
        d = QFileDialog.getExistingDirectory(self, "Choose chapter folder (yyyy.mmdd-hhmm - Title/)")
        if d:
            letters = list_letter_files(d)
            if not letters:
                self.say("no letter files found in %s" % d)
                return
            for _s, _t, _e, p in letters:
                self.folder_of[p] = d
            self.docx_files = list(self.docx_files) + [p for _s, _t, _e, p in letters]
            self.say("folder %s -> %d letter(s)" % (os.path.basename(d), len(letters)))

    def pick_docx(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Choose journal file(s)\u2026", "", "Journal files (*.docx *.md);;Word documents (*.docx);;Markdown (*.md);;All files (*)")
        if files:
            self.docx_files = files
            self.say("selected %d file(s):" % len(files))
            for f in files:
                self.say("  " + os.path.basename(f))

    def convert(self):
        site = self.site_edit.text().strip()
        if not site or not os.path.isdir(site):
            self.say("ERROR: set a valid site folder first (the TOP folder of your RubberNaut clone).")
            return
        site, note = resolve_site(site)
        if note:
            self.say(note)
            self.site_edit.setText(site)
            save_site_to_config(site)
        if not self.docx_files:
            self.say("ERROR: choose .docx file(s) first.")
            return
        for path in self.docx_files:
            try:
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    posts = publish_path(path, site, src_folder=self.folder_of.get(path))
                for line in buf.getvalue().strip().splitlines():
                    if line.strip():
                        self.say(line)
                for post in posts:
                    self.say("published: %s" % os.path.relpath(post, site))
            except ValueError as e:
                self.say("SKIPPED %s — %s" % (os.path.basename(path), e))

    def commit_push(self):
        import subprocess
        site = self.site_edit.text().strip()
        if not site or not os.path.isdir(site):
            self.say("ERROR: set a valid site folder first (the TOP folder of your RubberNaut clone).")
            return
        site, note = resolve_site(site)
        if note:
            self.say(note)
            self.site_edit.setText(site)
            save_site_to_config(site)
        if not os.path.isdir(os.path.join(site, ".git")):
            self.say("ERROR: no .git found in %s - set the Site folder to the TOP folder of "
                     "your RubberNaut clone (the one containing .git, _config.yml, _journal)." % site)
            return

        def run(args):
            r = subprocess.run(args, cwd=site, capture_output=True, text=True)
            self.say("$ %s" % " ".join(args))
            self.say((r.stdout + r.stderr).strip() or "(ok)")
            return r

        # if a previous run left a rebase in progress (conflicted), abort it first -
        # otherwise every git command below fails with "not currently on a branch"
        if os.path.isdir(os.path.join(site, ".git", "rebase-merge")) or \
           os.path.isdir(os.path.join(site, ".git", "rebase-apply")):
            self.say("found a stuck rebase from an earlier run - aborting it first")
            run(["git", "rebase", "--abort"])

        # stage EVERYTHING, not just _journal/resources: any other modified or untracked
        # file in the clone (e.g. the downloaded script itself) would otherwise leave the
        # tree dirty and make 'git pull --rebase' refuse with "unstaged changes"
        run(["git", "add", "-A"])
        staged = subprocess.run(["git", "status", "--porcelain"],
                                cwd=site, capture_output=True, text=True)
        if staged.stdout.strip():
            run(["git", "commit", "-m", "RNcom: publish docx pages @%s" % utc_postdate()])
        else:
            self.say("nothing new to commit - just pulling and pushing the existing commit")
        # pull --rebase BEFORE push: if the remote main moved ahead (e.g. agent pushed site
        # updates), the local publish commit is replayed on top instead of being rejected
        run(["git", "pull", "--rebase"])
        run(["git", "push"])


def main():
    args = []
    site = None
    rest = sys.argv[1:]
    i = 0
    while i < len(rest):
        if rest[i] == "--site" and i + 1 < len(rest):
            site = rest[i + 1]
            i += 2
        elif rest[i].startswith("-"):
            i += 1
        else:
            args.append(rest[i])
            i += 1
    if args:
        # v20 headless CLI: Rn_pub.vXX.py [--site ROOT] <file-or-folder>...
        site = site or load_site_from_config()
        if not site:
            sys.exit("headless mode needs --site ROOT (or a saved config)")
        site, note = resolve_site(site)
        if note:
            print(note)
        for p in args:
            for post in publish_path(p, site):
                print("published: %s" % post)
        return
    if not HAVE_QT:
        sys.exit("PySide6 is not installed — the conversion core (parse_docx_name, "
                 "docx_to_markdown, publish) is importable without it; the GUI needs PySide6.")
    app = QApplication(sys.argv)
    w = PublisherWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
