"""
Site-wide settings for West Suburbs Sewer Pros.

Fill in the placeholders below, then run:  python build.py
Every page, the schema markup, the form and the sitemap pick up the new values.
"""

DOMAIN = "https://westsuburbssewerpros.com"
BRAND = "West Suburbs Sewer Pros"

# --- PLACEHOLDERS: replace before launch -----------------------------------
PHONE_DISPLAY = "(773) 946-5858"   # e.g. "(708) 555-0123"
PHONE_TEL = "+17739465858"                  # e.g. "+17085550123" (used in tel: links + schema)
EMAIL = ""   # FormSubmit inbox. Not needed once FORMSUBMIT_ID is set; kept blank so it stays out of this public repo.
BUSINESS_HOURS = "Mon–Sat, 7 am–7 pm"
# ----------------------------------------------------------------------------

# Form handler. FormSubmit.co emails each submission to EMAIL and redirects
# to /thank-you/. FORMSUBMIT_ID is the random alias from FormSubmit's
# activation email; it replaces the email address in the form's action so the
# inbox address never appears in the page source.
FORMSUBMIT_ID = "cdf28a92423ca6f725daae43336c209e"
FORM_ACTION = "https://formsubmit.co/" + (FORMSUBMIT_ID or EMAIL)
# With JavaScript on, the form posts to FormSubmit's AJAX endpoint in the
# background instead, so visitors reach /thank-you/ in a second or two rather
# than waiting on FormSubmit's slow redirect. FORM_MAX_WAIT (ms) caps the wait.
FORM_AJAX = "https://formsubmit.co/ajax/" + (FORMSUBMIT_ID or EMAIL)
FORM_MAX_WAIT = 3000

# Email shown publicly (privacy page + schema). Leave "" to keep the inbox
# private; set it to a business address (e.g. info@westsuburbssewerpros.com)
# once you have one.
PUBLIC_EMAIL = ""

# Real photos live in assets/images/<name>.webp (1200x800). Any image without
# a photo there gets a generated SVG placeholder. Social share image:
# assets/images/og-default.jpg (1200x630); until it exists, this SVG is used.
OG_IMAGE = "/images/og-default.svg"

TAGLINE = "Serving Oak Park & the West Suburbs"
DISCLOSURE = ("Services are performed by independent, licensed and insured "
              "local sewer contractors.")

TRUST = ["Same-day service", "Free camera inspection quote",
         "Licensed &amp; insured contractors", "Upfront pricing"]

# Phase 1 towns (published)
TOWNS = [
    {"slug": "oak-park-il", "name": "Oak Park", "gov": "Village of Oak Park",
     "blurb": "Victorian, Prairie and Foursquare homes with long clay laterals and big parkway trees."},
    {"slug": "berwyn-il", "name": "Berwyn", "gov": "City of Berwyn",
     "blurb": "Brick bungalows and two-flats, where basement floor-drain backups are a common call."},
    {"slug": "forest-park-il", "name": "Forest Park", "gov": "Village of Forest Park",
     "blurb": "Worker cottages, two-flats and bungalows on tight lots near Madison Street."},
    {"slug": "river-forest-il", "name": "River Forest", "gov": "Village of River Forest",
     "blurb": "Larger historic homes, deep lots and mature elms and oaks with roots to match."},
]

# Phase 2 towns: draft templates are built into /drafts/ (not published,
# not in the sitemap, not linked). Move a town into TOWNS when it's ready.
PHASE2_TOWNS = [
    {"slug": "elmhurst-il", "name": "Elmhurst", "gov": "City of Elmhurst"},
    {"slug": "villa-park-il", "name": "Villa Park", "gov": "Village of Villa Park"},
    {"slug": "cicero-il", "name": "Cicero", "gov": "Town of Cicero"},
    {"slug": "maywood-il", "name": "Maywood", "gov": "Village of Maywood"},
    {"slug": "riverside-il", "name": "Riverside", "gov": "Village of Riverside"},
    {"slug": "brookfield-il", "name": "Brookfield", "gov": "Village of Brookfield"},
    {"slug": "la-grange-il", "name": "La Grange", "gov": "Village of La Grange"},
]

SERVICES = [
    {"slug": "sewer-line-repair", "name": "Sewer Line Repair &amp; Replacement",
     "short": "Sewer line repair", "problem": "Sewer line repair or replacement",
     "blurb": "Spot repairs and full replacement of broken, sagging or root-filled sewer lines."},
    {"slug": "sewer-rodding", "name": "Sewer Rodding",
     "short": "Sewer rodding", "problem": "Rodding",
     "blurb": "Clear backups, slow drains and tree roots from your main sewer line."},
    {"slug": "sewer-camera-inspection", "name": "Sewer Camera Inspection",
     "short": "Sewer camera inspection", "problem": "Camera inspection",
     "blurb": "See exactly what's wrong before you pay for a repair, or before you buy a house."},
    {"slug": "overhead-sewer", "name": "Overhead Sewer Systems",
     "short": "Overhead sewer installation", "problem": "Overhead sewer",
     "blurb": "Flood control that keeps city sewer water from coming up into your basement."},
    {"slug": "sewer-backup-basement", "name": "Basement Flooding &amp; Sewer Backup",
     "short": "Sewer backup cleanup and repair", "problem": "Sewer backup",
     "blurb": "What to do right now, what caused it, and how to stop it from happening again."},
    {"slug": "trenchless-sewer-repair", "name": "Trenchless Sewer Repair",
     "short": "Trenchless sewer repair", "problem": "Sewer line repair or replacement",
     "blurb": "Pipe lining and pipe bursting that can save your yard, driveway and parkway tree."},
]

GUIDES = [
    {"slug": "sewer-line-replacement-cost", "name": "Sewer Line Replacement Cost",
     "blurb": "Cost factors, trenchless vs. dig, and what drives the price up or down."},
    {"slug": "overhead-sewer-cost", "name": "Overhead Sewer Cost",
     "blurb": "What goes into an overhead sewer conversion and how rebates can offset it."},
    {"slug": "tree-roots-in-sewer-line", "name": "Tree Roots in Sewer Line",
     "blurb": "Warning signs, how roots get in, and the options for getting them out for good."},
    {"slug": "sewer-rodding-cost", "name": "Sewer Rodding Cost",
     "blurb": "What a rodding visit includes, what changes the price, and when rodding isn't enough."},
    {"slug": "clay-sewer-pipe-replacement", "name": "Clay Sewer Pipe Replacement",
     "blurb": "Why so many west-suburb homes still have clay tile pipe, and your options."},
]

FORM_PROBLEMS = ["Sewer backup", "Slow drains", "Sewer line repair or replacement",
                 "Rodding", "Camera inspection", "Overhead sewer", "Other"]
FORM_URGENCY = ["Yes, today", "This week", "Just getting quotes"]

# Date stamped on guides (Article schema) and sitemap lastmod
PUBLISHED = "2026-12-11"
