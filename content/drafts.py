"""
Phase 2 town page templates. Built to ./drafts/ with noindex, not in the
sitemap and not linked from the live site.

To publish a town: replace every [WRITE ...] and [VERIFY ...] with real,
town-specific content (no copy/paste from other town pages), then move the
town dict from PHASE2_TOWNS to TOWNS in config.py and move its entry from
this file into content/towns.py.
"""
import config as C

# Starting notes per town. Every item is marked VERIFY; confirm before use.
NOTES = {
    "Elmhurst": {
        "zip": "60126", "county": "DuPage",
        "housing": "[VERIFY: mix of early-1900s homes near downtown, 1920s bungalows and post-war ranches; share built before 1960]",
        "water": "[VERIFY: Salt Creek flooding history; Elmhurst Quarry flood control facility; city stormwater/backup programs]",
        "places": "[VERIFY: downtown Elmhurst / York Street, Elmhurst University, Wilder Park, neighborhoods to list]",
    },
    "Villa Park": {
        "zip": "60181", "county": "DuPage",
        "housing": "[VERIFY: known for early-20th-century kit homes (e.g., Sears homes) plus bungalows and post-war homes]",
        "water": "[VERIFY: Salt Creek / Sugar Creek flooding history; village sewer backup programs]",
        "places": "[VERIFY: Illinois Prairie Path, Ardmore Avenue area, neighborhoods to list]",
    },
    "Cicero": {
        "zip": "60804", "county": "Cook",
        "housing": "[VERIFY: dense bungalows and two-flats, largely 1910s–1930s]",
        "water": "[VERIFY: combined sewers; July 2023 flooding impact; Town of Cicero flood control programs]",
        "places": "[VERIFY: Cermak Road, Hawthorne Works area, neighborhoods to list]",
    },
    "Maywood": {
        "zip": "60153", "county": "Cook",
        "housing": "[VERIFY: historic Victorian homes, bungalows and two-flats; age figures]",
        "water": "[VERIFY: Des Plaines River proximity, sewer type and backup history]",
        "places": "[VERIFY: neighborhoods near Loyola University Medical Center, historic district, streets to list]",
    },
    "Riverside": {
        "zip": "60546", "county": "Cook",
        "housing": "[VERIFY: 19th-century planned village (Olmsted &amp; Vaux) with curving streets and historic homes]",
        "water": "[VERIFY: Des Plaines River flooding history; sewer type; village programs]",
        "places": "[VERIFY: historic district, Riverside Metra / downtown area, neighborhoods to list]",
    },
    "Brookfield": {
        "zip": "60513", "county": "Cook",
        "housing": "[VERIFY: bungalows, frame homes and post-war houses; age figures]",
        "water": "[VERIFY: Salt Creek flooding history; sewer backup programs]",
        "places": "[VERIFY: areas near Brookfield Zoo, Hollywood and Congress Park neighborhoods, streets to list]",
    },
    "La Grange": {
        "zip": "60525", "county": "Cook",
        "housing": "[VERIFY: Victorian and early-1900s homes in the historic district, bungalows elsewhere]",
        "water": "[VERIFY: sewer type, storm backup history, village programs]",
        "places": "[VERIFY: downtown La Grange Road, historic district, neighborhoods to list]",
    },
}


def body(t):
    n = NOTES[t["name"]]
    name = t["name"]
    return f"""
<p>Sewer repair in {name}, IL [WRITE: 80–120 word intro unique to {name}. Lead with the most common sewer problem here and the housing type. Use "sewer repair in {name}" in the first sentence.]</p>
<p><em>Notes: {name}, {n['county']} County, ZIP {n['zip']}. Housing: {n['housing']}.</em></p>

<h2>{name} Homes and Their Sewer Lines</h2>
<p>[WRITE: 150–200 words. Typical housing styles and ages in {name}, lot sizes and setbacks, how long laterals typically are, clay vs. cast iron vs. later PVC.] {n['housing']}</p>

{{{{IMG:sewer-repair-{t['slug']}|Sewer repair at a home in {name}, IL|Typical {name} house style with parkway trees and a sewer contractor at work}}}}

<h2>Common Sewer Problems in {name}</h2>
<p>[WRITE: 150–200 words. Root intrusion from parkway trees, storm backups, cast iron, any {name}-specific issue such as high groundwater or river proximity.]</p>

<h2>Flooding and Sewer Backups in {name}</h2>
<p>[WRITE: 120–180 words. Local flooding history and sewer type.] {n['water']}</p>

<h2>{name} Permits and Inspections</h2>
<p>[WRITE: 80–120 words.] [VERIFY: {t['gov']} permit requirements for sewer repair/replacement and overhead sewers, issuing department, right-of-way permits, fees, inspection steps.]</p>

<h2>Overhead Sewer and Flood Control Programs in {name}</h2>
<p>[WRITE: 60–100 words.] [VERIFY: whether {t['gov']} currently offers a flood control / overhead sewer / backflow valve cost-share program, amount, and how to apply.]</p>

<h2>{name} Neighborhoods We Serve</h2>
<p>[WRITE: list 5–8 real neighborhoods, landmarks or corridors.] {n['places']}</p>
"""


def faqs(t):
    name = t["name"]
    return [
        (f"Do I need a permit for sewer repair in {name}?",
         f"<p>[WRITE answer.] [VERIFY: {t['gov']} permit rules.]</p>"),
        (f"Who is responsible for the sewer line in {name}: me or the {t['gov'].split(' of ')[0].lower()}?",
         f"<p>[WRITE answer.] [VERIFY: {t['gov']} lateral responsibility policy.]</p>"),
        (f"Does {name} offer an overhead sewer rebate?",
         f"<p>[WRITE answer.] [VERIFY: current {t['gov']} program.]</p>"),
        (f"Why does my {name} basement back up during storms?",
         "<p>[WRITE answer specific to local sewer type and flooding history.]</p>"),
        (f"[WRITE: one more {name}-specific question, e.g. about a local housing type or river proximity]",
         "<p>[WRITE answer.]</p>"),
        (f"How fast can a contractor get to {name}?",
         "<p>Same-day service is often available for active backups. Call {{CALL}}.</p>"),
    ]


PAGES = []
for t in C.PHASE2_TOWNS:
    t = dict(t, blurb=f"Sewer repair for {t['name']} homes.")
    PAGES.append({
        "path": f"/{t['slug']}/",
        "kind": "draft",
        "noindex": True,
        "town_ref": t,
        "crumbs": [("Areas We Serve", "/#areas"), (f"{t['name']}, IL", f"/{t['slug']}/")],
        "title": f"Sewer Repair in {t['name']}, IL | Rodding &amp; Repair",
        "meta": f"Sewer repair in {t['name']}, IL: rodding, camera inspection, line repair &amp; overhead sewers. Same-day help. Call {{{{PHONE}}}}.",
        "h1": f"Sewer Repair in {t['name']}, IL",
        "lede": f"[WRITE: one-sentence {t['name']}-specific hook.] Call {{{{CALL}}}}.",
        "hero_img": (f"sewer-repair-{t['slug']}-hero", f"Sewer repair crew at a home in {t['name']}, IL",
                     f"{t['name']} residential street with a sewer contractor at work"),
        "body": body(t),
        "faqs": faqs(t),
        "faq_heading": f"{t['name']} Sewer Repair FAQ",
        "service_schema": {"name": f"Sewer Repair in {t['name']}, IL", "type": "Sewer repair",
                           "area": [t["name"]]},
        "cta_heading": f"Sewer Trouble in {t['name']}? Call Today",
    })
