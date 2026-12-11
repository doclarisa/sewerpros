# West Suburbs Sewer Pros: westsuburbssewerpros.com

Static, SEO-focused lead-generation site. There's no framework, no web fonts and no tracking scripts. Each page is a single HTML file with inlined CSS (about 35 KB uncompressed, much smaller gzipped).

## Build

```bash
python build.py
```

Requires Python 3.8+ with no packages. Output:

| Folder / file | What it is |
|---|---|
| `public/` | **The live site.** Upload this folder to the host. |
| `drafts/` | Phase 2 town templates (noindex, unlinked, not in sitemap). **Do not upload.** |
| `PLACEHOLDERS.md` | Every `[VERIFY]` and `[REPLACE IMAGE]` item, regenerated on each build. |

The build prints title and meta lengths and word counts, and warns if a title is over 60 characters, a meta description is over 155, or anything is duplicated.

## Where things live

| Edit this | To change |
|---|---|
| `config.py` | Phone, email, hours, towns, services, guides, trust bullets, disclosure |
| `content/home.py` | Home page |
| `content/services.py` | 6 service pages |
| `content/towns.py` | 4 town pages (Oak Park, Berwyn, Forest Park, River Forest) |
| `content/guides.py` | `/guides/` hub + 5 guides |
| `content/utility.py` | Contact, About, Privacy, Thank-you, 404 |
| `content/drafts.py` | Phase 2 town templates |
| `assets/style.css` | All styles (inlined into each page at build) |
| `static/` | Files copied to the site root unchanged (e.g. Google Search Console verification file) |
| `build.py` | Layout, nav, footer, form, schema, sitemap, robots.txt |

Content tokens: `{{CALL}}` (click-to-call link), `{{PHONE}}`, `{{EMAIL}}`, `{{HOURS}}`,
`{{IMG:file-stem|alt text|what the photo should show}}`, and `[VERIFY: note]` (rendered as a
yellow highlight so it can't be missed on the page).

## Before launch

1. In `config.py` set `PHONE_DISPLAY`, `PHONE_TEL`, `EMAIL`, `BUSINESS_HOURS`.
2. Work through `PLACEHOLDERS.md`. Real photos go in `assets/images/<name>.webp` (1200x800); the build copies them
   to `public/images/` and uses them instead of the SVG placeholders. Social image: `assets/images/og-default.jpg` (1200x630).
   Search the rendered site for `VERIFY` before going live. There should be none left.
3. `python build.py`
4. **Activate the form:** the form posts to FormSubmit (`https://formsubmit.co/<EMAIL>`).
   Submit the form once on the live site, then click the activation link FormSubmit emails you.
   After activation, FormSubmit gives you a random alias string. Using it in `FORM_ACTION`
   keeps your email address out of the page source.
5. Deploy `public/` (Netlify, Cloudflare Pages or Vercel: set the publish directory to `public`, no build command
   needed if you commit the built output, or build command `python build.py`).
6. Submit `https://westsuburbssewerpros.com/sitemap.xml` in Google Search Console.

## SEO features built in

- Unique title (<60) and meta description (<155, with phone CTA) on every page
- One H1 per page, H2/H3 hierarchy, primary keyword in H1, title, URL, first 100 words and an H2
- JSON-LD: `Organization` (areaServed = each town, **no address**), `WebSite`, `Service`, `FAQPage`,
  `BreadcrumbList`, `Article` on guides. No `LocalBusiness` and no fake address.
- Every service page links to every town page and vice versa; guides link to their service page
- Breadcrumbs, canonical tags, Open Graph, `sitemap.xml`, `robots.txt`, noindex on thank-you/404/drafts

## Publishing a phase 2 town

Write unique content for every `[WRITE]` / `[VERIFY]` in `content/drafts.py` (no reused paragraphs
from other towns), move that page into `content/towns.py`, and move the town from `PHASE2_TOWNS`
to `TOWNS` in `config.py`. Nav, footer, form dropdown, cross-links, schema and sitemap update
automatically.
