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
BUSINESS_HOURS = "Mon–Sat, 7 am–7 pm"
# ----------------------------------------------------------------------------

# Form handler: Web3Forms (web3forms.com). Each submission is emailed to the
# inbox the access key was created with. The access key is meant to be public
# (it only allows sending to that inbox), so it's safe in the page source.
WEB3FORMS_KEY = "45fe1323-38bb-4971-8fff-abe374daded1"
FORM_ACTION = "https://api.web3forms.com/submit"
# With JavaScript on, the form is sent in the background and the visitor goes
# to /thank-you/ as soon as Web3Forms confirms, or after FORM_MAX_WAIT ms.
# Without JavaScript it's a normal post that Web3Forms redirects to /thank-you/.
FORM_MAX_WAIT = 4000

# Email shown publicly (privacy page + schema). Leave "" to keep the inbox
# private; set it to a business address (e.g. info@westsuburbssewerpros.com)
# once you have one.
PUBLIC_EMAIL = ""

# Real photos live in assets/images/<name>.webp (1200x800). Any image without
# a photo there gets a generated SVG placeholder. Social share image:
# assets/images/og-default.jpg (1200x630); until it exists, this SVG is used.
OG_IMAGE = "/images/og-default.svg"

TAGLINE = "Serving Oak Park & the West Suburbs"
DISCLOSURE = ("Sewer work is performed by independent contractors, not by us. "
              "Check any contractor's license and insurance before you hire.")

TRUST = ["Same-day service", "Free camera inspection quote",
         "No charge for the referral", "Upfront pricing"]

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
    {"slug": "elmwood-park-il", "name": "Elmwood Park", "gov": "Village of Elmwood Park",
     "blurb": "1920s brick bungalows and two-flats just north of River Forest, with storm backups after heavy rain."},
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
    {"slug": "ejector-pump-replacement-cost", "name": "Ejector Pump Replacement Cost",
     "blurb": "What a new sewage ejector pump costs, signs it's failing, and repair vs. replace."},
    {"slug": "backwater-valve-installation-cost", "name": "Backwater Valve Installation Cost",
     "blurb": "What a backflow valve costs in an older basement, and how village programs help pay."},
    {"slug": "sewer-cleanout-installation-cost", "name": "Sewer Cleanout Installation Cost",
     "blurb": "Inside vs. outside cleanouts, one-way vs. two-way, and why one can cut rodding costs."},
    {"slug": "choose-sewer-company-oak-park", "name": "How to Choose a Sewer Company in Oak Park",
     "blurb": "License and insurance checks, questions to ask, red flags, and companies that serve Oak Park."},
    {"slug": "does-the-village-pay-for-sewer-line-repair", "name": "Does the Village Pay for Sewer Line Repair?",
     "blurb": "Who owns the line under your yard and street, and what each village helps pay for."},
    {"slug": "does-insurance-cover-sewer-line-repair", "name": "Does Insurance Cover Sewer Line Repair?",
     "blurb": "Service line vs. sewer backup coverage, and how to document a claim."},
]

FORM_PROBLEMS = ["Sewer backup", "Slow drains", "Sewer line repair or replacement",
                 "Rodding", "Camera inspection", "Overhead sewer", "Other"]
FORM_URGENCY = ["Yes, today", "This week", "Just getting quotes"]

# Date stamped on guides (Article schema) and sitemap lastmod
PUBLISHED = "2026-12-11"
# Date of the last site-wide content update (sitemap lastmod and dateModified).
# A page can override it with its own "updated" date.
UPDATED = "2026-12-15"
