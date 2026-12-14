#!/usr/bin/env python3
"""
Static site generator for West Suburbs Sewer Pros.

    python build.py

Writes the live site to ./public/ (upload this folder to any static host),
unpublished phase-2 town templates to ./drafts/, and a fresh
PLACEHOLDERS.md listing every [VERIFY] and [REPLACE IMAGE] item.
"""
import html
import json
import os
import re
import shutil
import sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

import config as C  # noqa: E402
from content import home, services, towns, guides, utility, drafts  # noqa: E402

OUT = os.path.join(ROOT, "public")
PHOTOS = os.path.join(ROOT, "assets", "images")   # real photos: <stem>.webp
DRAFTS_OUT = os.path.join(ROOT, "drafts")

VERIFY_RE = re.compile(r"\[VERIFY:\s*(.+?)\]")
IMG_RE = re.compile(r"\{\{IMG:([^|}]+)\|([^|}]+)\|([^}]+)\}\}")
TAG_RE = re.compile(r"<[^>]+>")

IMAGES = OrderedDict()      # stem -> {"label", "alt", "pages"}
CURRENT = {"path": ""}      # page being rendered (for the image registry)

PHONE_ICON = ('<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
              '<path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25'
              ' 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5'
              'a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>')


# --------------------------------------------------------------------------
# Text helpers
# --------------------------------------------------------------------------
def esc(s):
    return html.escape(s, quote=True)


def figure(stem, alt, label, eager=False):
    stem, alt, label = stem.strip(), alt.strip(), label.strip()
    rec = IMAGES.setdefault(stem, {"label": label, "alt": alt, "pages": []})
    if CURRENT["path"] not in rec["pages"]:
        rec["pages"].append(CURRENT["path"])
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    ext = "webp" if os.path.isfile(os.path.join(PHOTOS, f"{stem}.webp")) else "svg"
    return (f'<figure class="fig"><img src="/images/{stem}.{ext}" alt="{esc(alt)}" '
            f'width="1200" height="800" {loading} decoding="async"></figure>')


# --------------------------------------------------------------------------
# Service-area map: a tiny inline SVG (no requests, no API key). The live
# Google map loads only when someone taps "Open interactive map".
# --------------------------------------------------------------------------
AREA_TOWNS = {  # slug: (x, y, w, h, label_y) in a simplified, not-to-scale layout
    "elmwood-park-il": (60, -60, 140, 100, -5),
    "river-forest-il": (60, 40, 140, 90, 90),
    "forest-park-il": (60, 130, 140, 130, 200),
    "oak-park-il": (200, 40, 140, 170, 130),
    "berwyn-il": (200, 210, 140, 120, 275),
}
MAP_EMBED = "https://www.google.com/maps?q=Oak+Park,+IL&z=12&output=embed"


def area_map():
    shapes = []
    for t in C.TOWNS:
        if t["slug"] not in AREA_TOWNS:
            continue
        x, y, w, h, ly = AREA_TOWNS[t["slug"]]
        shapes.append(
            f'<a href="/{t["slug"]}/"><rect x="{x}" y="{y}" width="{w}" height="{h}" class="town"/>'
            f'<text x="{x + w // 2}" y="{ly}" class="tname">{t["name"]}</text></a>')
    svg = (
        '<svg viewBox="-80 -70 510 420" role="img" aria-labelledby="amap-t" class="amap">'
        '<title id="amap-t">Service area: Elmwood Park north of North Avenue; River Forest and '
        'Forest Park west of Harlem Avenue; Oak Park and Berwyn east of Harlem, divided by Roosevelt Road. '
        'Melrose Park and Maywood, just west across the Des Plaines River, are nearby towns we can often help</title>'
        '<rect x="-72" y="-50" width="100" height="120" class="near"/>'
        '<text x="-22" y="0" class="nname">Melrose</text>'
        '<text x="-22" y="17" class="nname">Park</text>'
        '<text x="-22" y="34" class="lbl nsub">nearby</text>'
        '<rect x="-72" y="90" width="100" height="140" class="near"/>'
        '<text x="-22" y="156" class="nname">Maywood</text>'
        '<text x="-22" y="174" class="lbl nsub">nearby</text>'
        + "".join(shapes) +
        '<path d="M58 -66 q-10 40 0 80 t0 80 t0 80 t0 80 t0 80" class="river"/>'
        '<text x="40" y="140" class="lbl" transform="rotate(-90 40 140)">Des Plaines River</text>'
        '<line x1="200" y1="-66" x2="200" y2="342" class="st"/>'
        '<text x="204" y="342" class="lbl">Harlem Ave</text>'
        '<line x1="50" y1="40" x2="352" y2="40" class="st"/>'
        '<text x="356" y="44" class="lbl">North Ave</text>'
        '<line x1="50" y1="210" x2="352" y2="210" class="st"/>'
        '<text x="356" y="214" class="lbl">Roosevelt Rd</text>'
        '<text x="356" y="130" class="lbl">Chicago &#8594;</text>'
        '<text x="212" y="-5" class="lbl">Chicago &#8594;</text>'
        '</svg>')
    return (
        '<figure class="area-map">'
        f'<div class="map-box">{svg}</div>'
        '<figcaption>Simplified map, not to scale. Tap a town for local details. '
        f'<button type="button" class="map-load" data-src="{MAP_EMBED}">Open interactive map</button>'
        f'<noscript><a href="https://www.google.com/maps/search/Oak+Park,+IL">View on Google Maps</a></noscript>'
        '</figcaption></figure>')


def tokens(s):
    """Expand content tokens into HTML."""
    if not s:
        return ""
    s = s.replace("{{CALL}}", f'<a class="tel" href="tel:{C.PHONE_TEL}">{C.PHONE_DISPLAY}</a>')
    s = s.replace("{{PHONE}}", C.PHONE_DISPLAY).replace("{{TEL}}", C.PHONE_TEL)
    s = s.replace("{{EMAIL}}", C.PUBLIC_EMAIL).replace("{{HOURS}}", C.BUSINESS_HOURS)
    s = IMG_RE.sub(lambda m: figure(m.group(1), m.group(2), m.group(3)), s)
    s = s.replace("{{AREAMAP}}", area_map())
    s = VERIFY_RE.sub(lambda m: f'<mark class="verify">[VERIFY: {m.group(1)}]</mark>', s)
    return s


def plain(s):
    """Plain text for titles, meta and schema."""
    if not s:
        return ""
    s = s.replace("{{CALL}}", C.PHONE_DISPLAY).replace("{{PHONE}}", C.PHONE_DISPLAY)
    s = s.replace("{{TEL}}", C.PHONE_TEL).replace("{{EMAIL}}", C.PUBLIC_EMAIL)
    s = s.replace("{{HOURS}}", C.BUSINESS_HOURS)
    s = IMG_RE.sub("", s)
    s = TAG_RE.sub(" ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def words(s):
    return len(re.findall(r"[A-Za-z0-9’'&-]+", plain(s)))


# --------------------------------------------------------------------------
# Shared blocks
# --------------------------------------------------------------------------
def nav(current, est="#estimate"):
    def li(path, label):
        cur = ' aria-current="page"' if path == current else ""
        return f'<li><a href="{path}"{cur}>{label}</a></li>'

    svc = "".join(li(f"/{s['slug']}/", s["name"]) for s in C.SERVICES)
    twn = "".join(li(f"/{t['slug']}/", f"{t['name']}, IL") for t in C.TOWNS)
    gds = li("/guides/", "All guides") + "".join(
        li(f"/guides/{g['slug']}/", g["name"]) for g in C.GUIDES)
    return f"""
<a class="skip" href="#main">Skip to content</a>
<div class="mobile-bar">
  <a class="btn btn-call" href="tel:{C.PHONE_TEL}">{PHONE_ICON} Call Now</a>
  <a class="btn btn-est" href="{est}">Get Free Estimate</a>
</div>
<header class="site-header">
  <div class="wrap hdr">
    <a class="logo" href="/">West Suburbs <span>Sewer Pros</span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav id="nav" class="nav" aria-label="Main">
      <ul>
        <li class="has-dd"><a href="/#services">Services</a><ul class="dd">{svc}</ul></li>
        <li class="has-dd"><a href="/#areas">Areas We Serve</a><ul class="dd">{twn}</ul></li>
        <li class="has-dd"><a href="/guides/">Guides</a><ul class="dd">{gds}</ul></li>
        <li><a href="/contact/"{' aria-current="page"' if current == '/contact/' else ''}>Contact</a></li>
      </ul>
    </nav>
    <a class="btn btn-call hdr-call" href="tel:{C.PHONE_TEL}">{PHONE_ICON} {C.PHONE_DISPLAY}</a>
  </div>
</header>"""


def footer():
    svc = "".join(f'<li><a href="/{s["slug"]}/">{s["name"]}</a></li>' for s in C.SERVICES)
    twn = "".join(f'<li><a href="/{t["slug"]}/">Sewer repair in {t["name"]}, IL</a></li>' for t in C.TOWNS)
    gds = "".join(f'<li><a href="/guides/{g["slug"]}/">{g["name"]}</a></li>' for g in C.GUIDES)
    return f"""
<footer class="site-footer">
  <div class="wrap">
    <div class="fcols">
      <div>
        <p class="flogo">West Suburbs <span>Sewer Pros</span></p>
        <p>{C.TAGLINE}</p>
        <p><a class="btn btn-call" href="tel:{C.PHONE_TEL}">{PHONE_ICON} {C.PHONE_DISPLAY}</a></p>
        <p>Phones answered {tokens(C.BUSINESS_HOURS)}. After hours, leave a message or send the form and we'll call first thing.</p>
      </div>
      <div><h2 class="fh">Services</h2><ul>{svc}</ul></div>
      <div><h2 class="fh">Areas We Serve</h2><ul>{twn}</ul></div>
      <div><h2 class="fh">Guides</h2><ul>{gds}</ul>
        <h2 class="fh">Company</h2><ul><li><a href="/about/">About us</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy-policy/">Privacy policy</a></li></ul></div>
    </div>
    <div class="disclosure">
      <p><strong>{C.DISCLOSURE}</strong> {C.BRAND} is a referral service that connects homeowners with those contractors.</p>
      <p>&copy; {C.PUBLISHED[:4]} {C.BRAND} &middot; <a href="/privacy-policy/">Privacy Policy</a></p>
    </div>
  </div>
</footer>"""


def form(page):
    path = page["path"]
    sel_problem = page.get("problem", "")
    sel_town = page.get("town", "")
    towns = [t["name"] for t in C.TOWNS] + ["Other west suburb"]
    t_opts = "".join(
        f'<option{" selected" if t == sel_town else ""}>{t}</option>' for t in towns)
    p_opts = "".join(
        f'<option{" selected" if p == sel_problem else ""}>{p}</option>' for p in C.FORM_PROBLEMS)
    u_opts = "".join(
        f'<label class="radio"><input type="radio" name="Urgent" value="{u}"> {u}</label>'
        for u in C.FORM_URGENCY)
    return f"""
<aside class="estimate" id="estimate" aria-labelledby="estimate-h">
  <div class="form-card">
    <h2 id="estimate-h">Get a Free Estimate</h2>
    <p class="form-sub">Rather talk now? Call <a class="tel" href="tel:{C.PHONE_TEL}">{C.PHONE_DISPLAY}</a></p>
    <form action="{C.FORM_ACTION}" method="POST" data-ajax="{C.FORM_ACTION}" data-next="{C.DOMAIN}/thank-you/">
      <input type="hidden" name="access_key" value="{C.WEB3FORMS_KEY}">
      <input type="hidden" name="subject" value="New sewer lead: {esc(plain(page['h1']))}">
      <input type="hidden" name="from_name" value="{C.BRAND} website">
      <input type="hidden" name="redirect" value="{C.DOMAIN}/thank-you/">
      <input type="hidden" name="Page" value="{C.DOMAIN}{path}">
      <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label for="f-name">Name</label>
      <input id="f-name" name="Name" type="text" autocomplete="name" required>
      <label for="f-phone">Phone</label>
      <input id="f-phone" name="Phone" type="tel" autocomplete="tel" inputmode="tel" required>
      <label for="f-email">Email <span class="opt">(optional)</span></label>
      <input id="f-email" name="email" type="email" autocomplete="email" inputmode="email">
      <label for="f-town">Town</label>
      <select id="f-town" name="Town"><option value="">Choose your town</option>{t_opts}</select>
      <label for="f-problem">Problem</label>
      <select id="f-problem" name="Problem"><option value="">What's going on?</option>{p_opts}</select>
      <fieldset><legend>Urgent?</legend>{u_opts}</fieldset>
      <label for="f-msg">Message <span class="opt">(optional)</span></label>
      <textarea id="f-msg" name="Message" rows="3" placeholder="e.g. water coming up through the floor drain"></textarea>
      <button class="btn btn-submit" type="submit">Get My Free Estimate</button>
      <p class="form-msg" role="alert" hidden></p>
      <p class="fine">We'll call you within 15 minutes during business hours. By submitting, you agree to be contacted about your request. <a href="/privacy-policy/">Privacy policy</a>.</p>
    </form>
  </div>
</aside>"""


def heading_case(t):
    """Title-case a short label for a heading, keeping small words lowercase."""
    small = {"and", "or", "of", "the", "in", "a", "an", "to", "for"}
    return " ".join(w if (i and w in small) else w[:1].upper() + w[1:]
                    for i, w in enumerate(t.split(" ")))


def service_town_block(page):
    """Every service page links to every town page."""
    s = page["service_ref"]
    cards = "".join(
        f'<div class="card"><h3><a href="/{t["slug"]}/">{s["short"]} in {t["name"]}, IL</a></h3>'
        f'<p>{t["blurb"]}</p></div>' for t in C.TOWNS)
    return (f'<section><h2>{heading_case(s["short"])} Across Oak Park &amp; the West Suburbs</h2>'
            f'<p>Contractors in our network serve these towns. Each town page covers local housing, '
            f'permits and common sewer problems.</p><div class="cards">{cards}</div></section>')


def town_service_block(page):
    """Every town page links to every service page."""
    t = page["town_ref"]
    cards = "".join(
        f'<div class="card"><h3><a href="/{s["slug"]}/">{s["short"]} in {t["name"]}</a></h3>'
        f'<p>{s["blurb"]}</p></div>' for s in C.SERVICES)
    gl = "".join(f'<li><a href="/guides/{g["slug"]}/">{g["name"]}</a></li>' for g in C.GUIDES)
    others = ", ".join(f'<a href="/{o["slug"]}/">{o["name"]}</a>' for o in C.TOWNS if o is not t)
    return (f'<section><h2>Sewer Services in {t["name"]}</h2><div class="cards">{cards}</div>'
            f'<h3>Helpful guides for {t["name"]} homeowners</h3><ul class="linklist">{gl}</ul>'
            f'<p>Also serving nearby {others}.</p></section>')


def guide_service_box(page):
    s = page["service_ref"]
    return (f'<div class="note"><strong>Need help now?</strong> See our '
            f'<a href="/{s["slug"]}/">{s["name"]}</a> page, or call {{{{CALL}}}} '
            f'for a free estimate in Oak Park, Berwyn, Forest Park, River Forest or Elmwood Park.</div>')


# --------------------------------------------------------------------------
# Schema
# --------------------------------------------------------------------------
def org_schema():
    org = {
        "@type": "Organization",
        "@id": C.DOMAIN + "/#org",
        "name": C.BRAND,
        "url": C.DOMAIN + "/",
        "telephone": C.PHONE_TEL,
        "description": ("Connects homeowners in Oak Park and the west suburbs of Chicago with "
                        "independent, licensed and insured local sewer contractors."),
        "areaServed": [{"@type": "City", "name": f"{t['name']}, IL",
                        "containedInPlace": {"@type": "State", "name": "Illinois"}} for t in C.TOWNS],
        "contactPoint": {"@type": "ContactPoint", "telephone": C.PHONE_TEL,
                         "contactType": "customer service", "areaServed": "US-IL",
                         "availableLanguage": "English"},
    }
    if C.PUBLIC_EMAIL:
        org["email"] = C.PUBLIC_EMAIL
    return org


def crumbs_of(page):
    return [("Home", "/")] + page.get("crumbs", [])


def lastmod(page):
    """Last-modified date: a page's own "updated" date, else the site-wide update date."""
    return page.get("updated") or getattr(C, "UPDATED", None) or page.get("published") or C.PUBLISHED


def schema(page):
    g = [org_schema()]
    url = C.DOMAIN + page["path"]
    if page["path"] == "/":
        g.append({"@type": "WebSite", "@id": C.DOMAIN + "/#website", "url": C.DOMAIN + "/",
                  "name": C.BRAND, "publisher": {"@id": C.DOMAIN + "/#org"}})
    cr = crumbs_of(page)
    if len(cr) > 1:
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": plain(n), "item": C.DOMAIN + p}
            for i, (n, p) in enumerate(cr)]})
    if page.get("service_schema"):
        ss = page["service_schema"]
        area = ss.get("area") or [t["name"] for t in C.TOWNS]
        g.append({"@type": "Service", "name": ss["name"], "serviceType": ss["type"],
                  "description": plain(page["meta"]), "url": url,
                  "provider": {"@id": C.DOMAIN + "/#org"},
                  "areaServed": [{"@type": "City", "name": f"{a}, IL"} for a in area]})
    if page.get("kind") == "guide":
        g.append({"@type": "Article", "headline": plain(page["h1"]),
                  "description": plain(page["meta"]), "mainEntityOfPage": url,
                  "datePublished": page.get("published", C.PUBLISHED), "dateModified": lastmod(page),
                  "author": {"@id": C.DOMAIN + "/#org"}, "publisher": {"@id": C.DOMAIN + "/#org"},
                  "image": C.DOMAIN + f"/images/{page['hero_img'][0]}.webp" if page.get("hero_img") and os.path.isfile(os.path.join(PHOTOS, page['hero_img'][0] + ".webp")) else None})
        if g[-1]["image"] is None:
            del g[-1]["image"]
    if page.get("faqs"):
        g.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q),
             "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in page["faqs"]]})
    data = {"@context": "https://schema.org", "@graph": g}
    return json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")


# --------------------------------------------------------------------------
# Page renderer
# --------------------------------------------------------------------------
with open(os.path.join(ROOT, "assets", "style.css"), encoding="utf-8") as fh:
    CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", fh.read(), flags=re.S))

JS = ("document.querySelectorAll('.map-load').forEach(function(b){b.addEventListener('click',function(){"
      "var f=document.createElement('iframe');f.src=b.dataset.src;f.title='Map of Oak Park, Berwyn, Forest Park, River Forest and Elmwood Park, IL';"
      "f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.className='map-frame';"
      "var box=b.closest('.area-map').querySelector('.map-box');box.innerHTML='';box.appendChild(f);b.remove()})});"
      "document.querySelector('.menu-toggle').addEventListener('click',function(){"
      "var n=document.getElementById('nav'),o=n.classList.toggle('open');"
      "this.setAttribute('aria-expanded',o)});"
      # Fast form submit: send in the background (keepalive survives navigation)
      # and go to the thank-you page as soon as Web3Forms confirms, or after
      # FORM_MAX_WAIT ms at most. If the request fails, fall back to a normal post.
      # A missing required field shows a plain message under the button.
      "document.querySelectorAll('form[data-ajax]').forEach(function(f){"
      "var b=f.querySelector('[type=submit]'),m=f.querySelector('.form-msg');"
      "function say(t){if(m){m.textContent=t;m.hidden=!t}}"
      "f.addEventListener('invalid',function(e){say('Please add your '+(e.target.name||'details').toLowerCase()+' so we can call you back.')},true);"
      "f.addEventListener('submit',function(e){"
      "if(!window.fetch||!window.FormData)return;e.preventDefault();say('');"
      "var done=0;b.disabled=true;b.textContent='Sending\u2026';"
      "function go(){if(!done){done=1;location.href=f.dataset.next}}"
      "function post(){if(!done){done=1;f.removeAttribute('data-ajax');HTMLFormElement.prototype.submit.call(f)}}"
      "try{fetch(f.dataset.ajax,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'},keepalive:true})"
      ".then(function(r){return r.json()}).then(function(j){if(!j.success)throw 0;go()}).catch(post)}catch(x){post()}"
      "setTimeout(go," + str(C.FORM_MAX_WAIT) + ")})});")


def render(page, draft=False):
    CURRENT["path"] = ("drafts:" if draft else "") + page["path"]
    est = "#estimate" if page.get("form", True) else "/contact/#estimate"
    title = plain(page["title"])
    meta = plain(page["meta"])
    url = C.DOMAIN + page["path"]
    robots = '<meta name="robots" content="noindex, follow">' if (page.get("noindex") or draft) else \
        '<meta name="robots" content="index, follow, max-image-preview:large">'

    cr = crumbs_of(page)
    crumbs_html = ""
    if len(cr) > 1:
        items = "".join(
            (f'<li><a href="{p}">{n}</a></li>' if i < len(cr) - 1 else f'<li aria-current="page">{n}</li>')
            for i, (n, p) in enumerate(cr))
        crumbs_html = f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'

    hero_img = ""
    if page.get("hero_img"):
        stem, alt, label = page["hero_img"]
        hero_img = f'<div class="hero-img">{figure(stem, alt, label, eager=True)}</div>'

    trust = "".join(f"<li>{t}</li>" for t in C.TRUST)
    hero = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      {crumbs_html}
      <h1>{page['h1']}</h1>
      <p class="lede">{tokens(page.get('lede', ''))}</p>
      <div class="cta-row">
        <a class="btn btn-call btn-lg" href="tel:{C.PHONE_TEL}">{PHONE_ICON} Call {C.PHONE_DISPLAY}</a>
        <a class="btn btn-ghost btn-lg" href="{est}">Get Free Estimate</a>
      </div>
      <ul class="trust">{trust}</ul>
    </div>
    {hero_img}
  </div>
</section>"""

    alert = ""
    if page.get("emergency"):
        alert = (f'<div class="alert"><div class="wrap"><strong>Sewage backing up right now?</strong> '
                 f'Stop running water, flushing and doing laundry, stay out of standing water, and call '
                 f'<a class="tel" href="tel:{C.PHONE_TEL}">{C.PHONE_DISPLAY}</a>. '
                 f'<a href="/sewer-backup-basement/">What to do first &rarr;</a></div></div>')

    body = tokens(page.get("body", ""))
    kind = page.get("kind")
    if kind == "service":
        body += tokens(service_town_block(page))
    elif kind in ("town", "draft"):
        body += tokens(town_service_block(page))
    elif kind == "guide" and page.get("service_ref"):
        body = tokens(guide_service_box(page)) + body + tokens(guide_service_box(page))

    show_form = page.get("form", True)
    layout = (f'<div class="wrap layout"><article class="content">{body}</article>'
              f'{form(page) if show_form else ""}</div>')

    faq_html = ""
    if page.get("faqs"):
        items = "".join(f'<div class="faq-item"><h3>{q}</h3>{tokens(a)}</div>' for q, a in page["faqs"])
        faq_html = (f'<section class="faq" id="faq"><div class="wrap">'
                    f'<h2>{page.get("faq_heading", "Frequently Asked Questions")}</h2>{items}</div></section>')

    final = ""
    if page.get("final_cta", True):
        final = f"""
<section class="final-cta">
  <div class="wrap">
    <h2>{page.get('cta_heading', 'Get Your Sewer Problem Handled Today')}</h2>
    <p>{tokens(page.get('cta_text', 'Talk to a real person about what is happening. A licensed local contractor can usually get a camera on the problem the same day.'))}</p>
    <div class="cta-row">
      <a class="btn btn-call btn-lg" href="tel:{C.PHONE_TEL}">{PHONE_ICON} Call {C.PHONE_DISPLAY}</a>
      <a class="btn btn-ghost btn-lg" href="{est}">Get Free Estimate</a>
    </div>
  </div>
</section>"""

    draft_banner = ""
    if draft:
        draft_banner = ('<div class="draft-banner">DRAFT &ndash; phase 2 template. Not published. '
                        'Write the unique sections, then move this town into TOWNS in config.py.</div>')

    og_img = C.DOMAIN + ("/images/og-default.jpg" if os.path.isfile(os.path.join(PHOTOS, "og-default.jpg")) else C.OG_IMAGE)
    word_count = words(body) + sum(words(q) + words(a) for q, a in page.get("faqs", []))
    page["_words"] = word_count

    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{url}">
{robots}
<meta name="theme-color" content="#0B2545">
<meta property="og:type" content="{'article' if kind == 'guide' else 'website'}">
<meta property="og:site_name" content="{C.BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
<script type="application/ld+json">
{schema(page)}
</script>
</head>
<body>
{draft_banner}{nav(page['path'], est)}
<main id="main">
{alert}{hero}
{layout}
{faq_html}
{final}
</main>
{footer()}
<script>{JS}</script>
</body>
</html>
"""
    return doc


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------
def write(base, path, content):
    rel = path.strip("/")
    target = os.path.join(base, rel, "index.html") if rel else os.path.join(base, "index.html")
    if path.endswith(".html"):
        target = os.path.join(base, rel)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def placeholder_svg(stem, label):
    lines, cur = [], ""
    for w in label.split():
        if len(cur) + len(w) + 1 > 40:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    texts = "".join(
        f'<text x="600" y="{420 + i * 52}" text-anchor="middle" font-family="Arial,sans-serif" '
        f'font-size="38" fill="#0B2545">{esc(l)}</text>' for i, l in enumerate(lines[:5]))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" width="1200" height="800">'
            f'<rect width="1200" height="800" fill="#e4e9f0"/>'
            f'<rect x="30" y="30" width="1140" height="740" fill="none" stroke="#0B2545" '
            f'stroke-width="4" stroke-dasharray="18 12"/>'
            f'<text x="600" y="330" text-anchor="middle" font-family="Arial,sans-serif" font-size="60" '
            f'font-weight="700" fill="#F26B1D">[REPLACE IMAGE]</text>{texts}'
            f'<text x="600" y="730" text-anchor="middle" font-family="Arial,sans-serif" font-size="26" '
            f'fill="#5a6675">{esc(stem)}.webp</text></svg>')


def main():
    for d in (OUT, DRAFTS_OUT):
        if os.path.isdir(d):
            shutil.rmtree(d)
    os.makedirs(os.path.join(OUT, "images"))

    pages = home.PAGES + services.PAGES + towns.PAGES + guides.PAGES + utility.PAGES
    draft_pages = drafts.PAGES

    problems = []
    for p in pages:
        write(OUT, p["path"], render(p))
    for p in draft_pages:
        write(DRAFTS_OUT, p["path"], render(p, draft=True))

    # Placeholder images
    IMAGES.setdefault("og-default", {"label": "Social share image 1200x630: West Suburbs Sewer Pros logo + phone on navy",
                                     "alt": "", "pages": ["(Open Graph image, all pages)"]})
    os.makedirs(os.path.join(DRAFTS_OUT, "images"), exist_ok=True)
    if os.path.isdir(PHOTOS):
        for fn in os.listdir(PHOTOS):
            if fn.lower().endswith((".webp", ".jpg", ".png")):
                shutil.copy2(os.path.join(PHOTOS, fn), os.path.join(OUT, "images", fn))
    for stem, rec in IMAGES.items():
        if os.path.isfile(os.path.join(PHOTOS, f"{stem}.webp")) or (stem == "og-default" and os.path.isfile(os.path.join(PHOTOS, "og-default.jpg"))):
            continue
        draft_only = all(p.startswith("drafts:") for p in rec["pages"])
        base = DRAFTS_OUT if draft_only else OUT
        with open(os.path.join(base, "images", f"{stem}.svg"), "w", encoding="utf-8") as fh:
            fh.write(placeholder_svg(stem, rec["label"]))

    # Verbatim files (e.g. Google Search Console verification): static/ -> public/
    static_dir = os.path.join(ROOT, "static")
    if os.path.isdir(static_dir):
        for fn in os.listdir(static_dir):
            shutil.copy2(os.path.join(static_dir, fn), os.path.join(OUT, fn))

    # Static files
    with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" '
                 'rx="12" fill="#0B2545"/><path d="M14 40h36v8H14z" fill="#F26B1D"/><path d="M22 16h20v24H22z" '
                 'fill="#fff"/></svg>')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {C.DOMAIN}/sitemap.xml\n")
    urls = "".join(
        f"  <url><loc>{C.DOMAIN}{p['path']}</loc><lastmod>{lastmod(p)}</lastmod></url>\n"
        for p in pages if not p.get("noindex") and p["path"].endswith("/"))
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(OUT, "_headers"), "w", encoding="utf-8") as fh:
        fh.write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
                 "  X-Frame-Options: SAMEORIGIN\n\n/images/*\n  Cache-Control: public, max-age=31536000\n\n"
                 "/thank-you/*\n  X-Robots-Tag: noindex\n")

    # ---- Checks ---------------------------------------------------------
    sample_phone = "(708) 555-0123"
    print(f"{'PATH':45} {'TITLE':>5} {'META':>5} {'WORDS':>6}")
    for p in pages + draft_pages:
        t = plain(p["title"]).replace(C.PHONE_DISPLAY, sample_phone)
        m = plain(p["meta"]).replace(C.PHONE_DISPLAY, sample_phone)
        flag = ""
        if len(t) > 60:
            flag += " TITLE>60"
        if len(m) > 155:
            flag += " META>155"
        if "{{PHONE}}" not in p["meta"] and p.get("kind") not in ("thanks",):
            flag += " META-NO-PHONE"
        if flag:
            problems.append(p["path"] + flag)
        print(f"{p['path']:45} {len(t):5} {len(m):5} {p.get('_words', 0):6}{flag}")
    titles = [plain(p["title"]) for p in pages]
    metas = [plain(p["meta"]) for p in pages]
    if len(set(titles)) != len(titles):
        problems.append("Duplicate title tags")
    if len(set(metas)) != len(metas):
        problems.append("Duplicate meta descriptions")

    write_placeholders(pages, draft_pages)
    print(f"\nBuilt {len(pages)} pages -> public/, {len(draft_pages)} drafts -> drafts/, "
          f"{len(IMAGES)} placeholder images.")
    if problems:
        print("WARNINGS:\n  " + "\n  ".join(problems))
    else:
        print("All titles < 60 chars, metas < 155 chars, all unique.")


def write_placeholders(pages, draft_pages):
    out = ["# Placeholders to fill before launch", "",
           "Auto-generated by `python build.py`. Re-run the build after each fix; this file shrinks as you go.", "",
           "## 1. Global settings (config.py)", "",
           f"- `PHONE_DISPLAY` = `{C.PHONE_DISPLAY}` (shown on every page, all CTAs)",
           f"- `PHONE_TEL` = `{C.PHONE_TEL}` (tel: links + schema)",
           f"- `WEB3FORMS_KEY` = `{C.WEB3FORMS_KEY}` (form delivery via Web3Forms)",
           f"- `PUBLIC_EMAIL` = `{C.PUBLIC_EMAIL}` (shown on privacy page + schema; blank = hidden)",
           f"- `BUSINESS_HOURS` = `{C.BUSINESS_HOURS}`", "",
           "## 2. [VERIFY] items, by page", ""]
    total = 0
    for p in pages:
        src = p.get("body", "") + p.get("lede", "") + "".join(q + a for q, a in p.get("faqs", []))
        found = list(OrderedDict.fromkeys(VERIFY_RE.findall(src)))
        if found:
            out.append(f"### {p['path']}")
            out += [f"- [ ] {v}" for v in found]
            out.append("")
            total += len(found)
    out.insert(out.index("## 2. [VERIFY] items, by page") + 1, f"\n{total} items on live pages.\n")
    out += ["## 3. [REPLACE IMAGE] items", "",
            "Each still shows a generated SVG placeholder. Save the real photo as "
            "`assets/images/<file>.webp` (1200x800, under about 150 KB) and rebuild; the build uses it automatically. "
            "The social share image goes in as `assets/images/og-default.jpg` (1200x630). "
            "Use photos you own or have licensed.", "",
            "| File | What the photo should show | Alt text (already set) | Used on |",
            "|---|---|---|---|"]
    for stem, rec in IMAGES.items():
        if os.path.isfile(os.path.join(PHOTOS, f"{stem}.webp")) or (stem == "og-default" and os.path.isfile(os.path.join(PHOTOS, "og-default.jpg"))):
            continue
        out.append(f"| `{stem}.webp` | {rec['label']} | {rec['alt']} | {', '.join(rec['pages'])} |")
    out += ["", "## 4. Phase 2 drafts (`/drafts/`, unpublished)", "",
            "Each draft has [WRITE] and [VERIFY] sections to replace with real local detail before "
            "publishing. Don't publish them with copy/pasted text from another town.", ""]
    for p in draft_pages:
        src = p.get("body", "") + "".join(q + a for q, a in p.get("faqs", []))
        n_v = len(VERIFY_RE.findall(src))
        n_w = src.count("[WRITE")
        out.append(f"- `{p['path']}`: {n_w} [WRITE] sections, {n_v} [VERIFY] items")
    with open(os.path.join(ROOT, "PLACEHOLDERS.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
