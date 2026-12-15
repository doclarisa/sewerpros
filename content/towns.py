import config as C

_T = {t["slug"]: t for t in C.TOWNS}


def page(slug, **kw):
    t = _T[slug]
    d = {
        "path": f"/{slug}/",
        "kind": "town",
        "town_ref": t,
        "town": t["name"],
        "crumbs": [("Areas We Serve", "/#areas"), (f"{t['name']}, IL", f"/{slug}/")],
        "h1": f"Sewer Repair in {t['name']}, IL",
        "service_schema": {"name": f"Sewer Repair in {t['name']}, IL", "type": "Sewer repair",
                           "area": [t["name"]]},
    }
    d.update(kw)
    return d


# ===========================================================================
# OAK PARK
# ===========================================================================
OAK_PARK = """
<p>Sewer repair in Oak Park usually means working on an old clay or cast iron line under a big old house and an even bigger parkway tree. About 59% of Oak Park homes were built before 1940, and many of those homes still drain through their original sewer laterals. If your floor drain is backing up, or the same root clog comes back every year, a licensed local contractor can rod the line, put a camera in it, and give you written options, usually starting the same day.</p>

<h2>Oak Park Homes and Their Sewer Lines</h2>
<p>Oak Park's housing is unusually varied, and the house style tells you a lot about what's underground.</p>
<h3>Victorian and Prairie School homes</h3>
<p>The large Queen Anne, Stick-style and Prairie School homes in the north and central parts of the village, including the Frank Lloyd Wright–Prairie School of Architecture Historic District, often sit on deep lots set well back from the street. Their sewer laterals are long, and every extra foot of clay pipe means more joints where roots can get in.</p>
<h3>Foursquares and the Gunderson district</h3>
<p>South Oak Park has blocks of American Foursquares, including the Gunderson Historic District, whose early-1900s houses sit on standard lots with front-yard laterals running straight to the street. These are classic candidates for a single bad joint under the parkway, which is often a good fit for a spot repair or sectional liner.</p>
<h3>Two-flats, apartments and condos</h3>
<p>Oak Park also has many two-flats and courtyard buildings, especially near Madison Street, Washington Boulevard and the east side. Several units sharing one lateral means a single blockage affects everyone, and the lowest unit gets the backup.</p>

{{IMG:oak-park-victorian-home-sewer-line|Sewer line inspection at a Victorian home in Oak Park, IL|Large Victorian or Prairie-style house in Oak Park with a deep front yard and mature parkway trees}}

<h2>Common Sewer Problems in Oak Park</h2>
<h3>Parkway tree roots</h3>
<p>Oak Park is known for its tree-lined streets. The village has nearly 18,000 trees on its parkways and public land, and in 2015 it became Illinois's first municipal arboretum. Those trees grow right over your lateral. Root intrusion at clay joints is the most common reason Oak Park homeowners call for <a href="/sewer-rodding/">sewer rodding</a>, and the reason many end up rodding yearly.</p>
<h3>Storm backups through the floor drain</h3>
<p>Oak Park's sewers are mostly combined and drain into the Metropolitan Water Reclamation District system. In heavy rain, the mains can back up into basements. Major storms in 2010 flooded basements across the village and led to the village's sewer backup grant program. If your floor drain only backs up in heavy rain, flood control, not rodding, is the fix.</p>
<h3>Old cast iron under the basement floor</h3>
<p>In century-old homes, the cast iron drain under the basement slab can rust through or scale shut. A camera run from the cleanout shows whether the problem is inside the house or out in the yard, which can save you from replacing the wrong section.</p>

<h2>Sewer Work in Oak Park's Historic Districts</h2>
<p>Oak Park has several large historic districts. Underground sewer work doesn't usually change a home's appearance. If your home is in a historic district and the work changes anything visible outside, such as a historic walk or steps, ask the village whether Historic Preservation review applies. Trenchless methods help here because they leave the front of the house almost untouched.</p>

<h2>Oak Park Permits and Inspections</h2>
<p>Sewer work in Oak Park needs a plumbing permit from the village's Permits Processing Division (708-358-5430, building@oak-park.us). The plumber pulls it, and the work is inspected before backfill. Fees depend on the scope of the job. Digging in the parkway or street also needs a village right-of-way permit. The village requires tree protection around parkway trees during construction, and questions go to Public Works at 708-358-5700. Your contractor should pull the permits and schedule inspections. Rodding and camera inspections don't need a permit.</p>

<h2>Overhead Sewer and Flood Control Help in Oak Park</h2>
<p>If storms are your problem, an <a href="/overhead-sewer/">overhead sewer</a> or backflow valve is the long-term fix. Oak Park's Sewer Backup Protection Grant pays 50% of the cost of an overhead sewer or <a href="/guides/backwater-valve-installation-cost/">backflow valve</a>, up to $3,500. It's open to owner-occupied homes of 1 to 4 units, regardless of income. The work needs village permits and a passed final inspection, and the village asks homeowners to disconnect downspouts from the sewer as part of the program (or get a waiver). Call Neighborhood Services at 708-358-5410 or apply online.</p>

<h2>Choosing a Sewer Company in Oak Park</h2>
<p>Whoever does the work, check the Illinois plumbing license and insurance, insist on a camera inspection you can watch, and get a written quote that includes the permit and restoration. Our guide to <a href="/guides/choose-sewer-company-oak-park/">how to choose a sewer company in Oak Park</a> has the full checklist, the questions to ask, and a list of companies that serve the village.</p>

<h2>Oak Park Neighborhoods We Serve</h2>
<p>Contractors in our network work throughout Oak Park (ZIP codes 60301, 60302 and 60304), including:</p>
<ul class="linklist">
<li>The Frank Lloyd Wright Home &amp; Studio area and the Prairie School district</li>
<li>Downtown Oak Park near Unity Temple and Scoville Park</li>
<li>The Hemingway district and Oak Park Avenue</li>
<li>The Ridgeland Common and Ridgeland–Oak Park historic district</li>
<li>The Gunderson district and south Oak Park</li>
<li>The Harrison Street Arts District</li>
<li>Blocks around Oak Park and River Forest High School</li>
<li>North Avenue to Roosevelt Road, Harlem Avenue to Austin Boulevard</li>
</ul>
"""

OAK_PARK_FAQS = [
    ("Do I need a permit for sewer repair in Oak Park?",
     "<p>Yes. Sewer work needs a plumbing permit from the village's Permits Processing Division (708-358-5430), and parkway or street work needs a right-of-way permit. Rodding and camera inspections don't. Your contractor should handle permits.</p>"),
    ("Who is responsible for the sewer line in Oak Park: me or the village?",
     "<p>The homeowner generally owns and maintains the lateral all the way to the village main, which is often under the middle of the street. The village maintains the main. A camera inspection with a locator shows exactly where a problem is. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("Does Oak Park offer an overhead sewer rebate?",
     "<p>Yes. The Sewer Backup Protection Grant pays 50% of the cost of an overhead sewer or backflow valve, up to $3,500, for owner-occupied homes of 1 to 4 units. The work needs village permits and a passed final inspection. Call Neighborhood Services at 708-358-5410.</p>"),
    ("Can the village remove the parkway tree whose roots are in my sewer?",
     "<p>Parkway trees in Oak Park belong to the village, and villages generally won't remove a healthy tree because of sewer roots. Call Public Works (708-358-5700) if you think a tree is dying or dangerous. Most homeowners fix the pipe instead: lining or a spot repair seals the joints so roots can't get back in, and the tree stays.</p>"),
    ("My Oak Park house is in a historic district. Does that affect sewer work?",
     "<p>Underground work usually isn't affected, but if exterior features will be disturbed, ask the village whether Historic Preservation review applies. Trenchless repair keeps surface disruption to a minimum.</p>"),
    ("How fast can someone get to my house in Oak Park?",
     "<p>For active backups, same-day service is often available. Call {{CALL}} and we'll connect you with the first available licensed contractor serving Oak Park.</p>"),
]

# ===========================================================================
# BERWYN
# ===========================================================================
BERWYN = """
<p>Sewer repair in Berwyn often starts with a backed-up floor drain in a brick bungalow basement. Berwyn is known for its block after block of Chicago-style bungalows and two-flats, and more than 62% of its homes were built in 1939 or earlier. Many still have their original clay sewer laterals and cast iron under the basement floor. Whether the cause is roots, a broken pipe or a storm-overloaded sewer, a licensed local contractor can clear the line, camera it, and give you a written plan, often the same day.</p>

<h2>Berwyn Bungalows and Their Sewer Lines</h2>
<p>Berwyn is known for its brick Chicago bungalows. Most of those homes sit on narrow city-style lots with a short front yard and an alley garage, and the sewer typically runs from the front of the basement straight out under the parkway to the main.</p>
<h3>What that means for your sewer</h3>
<ul>
<li><strong>Short, shallow laterals:</strong> often less pipe to repair than on a deep suburban lot, which can keep costs down.</li>
<li><strong>Parkway roots right at the street:</strong> the problem joint is frequently under the parkway tree, close to the main.</li>
<li><strong>Basement laundry and floor drains:</strong> bungalow basements almost always have a floor drain and laundry tub, which are the first places water comes up.</li>
<li><strong>Finished basements:</strong> many Berwyn families have turned the basement into living space, so a backup does far more damage than it would in an unfinished basement.</li>
</ul>

{{IMG:berwyn-brick-bungalow-sewer-repair|Sewer repair at a brick bungalow in Berwyn, IL|Classic Chicago-style brick bungalow in Berwyn with a front parkway tree and small front lawn}}

<h2>Basement Flooding in Berwyn</h2>
<p>Like its neighbors, Berwyn is served by combined sewers that can fill up in heavy storms. Storms on July 2, 2023 flooded basements across Berwyn, and the city collected flood reports from residents afterward. When a whole block floods during a storm, the street sewer is surcharging, and only flood control keeps it out.</p>
<h3>Does your bungalow already have an overhead sewer?</h3>
<p>Many Berwyn homes were converted to overhead sewers after earlier floods. Signs you have one:</p>
<ul>
<li>A sealed ejector pit with a lid bolted down in the basement floor</li>
<li>A large drain pipe running along the basement ceiling or high on the front wall</li>
<li>No open floor drain, or a floor drain that runs to the pit</li>
</ul>
<p>If you have one and still get water, the ejector pump, check valve or alarm may have failed. That's a much smaller repair. See <a href="/guides/ejector-pump-replacement-cost/">ejector pump replacement cost</a>. If you don't, see <a href="/overhead-sewer/">how overhead sewers work</a>.</p>

<h2>Two-Flats: One Sewer, Two Households</h2>
<p>Berwyn has many two-flats, and both units usually drain through a single lateral. When it clogs, the upstairs unit's water comes out downstairs or in the basement. If you're the owner, make sure both households know to stop using water during a backup. Repair costs for the shared line typically fall on the building owner.</p>

<h2>Common Sewer Problems in Berwyn</h2>
<ul>
<li><strong>Root intrusion</strong> at clay joints under the parkway, often fixed with <a href="/sewer-rodding/">rodding</a> first, then a spot repair or liner</li>
<li><strong>Offset joints and sags</strong> from a century of settling under concrete walks and parkways</li>
<li><strong>Cast iron failures</strong> under the basement slab, where the line leaves the house</li>
<li><strong>Storm backups</strong> through the floor drain in heavy rain</li>
<li><strong>Grease clogs</strong> in kitchen lines, common in busy family homes</li>
</ul>

<h2>Berwyn Permits and Inspections</h2>
<p>Berwyn is a city, so permits go through the City of Berwyn rather than a village hall. Sewer work needs permits from the Berwyn Building Department (buildingpermits@berwyn-il.gov). The plumber must hold an Illinois license and be registered with the City of Berwyn, and city inspections are required. Work in the parkway or street generally needs city approval as well. Your contractor should obtain the permit and schedule the inspection. You shouldn't have to go to City Hall yourself.</p>

<h2>Overhead Sewer Rebates in Berwyn</h2>
<p>Berwyn's Residential Flood Mitigation Shared Cost Program has paid 50% of the cost of an overhead sewer or backflow valve, up to $3,500, and a Cook County-funded expansion raised some caps and opened it to properties that aren't owner-occupied, and the city waives the building permit fee for program projects. The program also asks homeowners to disconnect downspouts from the sewer (or get a waiver). Apply before any work starts, and ask the Engineering Division whether it's taking applications now.</p>

<h2>Berwyn Neighborhoods We Serve</h2>
<p>Contractors in our network serve all of Berwyn (ZIP code 60402), including:</p>
<ul class="linklist">
<li>North Berwyn, from Roosevelt Road south</li>
<li>The Depot District near the Berwyn Metra station</li>
<li>Blocks along Cermak Road and Cermak Plaza</li>
<li>The Ogden Avenue / Historic Route 66 corridor</li>
<li>The neighborhoods around Proksa Park</li>
<li>South Berwyn and the LaVergne and Harlem Avenue stations</li>
<li>Harlem Avenue to Ridgeland and Lombard, and east to the Cicero line</li>
</ul>
"""

BERWYN_FAQS = [
    ("Do I need a permit for sewer repair in Berwyn?",
     "<p>Yes, sewer repair, replacement and overhead sewer conversions require permits from the Berwyn Building Department and city inspections, and the plumber must be registered with the city. Rodding and camera inspections don't. Your contractor should pull it.</p>"),
    ("Why does my Berwyn basement flood when it storms but not otherwise?",
     "<p>That pattern points to the street sewer surcharging during heavy rain, not a blockage in your own line. An overhead sewer or backflow valve is the fix. If it also backs up in dry weather, you likely have roots or a broken pipe as well.</p>"),
    ("Does Berwyn have an overhead sewer rebate program?",
     "<p>Berwyn's Residential Flood Mitigation Shared Cost Program has paid 50% of the cost of an overhead sewer or backflow valve, up to $3,500, and a Cook County-funded expansion opened it to properties that aren't owner-occupied. Ask the Engineering Division whether it's taking applications, and apply before any work starts.</p>"),
    ("Who pays for the sewer repair in a Berwyn two-flat?",
     "<p>Typically the building owner, since the lateral serves the whole building. If you rent, report the backup to your landlord right away and stop using water until the line is cleared.</p>"),
    ("Who is responsible for the sewer line in Berwyn: me or the city?",
     "<p>Berwyn says the homeowner owns the sewer service from the house to the main, usually under the center of the street, and is responsible for its upkeep. The city maintains the main. A camera inspection shows which side the problem is on. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("My bungalow already has an overhead sewer, so why did water come up?",
     "<p>The ejector pump, its check valve or the float may have failed, or the power may have gone out. These are usually smaller repairs than a new system. A contractor can test the pit and pump.</p>"),
]

# ===========================================================================
# FOREST PARK
# ===========================================================================
FOREST_PARK = """
<p>Sewer repair in Forest Park often involves tight lots, shared lines and buildings with more than one household. Forest Park is a compact village of worker cottages, bungalows, two-flats and apartment and condo buildings, with about 48% of its homes built before 1940, and a large share of its land is cemeteries and forest preserve. If water is coming up through a floor drain or every drain in the building is slow, a licensed local contractor can rod the line, run a camera, and give you clear options, often the same day.</p>

<h2>Forest Park Homes and Their Sewer Lines</h2>
<h3>Worker cottages and bungalows</h3>
<p>Forest Park's older single-family homes are often frame worker cottages and brick bungalows on narrow lots. Laterals are usually short and run straight to the street, which can make repairs simpler. But the lines are old, many are clay, and some were patched decades ago with mixed materials that show up clearly on camera.</p>
<h3>Two-flats, apartments and condominiums</h3>
<p>A big part of Forest Park's housing is multi-unit, and several households sharing one sewer lateral changes the situation:</p>
<ul>
<li>One unit's grease or wipes can block the line for the whole building.</li>
<li>The garden or first-floor unit takes the backup, even if it isn't the cause.</li>
<li>Repairs usually fall to the building owner or condo association, not the individual unit owner. Check your declaration and bylaws.</li>
</ul>
<p>For condo boards and landlords, a <a href="/sewer-camera-inspection/">sewer camera inspection</a> on a regular schedule is inexpensive insurance, and the video documents the line's condition for reserve planning.</p>

{{IMG:forest-park-two-flat-sewer-line|Sewer line repair at a two-flat in Forest Park, IL|Brick two-flat building on a narrow Forest Park lot with a small front yard and parkway}}

<h2>Common Sewer Problems in Forest Park</h2>
<ul>
<li><strong>Grease and wipe blockages</strong> in shared building lines with many kitchens and bathrooms</li>
<li><strong>Root intrusion</strong> from parkway trees, especially on residential side streets</li>
<li><strong>Old clay and cast iron</strong> failing at joints and where the line leaves the building</li>
<li><strong>Storm surcharge</strong> during heavy rain, pushing water up through basement drains. Forest Park has a combined sewer system, with about 70 miles of mains carrying both rainwater and household waste.</li>
<li><strong>Failed ejector or sump pumps</strong> in buildings that already have flood control (see <a href="/guides/ejector-pump-replacement-cost/">ejector pump replacement cost</a>)</li>
</ul>

<h2>Sewer Backup vs. River Flooding Near the Des Plaines</h2>
<p>Forest Park's western edge borders the Des Plaines River and forest preserve land. Homes near the river can face overland or groundwater flooding during high water, which is a different problem from a sewer backup. Some areas near the river are in FEMA flood zones, and you can check your address on FEMA's Flood Map Service Center. Sewer backups come up through drains and smell like sewage. River and groundwater flooding come through walls, floors and windows. Many homes near the river deal with both, and the fixes are different: flood control for the sewer, and sump pumps, grading and waterproofing for groundwater.</p>

<h2>Forest Park Permits and Inspections</h2>
<p>Sewer work in Forest Park needs a permit from the Forest Park Building Department (708-615-6285, building@forestpark.net), and contractors must register with the village. Work in the parkway or street, or a connection at the main, typically involves the Department of Streets and Public Improvements (708-615-6266) as well. Multi-unit and mixed-use buildings may have extra requirements, so ask the Building Department. Your contractor should pull permits and coordinate inspections.</p>

<h2>Flood Control Assistance in Forest Park</h2>
<p>If storm backups are your issue, an <a href="/overhead-sewer/">overhead sewer</a> or backflow valve is the long-term fix. Forest Park doesn't list a flood control or overhead sewer cost-share program online. Call the village before you start work, in case one is offered.</p>

<h2>Forest Park Neighborhoods We Serve</h2>
<p>Contractors in our network serve all of Forest Park (ZIP code 60130), including:</p>
<ul class="linklist">
<li>The Madison Street business district and nearby side streets</li>
<li>Homes near the Forest Park and Harlem Blue Line stations</li>
<li>The blocks around the Park District of Forest Park and the Altenheim</li>
<li>North Forest Park, from Madison Street up to the Lake Street / Oak Park line</li>
<li>South Forest Park, toward Roosevelt Road</li>
<li>Residential blocks east of Desplaines Avenue near the cemeteries</li>
</ul>
"""

FOREST_PARK_FAQS = [
    ("Do I need a permit for sewer repair in Forest Park?",
     "<p>Yes, sewer repair and replacement require a permit from the Forest Park Building Department (708-615-6285) and an inspection. Rodding and camera inspections don't. Your contractor should obtain it.</p>"),
    ("I own a condo in Forest Park. Am I responsible for the sewer line?",
     "<p>Usually the shared sewer lateral is a common element maintained by the condo association, not individual owners, but it depends on your declaration. Report backups to the board or management right away and stop using water.</p>"),
    ("Who is responsible for the sewer line in Forest Park: me or the village?",
     "<p>Property owners generally own and maintain the lateral all the way to the village main, which is often under the middle of the street. The village maintains the main. For main-line problems, call the Department of Streets and Public Improvements at 708-615-6266. A camera inspection shows where the problem is. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("Is the water in my basement from the sewer or the Des Plaines River?",
     "<p>Sewer backups come up through floor drains and smell like sewage. River or groundwater flooding usually seeps through walls or the floor and is clearer. The fixes are different, so it's worth knowing which you have.</p>"),
    ("Can one tenant cause a backup for the whole building?",
     "<p>Yes. In a shared line, grease, wipes or other items from any unit can cause a blockage that backs up into the lowest unit. A camera inspection after rodding often shows what caused it.</p>"),
    ("How quickly can a contractor get to Forest Park?",
     "<p>Same-day service is often available for active backups. Call {{CALL}} and we'll connect you with the first available licensed contractor.</p>"),
]

# ===========================================================================
# RIVER FOREST
# ===========================================================================
RIVER_FOREST = """
<p>Sewer repair in River Forest usually means a long, old sewer line under a deep lot and some of the largest trees in the west suburbs. River Forest's homes, including Prairie School, Tudor Revival, Colonial Revival and Queen Anne houses, about 42% of them built before 1940, often sit well back from the street with mature landscaping, stone walks and long driveways. When the sewer acts up, a camera inspection first, and trenchless repair where possible, protects both the house and the grounds.</p>

<h2>River Forest Homes and Their Sewer Lines</h2>
<h3>Long laterals on deep lots</h3>
<p>Many River Forest homes are set back far from the street, so the sewer lateral can be much longer than on a typical city lot. More pipe means more clay joints, and every joint is a possible entry point for roots. The problem area can be anywhere from under the front walk to deep under the parkway.</p>
<h3>Deeper lines</h3>
<p>Larger houses with full basements often have deeper sewer lines. Depth increases excavation cost and complexity, which is another reason homeowners here look closely at <a href="/trenchless-sewer-repair/">trenchless sewer repair</a>.</p>
<h3>High-value basements</h3>
<p>Many River Forest basements are finished, with family rooms, offices, wine storage or guest suites. A single backup can do serious damage, which makes prevention, through scheduled maintenance and flood control, especially worthwhile.</p>

{{IMG:river-forest-prairie-home-sewer-repair|Sewer repair at a Prairie-style home in River Forest, IL|Large Prairie-style or Tudor home in River Forest with a long front walk and mature oak trees}}

<h2>Trees, Roots and River Forest Sewer Lines</h2>
<p>River Forest takes its name from its woods. Old oaks, elms and maples line the parkways and fill the yards, and the village borders Thatcher Woods along the Des Plaines River. Big trees have big root systems, and they find the moisture leaking from clay joints. Root intrusion is the most common sewer problem here.</p>
<p>The usual progression:</p>
<ol class="steps">
<li>Slow drains and an occasional gurgle</li>
<li>A first backup, fixed by <a href="/sewer-rodding/">sewer rodding</a></li>
<li>Roots grow back and the line needs rodding every year</li>
<li>A camera shows root-damaged joints. Lining or a spot repair seals them and ends the cycle without cutting the tree's roots.</li>
</ol>
<p>Parkway trees belong to the village, and work near them should be coordinated with the village's Public Works Department (708-366-8500). Trenchless methods usually avoid the issue.</p>

<h2>Storm Backups in River Forest</h2>
<p>River Forest's combined sewer system can back up into basements during heavy storms. That's why the village helps pay for flood control. In 2025, the village published a Stormwater Master Plan to reduce flooding. If your basement backs up only during big storms, an <a href="/overhead-sewer/">overhead sewer</a> or backflow valve is the long-term solution. Homes near the Des Plaines River may also deal with groundwater, which needs a sump pump and waterproofing rather than sewer work.</p>

<h2>River Forest Permits and Inspections</h2>
<p>Sewer repairs and <a href="/guides/sewer-cleanout-installation-cost/">cleanouts</a> need a River Forest plumbing permit, signed by an Illinois-licensed plumber and applied for online. Plumbers working in the street or parkway must also post a $25,000 bond and carry at least $1 million in liability insurance. Questions go to Building &amp; Zoning at 708-714-3552. Your contractor should obtain permits, coordinate with village staff, and schedule inspections.</p>

<h2>Flood Control Programs in River Forest</h2>
<p>River Forest pays 50% of the cost of an overhead sewer or backflow valve, up to $4,000. High-risk locations get 80%, up to $6,000, or up to $7,500 where access is limited. The village also reimburses up to $7,500 for structural lateral repairs under the street through its Sewer Lateral Repair Reimbursement Program. Get approval before work starts. The contractor can help with documentation.</p>

<h2>River Forest Neighborhoods We Serve</h2>
<p>Contractors in our network serve all of River Forest (ZIP code 60305), including:</p>
<ul class="linklist">
<li>Homes near the Winslow House and the village's Prairie School streets</li>
<li>Blocks around Dominican University and Concordia University Chicago</li>
<li>Neighborhoods near Thatcher Woods and the Trailside Museum</li>
<li>The Lake Street corridor and blocks near the Harlem Avenue border with Oak Park</li>
<li>North River Forest, toward North Avenue</li>
<li>South River Forest, near the Forest Park line</li>
</ul>
"""

RIVER_FOREST_FAQS = [
    ("Do I need a permit for sewer repair in River Forest?",
     "<p>Yes, sewer repair and replacement need a River Forest plumbing permit and an inspection. The permit is signed by an Illinois-licensed plumber. Plumbers working in the street or parkway must also post a bond and carry liability insurance. Rodding and camera inspections don't.</p>"),
    ("Why does my River Forest sewer line keep getting roots?",
     "<p>Old clay pipe has joints every few feet, and large trees send roots into any joint that leaks. Rodding cuts them back but doesn't seal the joint. Lining or spot repairs seal the joints so roots can't return.</p>"),
    ("Is trenchless sewer repair a good option for River Forest homes?",
     "<p>Often, yes. Long laterals under mature trees, stone walks and driveways are exactly where trenchless repair saves the most. A camera inspection tells you if your line qualifies. Collapsed or sagging sections still need a dig.</p>"),
    ("Who is responsible for the sewer line in River Forest: me or the village?",
     "<p>The homeowner is generally responsible for the lateral. The village maintains the main and helps pay for structural repairs to the section under the roadway, up to $7,500, through its Sewer Lateral Repair Reimbursement Program. A camera inspection with a locator shows where any problem is. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("Does River Forest offer an overhead sewer rebate?",
     "<p>Yes. River Forest pays 50% of the cost of an overhead sewer or backflow valve, up to $4,000, and 80% in high-risk locations, up to $6,000 (or $7,500 where access is limited). Get approval before work starts.</p>"),
    ("How long is a typical sewer line in a River Forest home?",
     "<p>It varies widely with the lot and setback. Many are longer than typical city laterals. A camera inspection measures the exact length and finds where each problem is.</p>"),
]

# ===========================================================================
# ELMWOOD PARK
# ===========================================================================
ELMWOOD_PARK = """
<p>Sewer repair in Elmwood Park usually means an old clay or cast iron line under a brick bungalow or two-flat, and a floor drain that backs up when a big storm hits. The village grew fast in the 1920s, from about 1,400 people in 1920 to more than 11,000 by 1930, and about 59% of its homes were built before 1960. Many still drain through their original sewer laterals. If your basement drain is backing up or your line needs rodding every year, a licensed local contractor can rod it, put a camera in it, and give you written options, usually the same day.</p>

<h2>Elmwood Park Homes and Their Sewer Lines</h2>
<h3>Westwood and the 1920s bungalow blocks</h3>
<p>Much of Elmwood Park was built in one burst. The Westwood subdivision alone laid out about 1,680 home lots on 245 acres, and blocks of brick bungalows went up on standard city-size lots. On these homes the lateral runs a fairly short, straight path from the basement to the main under the street. That's good news for repairs: a single bad joint under the parkway is often a fit for a spot repair or a sectional liner instead of a full replacement.</p>
<h3>Two-flats and apartment buildings</h3>
<p>About half of Elmwood Park's housing is single-family. The rest is mostly two-flats, small apartment buildings and condos. When several units share one lateral, one blockage affects everyone, and the garden or lowest unit gets the backup first. If you own a condo, check whether the association handles the shared line.</p>
<h3>Old cast iron under the basement floor</h3>
<p>In homes from the 1920s through the 1950s, the cast iron drain under the basement slab can rust, scale up or crack. A camera run from the cleanout shows whether the problem is inside the house or out under the yard, which keeps you from paying to replace the wrong section.</p>

<h2>Storm Backups and Flooding in Elmwood Park</h2>
<p>Heavy rain is the most common reason Elmwood Park basements take on water. Like its neighbors, much of the village drains through older sewers that can fill faster than they empty in a big storm. When the main under the street rises above your floor drain, sewage can come up into the basement even if your own pipe is fine. Flash flooding in 2011 put several feet of water on some village streets, and the area around 73rd Avenue and Bloomingdale Avenue has flooded repeatedly.</p>
<p>The village has invested heavily in flood control, including a large sewer project meant to reduce basement backups. Street-level fixes help, but they don't fully protect a house. If your floor drain backs up only in heavy rain, an <a href="/overhead-sewer/">overhead sewer</a> or a <a href="/guides/backwater-valve-installation-cost/">backflow valve</a> is the long-term fix, not rodding. If it backs up in dry weather too, the problem is probably in your own line, and <a href="/sewer-rodding/">rodding</a> plus a <a href="/sewer-camera-inspection/">camera inspection</a> is the place to start.</p>

<h2>Elmwood Park Permits and Inspections</h2>
<p>Sewer repair and replacement in Elmwood Park go through the village's Code Administration / Building Department at Village Hall, 11 Conti Parkway (708-452-3920, code@elmwoodpark.org). The department handles permits, plan review and inspection scheduling. Your contractor should pull the permit and schedule the inspection, and digging in the parkway or street may need village approval too. Rodding and camera inspections are maintenance and don't usually need a permit.</p>
<p>Elmwood Park also does pre-sale inspections when a property changes hands. If you're selling, or buying an older home, a <a href="/sewer-camera-inspection/">sewer camera inspection</a> before closing tells you what's underground before it becomes your problem.</p>

<h2>Flood Control Help in Elmwood Park</h2>
<p>Elmwood Park has helped homeowners pay to retrofit homes with approved flood control systems in the past. Programs open, pause and change, so call Village Hall at 708-452-7300 before you sign a contract to ask what's offered now and whether you need approval before work starts. The contractor you're connected with can help with permits and paperwork.</p>

<h2>Elmwood Park Neighborhoods We Serve</h2>
<p>Contractors in our network work throughout Elmwood Park (ZIP code 60707), including:</p>
<ul class="linklist">
<li>The Westwood bungalow blocks</li>
<li>The Circle and Conti Parkway, around Village Hall and the library</li>
<li>The Grand Avenue corridor</li>
<li>Homes near the Elmwood Park Metra station</li>
<li>Blocks near 73rd Avenue and Bloomingdale Avenue</li>
<li>South Elmwood Park, near North Avenue and the River Forest line</li>
</ul>
"""

ELMWOOD_PARK_FAQS = [
    ("Do I need a permit for sewer repair in Elmwood Park?",
     "<p>Yes, sewer repair and replacement go through the village's Code Administration / Building Department (708-452-3920). Rodding and camera inspections usually don't need one. Your contractor should pull the permit and schedule the inspection.</p>"),
    ("Who is responsible for the sewer line in Elmwood Park: me or the village?",
     "<p>The homeowner generally owns and maintains the lateral from the house to the village main, which is often under the street. The village maintains the main. A camera inspection with a locator shows exactly where a problem is. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("Does Elmwood Park offer an overhead sewer rebate?",
     "<p>The village has helped pay for home flood control systems in the past. Call Village Hall at 708-452-7300 to ask what's offered now, and get approval before work starts if a program requires it.</p>"),
    ("Why does my Elmwood Park basement flood only when it rains hard?",
     "<p>In a heavy storm, the sewer main under the street can fill above the level of your floor drain and push water back into the house. That's a surcharge problem, and the fix is an overhead sewer or backflow valve. Rodding won't stop it.</p>"),
    ("I'm selling my Elmwood Park home. Should I scope the sewer first?",
     "<p>It's a good idea. Elmwood Park does pre-sale inspections, and buyers of older homes often ask for a sewer scope. Knowing the condition of your line ahead of time avoids surprises late in the sale.</p>"),
    ("How quickly can a contractor get to Elmwood Park?",
     "<p>Same-day service is often available for active backups. Call {{CALL}} and we'll connect you with the first available licensed contractor.</p>"),
]


PAGES = [
    page("oak-park-il",
         title="Sewer Repair in Oak Park, IL | Rodding &amp; Line Repair",
         meta="Sewer repair in Oak Park, IL: rodding, camera inspection, line replacement &amp; overhead sewers for older homes. Same-day help. Call {{PHONE}}.",
         lede="Clay laterals, big parkway trees and storm backups are the most common Oak Park sewer problems. Get a licensed local contractor out today: {{CALL}}.",
         hero_img=("sewer-repair-oak-park-il", "Sewer repair crew working at an older home in Oak Park, IL",
                   "Oak Park street with a Victorian or Prairie home, parkway trees and a sewer contractor truck"),
         body=OAK_PARK, faqs=OAK_PARK_FAQS, faq_heading="Oak Park Sewer Repair FAQ",
         cta_heading="Sewer Trouble in Oak Park? Call Today"),
    page("berwyn-il",
         title="Sewer Repair in Berwyn, IL | Rodding &amp; Line Repair",
         meta="Sewer repair in Berwyn, IL for bungalows &amp; two-flats: rodding, camera inspection, line repair &amp; overhead sewers. Same-day help. Call {{PHONE}}.",
         lede="Floor drain backing up in your Berwyn bungalow? A licensed local contractor can rod, camera and fix the line, often the same day. Call {{CALL}}.",
         hero_img=("sewer-repair-berwyn-il", "Sewer repair at a brick bungalow on a Berwyn, IL street",
                   "Row of Berwyn brick bungalows with parkway trees and a sewer contractor working out front"),
         body=BERWYN, faqs=BERWYN_FAQS, faq_heading="Berwyn Sewer Repair FAQ",
         cta_heading="Sewer Backup in Berwyn? Get Help Today"),
    page("forest-park-il",
         title="Sewer Repair in Forest Park, IL | Rodding &amp; Repair",
         meta="Sewer repair in Forest Park, IL for homes, two-flats &amp; condos: rodding, camera inspection &amp; line repair. Same-day help. Call {{PHONE}}.",
         lede="Backed-up floor drain or a slow shared building line? A licensed local contractor can clear it and find the cause. Call {{CALL}}.",
         hero_img=("sewer-repair-forest-park-il", "Sewer repair at a home in Forest Park, IL",
                   "Forest Park residential street with worker cottages and two-flats, sewer van parked at the curb"),
         body=FOREST_PARK, faqs=FOREST_PARK_FAQS, faq_heading="Forest Park Sewer Repair FAQ",
         cta_heading="Sewer Problem in Forest Park? Call Now"),
    page("river-forest-il",
         title="Sewer Repair in River Forest, IL | Rodding &amp; Repair",
         meta="Sewer repair in River Forest, IL: root removal, camera inspection, trenchless lining &amp; overhead sewers for historic homes. Call {{PHONE}}.",
         lede="Long clay sewer lines and big old trees mean roots. Get a camera inspection and repair options that protect your yard: {{CALL}}.",
         hero_img=("sewer-repair-river-forest-il", "Sewer repair at a historic home in River Forest, IL",
                   "River Forest home with deep front lawn and large oak trees, with trenchless equipment at the curb"),
         body=RIVER_FOREST, faqs=RIVER_FOREST_FAQS, faq_heading="River Forest Sewer Repair FAQ",
         cta_heading="Sewer Trouble in River Forest? Call Today"),
    page("elmwood-park-il",
         title="Sewer Repair in Elmwood Park, IL | Rodding &amp; Repair",
         meta="Sewer repair in Elmwood Park, IL for bungalows &amp; two-flats: rodding, camera inspection, line repair &amp; flood control. Call {{PHONE}}.",
         lede="Floor drain backing up in your Elmwood Park bungalow or two-flat? A licensed local contractor can rod, camera and fix the line, often the same day. Call {{CALL}}.",
         body=ELMWOOD_PARK, faqs=ELMWOOD_PARK_FAQS, faq_heading="Elmwood Park Sewer Repair FAQ",
         cta_heading="Sewer Backup in Elmwood Park? Call Today"),
]
