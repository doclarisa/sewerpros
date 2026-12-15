import config as C

_svc_cards = "".join(
    f'<div class="card"><h3><a href="/{s["slug"]}/">{s["name"]}</a></h3><p>{s["blurb"]}</p></div>'
    for s in C.SERVICES)
_town_cards = "".join(
    f'<div class="card"><h3><a href="/{t["slug"]}/">Sewer Repair in {t["name"]}, IL</a></h3><p>{t["blurb"]}</p></div>'
    for t in C.TOWNS)
_guide_list = "".join(
    f'<li><a href="/guides/{g["slug"]}/">{g["name"]}</a>: {g["blurb"]}</li>' for g in C.GUIDES)

BODY = f"""
<p>If you need sewer repair in Oak Park, Berwyn, Forest Park, River Forest or Elmwood Park, start with a phone call. Tell us what you're seeing: a gurgling floor drain, a slow basement toilet, or water coming up where it shouldn't. We'll connect you with a licensed, insured local sewer contractor who can usually come out the same day. Most people find us by searching "sewer line repair near me" while something is going wrong, so here are the most important things first.</p>

<div class="callout">
<p><strong>If sewage is coming up right now:</strong></p>
<ol>
<li>Stop using water everywhere in the house: no flushing, showers, dishwasher or laundry. Anything you drain upstairs can come out in the basement.</li>
<li>Keep kids and pets out of the water, and don't touch anything electrical while you're standing in it.</li>
<li>Call {{{{CALL}}}}. A contractor can rod the line to get it flowing again, then put a camera in it to find the cause.</li>
</ol>
<p>More detail: <a href="/sewer-backup-basement/">what to do when your basement floods from a sewer backup</a>.</p>
</div>

<section id="services">
<h2>Sewer Repair Services</h2>
<p>Every job starts with finding the actual problem. Usually that means rodding the line if it's blocked, then running a camera through it. From there, you get a written quote before any digging or lining begins.</p>
<div class="cards">{_svc_cards}</div>
</section>

<section id="areas">
<h2>Sewer Line Repair Near Me: Towns We Serve</h2>
<p>We focus on a small group of neighboring towns so the contractors in our network know the local housing, the sewer systems and the village permit offices. Each town page covers local details.</p>
{{{{AREAMAP}}}}
<div class="cards">{_town_cards}</div>
<p>Live just outside these towns, in Maywood, Melrose Park or another nearby suburb? Call anyway. If a contractor in our network covers your street, we'll connect you. If not, we'll tell you.</p>
</section>

{{{{IMG:brick-bungalow-sewer-repair-oak-park|Excavation for sewer line repair in front of a brick bungalow in Oak Park, IL|Older brick bungalow on a west-suburb street with a small excavation in the front yard for sewer repair}}}}

<section>
<h2>Why Older West Suburb Homes Have Sewer Problems</h2>
<p>Most sewer trouble in Oak Park and the surrounding suburbs comes down to age. The pipes under many of these houses are about as old as the houses, and a lot of them went in before 1940. In Oak Park, Berwyn and Forest Park, about half or more of all homes were built before 1940. In River Forest, it's about 4 in 10. Here's what that means underground.</p>

<h3>Homes built before 1940 still have their original sewer laterals</h3>
<p>The pipe from your house to the main sewer is called the lateral, and it is usually the homeowner's responsibility. Many of the bungalows, Foursquares, Victorians and two-flats in these towns are still on their original lateral. A hundred-year-old pipe can work fine for decades, then start failing once it cracks, shifts or fills with roots.</p>

<h3>Clay tile pipe and its weak joints</h3>
<p>Most laterals from that era are vitrified clay tile, laid in short sections that are joined every couple of feet. The clay itself lasts a very long time. The joints are where it fails: the old mortar or packing breaks down, the ground settles, and gaps open up. Water gets out through those gaps, and roots and soil get in. Learn more in our guide to <a href="/guides/clay-sewer-pipe-replacement/">clay sewer pipe replacement</a>.</p>

<h3>Mature parkway trees and root intrusion</h3>
<p>These towns are known for their old street trees, and the parkway is often exactly where your sewer line runs. Roots find the moisture leaking from clay joints, grow inside, and catch toilet paper and grease until the line clogs. Rodding cuts the roots back, but they usually grow back, so repeat backups are common. See <a href="/guides/tree-roots-in-sewer-line/">tree roots in sewer lines</a>.</p>

<h3>Combined sewers and heavy-rain backups</h3>
<p>These towns are served mainly by combined sewers, where one pipe carries both household wastewater and street runoff. In a heavy storm, those mains can fill faster than they drain. When the sewer under the street fills above the level of your basement floor drain, sewage can push back up into the house, even if your own pipe is in perfect shape. That's why flood control such as an <a href="/overhead-sewer/">overhead sewer</a> or a backflow valve matters here.</p>

<h3>Cast iron inside the house</h3>
<p>Inside the house, older homes usually have cast iron stacks and drain lines under the basement floor. After many decades, cast iron can scale up inside, rust through along the bottom, or crack, which causes slow drains and odors even when the outside line is fine. A camera inspection shows which section is actually causing the trouble.</p>
</section>

<section>
<h2>How It Works: From Phone Call to Fixed Sewer</h2>
<ol class="steps">
<li><strong>Call or send the form.</strong> Tell us what's happening and how urgent it is. During business hours, we'll call you back within 15 minutes.</li>
<li><strong>Camera inspection.</strong> A licensed contractor comes out, clears the line if it's blocked, and runs a camera through it to find the actual problem and where it is. The quote for that camera work is free.</li>
<li><strong>Clear, written quote.</strong> You get the repair options, such as rodding, a spot repair, lining or full replacement, with prices up front and no pressure. Ask for a copy of the camera video.</li>
<li><strong>Repair.</strong> The contractor pulls any village permits, makes the repair, and restores the work area. Larger jobs may need a village inspection before the trench is backfilled.</li>
</ol>
</section>

<section>
<h2>What Does Sewer Repair Cost?</h2>
<p>It depends on what the camera finds. Rodding a root clog costs far less than replacing a collapsed line under a parkway tree. Depth, length, access, the repair method and village permit fees all change the price. For typical local ranges and what drives them, see:</p>
<ul>{_guide_list}</ul>
<p>Anyone who quotes a firm repair price over the phone without seeing inside your pipe is guessing. You should get a firm, written price after the camera inspection, before any work starts.</p>
</section>

<section>
<h2>Who You'll Be Working With</h2>
<p>{C.BRAND} is a referral service. We don't send our own crews. We connect homeowners with independent, licensed and insured sewer contractors who work in these towns, so you get one number to call and a fast callback. Before you hire, ask any contractor for their license and proof of insurance. <a href="/about/">More about how we work</a>.</p>
</section>
"""

FAQS = [
    ("Who is responsible for the sewer line: me or the village?",
     "<p>In these towns, the homeowner generally owns and maintains the sewer lateral all the way to the village main, which is often under the middle of the street. The village maintains the main itself. River Forest helps pay for some repairs under the street (see the <a href=\"/river-forest-il/\">River Forest page</a>). If the camera shows the problem is in the public main, the contractor can document it so you can report it to the village. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("Does homeowners insurance cover sewer line repair?",
     "<p>Usually not by default. Standard homeowners policies generally exclude sewer backup damage and wear-and-tear on the pipe itself. Many insurers sell a separate water/sewer backup endorsement for damage inside the house, and some offer service line coverage for the buried pipe. Check your policy or call your agent, and take photos and video of any damage before cleanup. See <a href=\"/guides/does-insurance-cover-sewer-line-repair/\">does insurance cover sewer line repair?</a></p>"),
    ("How do I know if tree roots are in my sewer line?",
     "<p>The common signs are slow drains throughout the house, a gurgling floor drain or toilet, and backups that come back every few months or every year, often after a lot of water use. The only way to confirm it is a camera inspection, which shows whether there are roots, where they are, and how bad the pipe is around them.</p>"),
    ("How long does sewer line replacement take?",
     "<p>Many residential sewer repairs and replacements are done in one to three days once permits are in hand. Rodding is usually one visit of an hour or two. Trenchless lining is often a one-day job. Longer runs, deep lines, street openings and village inspection scheduling can add time.</p>"),
    ("Do I need a permit for sewer repair?",
     "<p>Yes. Sewer repair and replacement need a village plumbing permit, pulled by a licensed plumber. Digging in the parkway or street usually needs a separate right-of-way permit. Rodding and camera inspections don't need a permit. Rules vary by village. See the <a href=\"/oak-park-il/\">Oak Park</a>, <a href=\"/berwyn-il/\">Berwyn</a>, <a href=\"/forest-park-il/\">Forest Park</a> and <a href=\"/river-forest-il/\">River Forest</a> pages.</p>"),
    ("Is rodding the same as fixing the sewer line?",
     "<p>No. Rodding clears the blockage and gets water flowing, but it doesn't repair cracked joints, sags or broken pipe. If roots or the same clog keep coming back, a camera inspection will show whether a repair, lining or replacement makes more sense than rodding every year.</p>"),
    ("Can you come out today?",
     "<p>Same-day service is often available, especially for active backups. Call {{CALL}}, tell us it's urgent, and we'll connect you with the first available licensed contractor in your town.</p>"),
]

PAGES = [{
    "path": "/",
    "kind": "home",
    "title": "Sewer Line Repair Near Me | Oak Park, Berwyn, Forest Park",
    "meta": "Sewer line repair near you in Oak Park, Berwyn, Forest Park &amp; River Forest. Same-day help, free camera quote. Call {{PHONE}}.",
    "h1": "Sewer Line Repair in Oak Park &amp; the West Suburbs",
    "lede": "Same-day sewer repair, rodding and camera inspections from licensed local contractors. Backup in progress? Stop running water and call {{CALL}}.",
    "hero_img": ("sewer-camera-inspection-oak-park-home", "Sewer camera inspection at an older home in Oak Park, IL",
                 "Technician feeding a sewer inspection camera into a basement cleanout of an older home"),
    "emergency": True,
    "body": BODY,
    "faqs": FAQS,
    "faq_heading": "Sewer Repair FAQ",
    "cta_heading": "Sewer Problem? Talk to Someone Now",
}]
