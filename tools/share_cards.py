#!/usr/bin/env python3
"""Make the share pictures that Facebook and other sites show for our pages.

Usage:
    python3 tools/share_cards.py

Writes a 1200x630 PNG for every country page, climate talks page, In brief,
article without its own image, and top-level page to assets/images/share/, plus the
site-wide default at assets/images/share.png. It also writes
_data/share_cards.yml, which maps each page URL to its picture so the layout
and the social feed can find it. Pages left out keep the default picture.

Run it after adding or renaming a country, COP or page, or after changing a
title, lede or description. Unchanged pictures are left alone. Needs Pillow
and PyYAML (pip install pillow pyyaml).
"""
import datetime, io, os, re, sys
import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "tools", "fonts")
OUT_DIR = "assets/images/share"
W, H, M = 1200, 630, 90

COLOURS = {
    "teal": "#0d6e6e", "green": "#3d7a3a", "mustard": "#b8860b",
    "orange": "#c8552b", "blue": "#2a63a8", "plum": "#7d4a78",
}
STRIP = ["teal", "green", "mustard", "orange", "blue"]
INK, SOFT, FAINT = "#1f1f1f", "#4a4f57", "#6b7079"
FOOT_Y = H - 92  # top of the footer line


def font(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, f"Inter-{weight}.otf"), size)


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(m.group(1)) or {} if m else None


def wrap(draw, text, fnt, width, max_lines):
    """Split text into lines that fit, ending with an ellipsis if cut short."""
    words, lines, line = text.split(), [], ""
    for i, w in enumerate(words):
        test = f"{line} {w}".strip()
        if draw.textlength(test, font=fnt) <= width:
            line = test
            continue
        if line:
            lines.append(line)
        line = w
        if len(lines) == max_lines:
            break
    else:
        if line:
            lines.append(line)
        return lines
    last = lines[max_lines - 1]
    while last and draw.textlength(last + "…", font=fnt) > width:
        last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
    lines[max_lines - 1] = last.rstrip(",.;:—-– ") + "…"
    return lines[:max_lines]


def base():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    seg = W / len(STRIP)
    for i, c in enumerate(STRIP):
        d.rectangle([round(i * seg), 0, round((i + 1) * seg), 13], fill=COLOURS[c])
    return img, d


def wordmark(d, y, size=40):
    f = font("SemiBold", size)
    d.text((M, y), "Carbon ", font=f, fill=INK)
    d.text((M + d.textlength("Carbon ", font=f), y), "Handprint", font=f, fill=COLOURS["teal"])


def footer(d, quote=True):
    f = font("Regular", 28)
    y = FOOT_Y
    d.text((M, y), "carbonhandprint.org", font=f, fill=FAINT)
    if quote:
        a, b = "Your handprint is ", "the good you do."
        x = W - M - d.textlength(a + b, font=f)
        d.text((x, y), a, font=f, fill=FAINT)
        d.text((x + d.textlength(a, font=f), y), b, font=f, fill=COLOURS["teal"])


def card(title, kicker=None, sub=None, accent="teal", meta=None):
    img, d = base()
    colour = COLOURS.get(accent, COLOURS["teal"])
    wordmark(d, 64, 34)
    y = 146
    if kicker:
        d.text((M, y), kicker, font=font("Medium", 30), fill=colour)
        y += 54
    width, bottom = W - 2 * M, FOOT_Y - 30
    sf, slh = font("Regular", 32), 44
    # Biggest title that fits in two lines and still leaves room for the
    # first two lines of the summary (or one, at the smallest size).
    for size in (92, 84, 76, 68, 60, 54, 48):
        tf = font("SemiBold", size)
        lines = wrap(d, title, tf, width, 2)
        lh = round(size * 1.12)
        rest = bottom - (y + lh * len(lines) + 50)
        need = (slh + 6 if meta else 0) + (0 if not sub else (slh * 2 if size > 54 else slh))
        if not lines[-1].endswith("…") and rest >= need:
            break
    for line in lines:
        d.text((M, y), line, font=tf, fill=INK)
        y += lh
    y += 14
    d.rectangle([M, y, M + 64, y + 5], fill=colour)
    y += 32
    if meta and y + slh <= bottom:
        d.text((M, y), meta, font=font("Medium", 32), fill=INK)
        y += slh + 6
    if sub:
        room = (bottom - y) // slh
        for line in wrap(d, sub, sf, width, max(0, min(3, room))):
            d.text((M, y), line, font=sf, fill=SOFT)
            y += slh
    footer(d)
    return img


def default_card():
    """The site-wide picture: the idea in one line."""
    img, d = base()
    wordmark(d, 120)
    f = font("Regular", 66)
    lines = [("Your footprint is the damage you", INK), ("do. Your handprint is ", INK)]
    y = 215
    d.text((M, y), lines[0][0], font=f, fill=INK)
    d.text((M, y + 76), lines[1][0], font=f, fill=INK)
    x = M + d.textlength(lines[1][0], font=f)
    d.text((x, y + 76), "the good", font=f, fill=COLOURS["teal"])
    d.text((M, y + 152), "you do.", font=f, fill=COLOURS["teal"])
    footer(d, quote=False)
    return img


def slug(url):
    return "-".join(p for p in url.strip("/").split("/") if p) or "home"


def dates(e):
    if e.get("kind") == "deadline":
        return f"Deadline: by {e['year']}" if e.get("year") else "Deadline: " + fmt(e["start"], True)
    start, end = e.get("start"), e.get("end")
    if not end or end == start:
        return fmt(start, True)
    if (start.year, start.month) == (end.year, end.month):
        return f"{start.day} to {fmt(end, True)}"
    return f"{fmt(start, start.year != end.year)} to {fmt(end, True)}"


def fmt(d, year):
    if isinstance(d, str):
        d = datetime.date.fromisoformat(d)
    return f"{d.day} {d:%B}" + (f" {d.year}" if year else "")


def pages():
    """Yield (url, title, kicker, sub, accent[, meta]) for every page that gets a card."""
    data = lambda n: yaml.safe_load(open(os.path.join(ROOT, "_data", n), encoding="utf-8"))
    countries, events, types = data("countries.yml"), data("events.yml"), data("types.yml")

    for name in sorted(os.listdir(os.path.join(ROOT, "countries"))):
        fm = front_matter(os.path.join(ROOT, "countries", name))
        if not fm or fm.get("image"):
            continue
        c = countries.get(fm.get("country"), {})
        yield (fm["permalink"], fm["title"], "Climate targets and progress",
               c.get("lede") or fm.get("description"), c.get("accent", "blue"))

    by_slug = {e["slug"]: e for e in events if e.get("slug")}
    for name in sorted(os.listdir(os.path.join(ROOT, "events"))):
        fm = front_matter(os.path.join(ROOT, "events", name))
        if not fm or fm.get("image"):
            continue
        e = by_slug.get(fm.get("event"), {})
        kicker = {"deadline": "Paris Agreement deadline", "earlier": "Climate talks before Paris"}.get(
            e.get("kind"), "UN climate talks")
        meta = " · ".join(x for x in (dates(e) if e else None, e.get("place")) if x)
        yield fm["permalink"], fm["title"], kicker, e.get("text"), "blue", meta

    for name in sorted(os.listdir(os.path.join(ROOT, "_news"))):
        fm = front_matter(os.path.join(ROOT, "_news", name))
        if not fm or not fm.get("snippet"):
            continue
        s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(name)[0]).lower()).strip("-")
        accent = "blue" if fm.get("events") else countries.get((fm.get("countries") or [None])[0], {}).get("accent", "teal")
        meta = " · ".join(x for x in (fmt(fm["date"], True), fm.get("source")) if x)
        yield f"/in-brief/{s}/", fm["title"], "In brief", fm.get("description"), accent, meta

    for name in sorted(os.listdir(os.path.join(ROOT, "_posts"))):
        fm = front_matter(os.path.join(ROOT, "_posts", name))
        if not fm or fm.get("image") or fm.get("permalink"):
            continue
        m = re.match(r"(\d{4})-(\d{2})-\d{2}-(.+)\.(md|html)$", name)
        t = types.get(fm.get("type", "editorial"), types["editorial"])
        url = f"/articles/{m.group(1)}/{m.group(2)}/{m.group(3)}/"
        kicker = "Article" if fm.get("type", "editorial") == "editorial" else t["label"]
        yield url, fm["title"], kicker, fm.get("description"), fm.get("accent", t["accent"])

    for name in sorted(os.listdir(ROOT)):
        if not name.endswith((".md", ".html")) or name in ("README.md", "404.md", "index.html"):
            continue
        fm = front_matter(os.path.join(ROOT, name))
        if not fm or fm.get("image") or not fm.get("permalink") or not fm.get("title"):
            continue
        yield fm["permalink"], fm["title"], None, fm.get("description"), fm.get("accent", "teal")


def save(img, rel):
    """Write the PNG only if it changed, so reruns don't churn the repo."""
    buf = io.BytesIO()
    img.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(buf, "PNG", optimize=True)
    path = os.path.join(ROOT, rel)
    if os.path.exists(path) and open(path, "rb").read() == buf.getvalue():
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(buf.getvalue())
    return True


def main():
    changed = save(default_card(), "assets/images/share.png")
    index, wanted = {}, set()
    for url, title, *rest in pages():
        rel = f"{OUT_DIR}/{slug(url)}.png"
        changed += save(card(title, *rest), rel)
        index[url] = "/" + rel
        wanted.add(os.path.basename(rel))
    for name in os.listdir(os.path.join(ROOT, OUT_DIR)):
        if name.endswith(".png") and name not in wanted:
            os.remove(os.path.join(ROOT, OUT_DIR, name))
            changed += 1
    head = "# Share picture for each page, made by tools/share_cards.py. Don't edit by hand.\n"
    body = head + yaml.safe_dump(dict(sorted(index.items())), sort_keys=False, allow_unicode=True)
    path = os.path.join(ROOT, "_data", "share_cards.yml")
    if not os.path.exists(path) or open(path, encoding="utf-8").read() != body:
        open(path, "w", encoding="utf-8").write(body)
    print(f"{len(index)} cards, {changed} updated")


if __name__ == "__main__":
    sys.exit(main())
