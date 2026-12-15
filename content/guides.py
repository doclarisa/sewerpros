import config as C

_S = {s["slug"]: s for s in C.SERVICES}
_G = {g["slug"]: g for g in C.GUIDES}


def page(slug, service, **kw):
    g = _G[slug]
    d = {
        "path": f"/guides/{slug}/",
        "kind": "guide",
        "service_ref": _S[service],
        "problem": _S[service]["problem"],
        "crumbs": [("Guides", "/guides/"), (g["name"], f"/guides/{slug}/")],
    }
    d.update(kw)
    return d


# ===========================================================================
# SEWER LINE REPLACEMENT COST
# ===========================================================================
REPLACEMENT_COST = """
<p>Sewer line replacement cost in the west suburbs depends mostly on how much pipe is replaced, how deep it is, whether the parkway or street must be opened, and whether the job is dug or done trenchless. A one-joint spot repair and a full house-to-main replacement can differ by many thousands of dollars on the same house. Sewer line repair cost is lowest when a camera inspection pinpoints the problem and only that section is fixed. Here's what goes into the price so you can read a quote with confidence.</p>

<h2>Sewer Line Replacement Cost at a Glance</h2>
<p>These are the typical cost categories for homes in Oak Park, Berwyn, Forest Park and River Forest. These are approximate ranges. Your camera inspection and written quote set the real price.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Service</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Sewer camera inspection</td><td>$250–$500</td><td>Often credited toward the repair</td></tr>
<tr><td>Main line rodding</td><td>$200–$600</td><td>See <a href="/guides/sewer-rodding-cost/">rodding cost</a></td></tr>
<tr><td>Spot repair (one section, private property)</td><td>$2,500–$6,000</td><td>Depth and access matter most</td></tr>
<tr><td>Spot repair in the parkway</td><td>$4,000–$10,000</td><td>Right-of-way permit, tree protection</td></tr>
<tr><td>Full replacement, open cut</td><td>$60–$350 per foot; $8,000–$20,000 typical total</td><td>Restoration extra or included? Ask</td></tr>
<tr><td>Full replacement including street opening</td><td>$15,000–$30,000+</td><td>Street patch and traffic control add cost</td></tr>
<tr><td>Trenchless lining (CIPP)</td><td>$80–$250 per foot; $6,000–$20,000 typical total</td><td>Line must be a good candidate</td></tr>
<tr><td>Pipe bursting</td><td>$60–$200 per foot; $6,000–$18,000 typical total</td><td>Two access pits</td></tr>
<tr><td>Village permits</td><td>Usually a few hundred dollars, more with a street opening. Check with the village.</td><td>Usually pulled by the contractor</td></tr>
</tbody></table></div>

<h2>Sewer Line Repair Cost: What Drives the Price</h2>
<h3>1. Length of pipe replaced</h3>
<p>A spot repair replaces a few feet. A full replacement covers the whole run from foundation to main, which can be short on a Berwyn bungalow lot and much longer on a deep River Forest lot.</p>
<h3>2. Depth</h3>
<p>Deeper lines mean bigger excavations, more shoring for safety, and more labor. A camera locator gives the depth before anyone quotes.</p>
<h3>3. Where the problem is</h3>
<p>A break in the front yard is the simplest case. Under the parkway adds a right-of-way permit and tree protection. Under the street adds pavement cutting, traffic control and a street patch to village standards.</p>
<h3>4. Method: dig vs. trenchless</h3>
<p>Lining and bursting cost more per foot for the pipe work but can save a lot on restoration. See the comparison below.</p>
<h3>5. What's on top</h3>
<p>Lawn is cheap to restore. Concrete walks, pavers, driveways, retaining walls and landscaping aren't. Ask whether restoration is included.</p>
<h3>6. Inside the house</h3>
<p>If the cast iron under the basement floor also needs replacing, the floor must be cut and patched, which adds to the job.</p>
<h3>7. Timing</h3>
<p>Nights, weekends and holidays often cost more. Ask for the after-hours rate before the truck rolls.</p>

<h2>Trenchless vs. Dig: How the Costs Compare</h2>
<p>Open-cut replacement often has the lower price for the pipe work, especially on short, shallow lines under lawn. Trenchless lining often wins when:</p>
<ul>
<li>The line runs under a driveway, patio, mature landscaping or a parkway tree</li>
<li>The line is long or deep</li>
<li>The street would have to be opened</li>
</ul>
<p>Compare total cost: pipe work, permits and restoration together. Also remember lining doesn't fix sags. If the camera shows a belly, part of the job may need a dig anyway. More on the methods: <a href="/trenchless-sewer-repair/">trenchless sewer repair</a>.</p>

{{IMG:sewer-line-replacement-cost-trench|Sewer line replacement trench in a west suburban front yard near Oak Park, IL|Narrow trench across a front lawn with new PVC sewer pipe, shoring and a small excavator}}

<h2>What a Good Quote Includes</h2>
<ul>
<li>The method and the exact length of pipe being repaired or replaced</li>
<li>Pipe material and fittings, plus a new <a href="/guides/sewer-cleanout-installation-cost/">cleanout</a> if needed</li>
<li>Permit and inspection fees, and who pulls them</li>
<li>Excavation, backfill and compaction</li>
<li>Restoration: what's included (seed, sod, concrete, street patch) and what isn't</li>
<li>Warranty on labor and materials, in writing</li>
<li>A copy of the before-and-after camera video</li>
</ul>
<p>When comparing two or three quotes, make sure they're for the same scope. A low quote that excludes restoration or permits isn't really lower.</p>

<h2>Ways to Keep Sewer Repair Costs Down</h2>
<ul>
<li><strong>Camera first.</strong> Don't approve a full replacement without seeing the video yourself.</li>
<li><strong>Ask about a spot repair or sectional liner</strong> if the damage is limited to one or two joints.</li>
<li><strong>Check your insurance</strong> for a service line endorsement.</li>
<li><strong>Ask your village</strong> about sewer or flood control assistance. Oak Park: 50% up to $3,500. Berwyn: 50% up to $3,500 (check whether it's open). River Forest: 50% up to $4,000, or 80% up to $6,000 in high-risk spots ($7,500 where access is limited). Forest Park: none listed online. Elmwood Park: call 708-452-7300 to ask.</li>
<li><strong>Bundle the work.</strong> If you're also planning an <a href="/overhead-sewer/">overhead sewer</a>, doing both together may save on permits and floor work.</li>
<li><strong>Don't wait for a collapse.</strong> A planned repair is usually cheaper than an emergency one with a flooded basement.</li>
</ul>
"""

REPLACEMENT_COST_FAQS = [
    ("How much does it cost to replace a sewer line?",
     "<p>Most full replacements in these towns land between about $8,000 and $20,000. A deep line or a street opening can push it past $25,000. A camera inspection and written quote are the only way to get a real number for your house.</p>"),
    ("Is it cheaper to repair or replace a sewer line?",
     "<p>A spot repair is cheaper up front if the rest of the line is sound. If the camera shows multiple failing joints, a full replacement or lining often costs less over time than several separate repairs.</p>"),
    ("Is trenchless sewer replacement more expensive?",
     "<p>Per foot, often yes. But because it avoids most restoration costs for lawns, walks, driveways and streets, the total is often competitive, and sometimes lower.</p>"),
    ("Does homeowners insurance pay for sewer line replacement?",
     "<p>Usually not under a standard policy. Some insurers offer service line coverage that does. Check with your agent.</p>"),
    ("Why does a street opening add so much cost?",
     "<p>Opening the street requires extra permits, traffic control, saw-cutting pavement, and restoring the street to village standards. That's often a significant part of the total when the break is at or near the main.</p>"),
]

# ===========================================================================
# OVERHEAD SEWER COST
# ===========================================================================
OVERHEAD_COST = """
<p>Overhead sewer cost depends mostly on your basement: how many fixtures have to be re-piped to the ejector pit, how much concrete floor must be broken, whether the basement is finished, and whether any exterior work is needed. Village rebate programs, where available, can offset part of the cost. Below is what goes into the price, how it compares with a backflow valve, and how to get an accurate quote.</p>

<h2>Overhead Sewer Cost at a Glance</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Item</th><th>Typical range</th></tr></thead>
<tbody>
<tr><td>Complete overhead sewer conversion, typical bungalow</td><td>$10,000–$15,000</td></tr>
<tr><td>Larger home / more basement fixtures</td><td>$15,000–$25,000</td></tr>
<tr><td><a href="/guides/backwater-valve-installation-cost/">Backflow (check) valve installation</a>, for comparison</td><td>$3,000–$7,000</td></tr>
<tr><td><a href="/guides/ejector-pump-replacement-cost/">Ejector pump replacement</a> (existing system)</td><td>$800–$2,500</td></tr>
<tr><td>Battery or generator backup for the pit</td><td>$500–$1,500</td></tr>
<tr><td>Village permit</td><td>A few hundred dollars. Berwyn waives the building permit fee for program projects.</td></tr>
<tr><td>Village rebate / cost-share (if available)</td><td>Oak Park up to $3,500, Berwyn up to $3,500, River Forest up to $4,000–$7,500, Forest Park none listed, Elmwood Park ask the village</td></tr>
</tbody></table></div>

<h2>What Drives Overhead Sewer Cost</h2>
<h3>Number of basement fixtures</h3>
<p>Every basement fixture (floor drain, laundry tub, washer, toilet, shower, bar sink) has to drain to the ejector pit. More fixtures, spread farther apart, means more trenching through the floor.</p>
<h3>Floor and finish work</h3>
<p>An unfinished concrete basement is the simplest. In a finished basement, flooring, walls or built-ins may need to be removed and replaced around the new piping.</p>
<h3>Pit location</h3>
<p>The pit is usually placed near the main sewer exit. Obstacles there, such as a furnace, water heater or foundation footings, can complicate the layout.</p>
<h3>Exterior connection</h3>
<p>Raising the main exit can mean new pipe outside the foundation to meet the existing lateral. If the outside line is in poor shape, it's often smart to repair it at the same time. A camera inspection beforehand tells you.</p>
<h3>Electrical</h3>
<p>The ejector pump needs a dedicated circuit. If your panel is full or old, electrical work adds cost.</p>
<h3>Equipment quality</h3>
<p>Pump brand and capacity, a sealed and vented pit, an alarm and backup power all affect price and long-term reliability.</p>

{{IMG:overhead-sewer-cost-basement-trench|Overhead sewer installation trench in a basement floor in Berwyn, IL|Basement concrete floor saw-cut and opened in a line from the floor drain to a new ejector pit}}

<h2>Overhead Sewer vs. Backflow Valve: Cost and Value</h2>
<p>A backflow valve often costs a third to half as much as an overhead sewer. It can work well, but it relies on a flap that must close tightly every time and needs periodic inspection and cleaning. An overhead sewer costs more but gives the most reliable protection against street sewer surcharge. For finished basements and homes with repeated storm backups, the extra protection is often worth it. The Oak Park, Berwyn and River Forest programs all cover both overhead sewers and backflow valves.</p>

<h2>Village Rebates and Cost-Sharing</h2>
<p>Some west suburbs have offered cost-share programs for flood control. Details, funding and eligibility change, so check before you sign:</p>
<ul>
<li><a href="/oak-park-il/">Oak Park</a>: 50% of the cost, up to $3,500, for owner-occupied homes of 1 to 4 units</li>
<li><a href="/berwyn-il/">Berwyn</a>: 50%, up to $3,500; a Cook County-funded expansion raised some caps and dropped the owner-occupancy rule (call 708-788-2660 ext. 6434 to confirm what's open)</li>
<li><a href="/forest-park-il/">Forest Park</a>: no program listed online; call the village before you start</li>
<li><a href="/river-forest-il/">River Forest</a>: 50% up to $4,000, or 80% up to $6,000 in high-risk locations ($7,500 where access is limited)</li>
<li><a href="/elmwood-park-il/">Elmwood Park</a>: has helped pay for home flood control in the past; call Village Hall at 708-452-7300 to ask what's offered now</li>
</ul>
<p>Most programs require an application and approval before work starts, a permit, and a final inspection. A contractor familiar with your village can help with the paperwork.</p>

<h2>Ongoing Costs</h2>
<ul>
<li><strong>Pump replacement:</strong> ejector pumps usually last about 7 to 10 years. See <a href="/guides/ejector-pump-replacement-cost/">ejector pump replacement cost</a>.</li>
<li><strong>Electricity:</strong> the pump runs only when basement fixtures drain, so the cost is usually minimal.</li>
<li><strong>Annual check:</strong> test the alarm and pump, and check the check valve.</li>
</ul>

<h2>Getting an Accurate Overhead Sewer Quote</h2>
<p>An accurate quote requires a site visit: the contractor needs to see your basement layout, fixtures, main exit and electrical panel, and ideally camera the outside line. Ask for an itemized scope that covers floor work, piping, pit and pump, electrical, exterior work, permit, restoration and warranty. More on how the system works: <a href="/overhead-sewer/">overhead sewer systems</a>.</p>
"""

OVERHEAD_COST_FAQS = [
    ("How much does an overhead sewer cost?",
     "<p>Most overhead sewer conversions in these towns cost about $10,000 to $20,000 before any village rebate, depending on the basement layout, number of fixtures, finish level and exterior work. A site visit gives you an itemized quote.</p>"),
    ("Is an overhead sewer worth the cost?",
     "<p>For homes with repeated storm backups or finished basements, usually yes. One serious sewer backup in a finished basement can cost as much to clean up and rebuild as the system itself.</p>"),
    ("Are there rebates for overhead sewers?",
     "<p>Yes, in most of the towns we serve. Oak Park: 50% up to $3,500. Berwyn: 50% up to $3,500 (check whether it's open). River Forest: 50% up to $4,000, or 80% up to $6,000 in high-risk spots ($7,500 where access is limited). Forest Park: none listed online. Elmwood Park: has helped in the past, so call 708-452-7300. Pre-approval is usually required.</p>"),
    ("Is a backflow valve cheaper than an overhead sewer?",
     "<p>Generally yes, but it offers less reliable protection and needs regular maintenance. Your village's code and any rebate program may favor one or the other.</p>"),
    ("Does insurance pay for an overhead sewer?",
     "<p>Insurance doesn't usually pay for prevention, but some insurers offer discounts or better backup coverage for homes with flood control. Ask your agent.</p>"),
]

# ===========================================================================
# TREE ROOTS IN SEWER LINE
# ===========================================================================
ROOTS = """
<p>Tree roots in a sewer line are the most common cause of recurring sewer backups in Oak Park and the older west suburbs. Roots don't break into solid pipe. They find small leaks at the joints of old clay tile pipe, grow inside toward the water and nutrients, and form a dense mat that catches toilet paper and grease. Rodding clears them for a while, but they come back until the leaking joints are sealed or replaced.</p>

<h2>Signs of Tree Roots in Your Sewer Line</h2>
<ul>
<li>Slow drains throughout the house, not just one fixture</li>
<li>Gurgling from toilets or the floor drain</li>
<li>Backups that come back every few months to a year</li>
<li>Backups that get worse in warm, dry months, when roots grow fastest and look for water</li>
<li>Root fibers on the cutter after rodding</li>
<li>A very green or soggy strip in the lawn along the sewer route</li>
</ul>
<p>The only way to confirm roots, and see how much damage they've done, is a <a href="/sewer-camera-inspection/">sewer camera inspection</a>.</p>

<h2>How Roots Get Into Sewer Pipes</h2>
<p>Most homes built before the 1960s in these towns have clay tile sewer laterals, laid in short sections and joined together every couple of feet. Over decades, the joint material breaks down and the ground shifts. Warm, moist air and water seep out. Roots follow the moisture, enter through hairline gaps, and keep growing inside, where water and nutrients are constant. As they thicken, they can widen the gap, crack the pipe, and eventually break it.</p>
<p>The trees doing the damage are often parkway trees. The lateral runs under the parkway to reach the main, right through the root zone.</p>

{{IMG:tree-roots-in-sewer-line-camera|Camera view of tree roots in a sewer line in Oak Park, IL|Sewer camera still showing a dense root mass filling a clay pipe joint}}

<h2>Which Trees Cause the Most Trouble?</h2>
<p>Any tree near a leaking line can send roots in, but fast-growing, water-seeking trees are known for it, including willows, silver maples, poplars and cottonwoods, and elms. Big, mature trees of any species near the sewer route are a risk. If you're planting, keep new trees well away from the sewer line. The village plants and cares for parkway trees, so ask Public Works before you plant there.</p>

<h2>Options for Removing Tree Roots From a Sewer Line</h2>
<h3>Sewer rodding</h3>
<p>A cable machine with a root-cutting blade cuts roots back to the pipe wall. It's fast and inexpensive, and it's the right first step in a backup. But it's a trim, not a cure. Roots grow back. <a href="/sewer-rodding/">More on sewer rodding</a>.</p>
<h3>Hydro jetting</h3>
<p>High-pressure water scours the pipe and removes finer roots and buildup more completely than a cable. It's useful after rodding on structurally sound lines.</p>
<h3>Root-control treatments</h3>
<p>Some contractors offer a foaming root treatment after rodding to slow regrowth. Ask whether it's allowed in your village and safe for your pipe.</p>
<h3>Spot repair or sectional liner</h3>
<p>If roots enter at one or two joints, replacing or lining just those sections can solve the problem for good at a moderate cost.</p>
<h3>Full lining or replacement</h3>
<p>If roots are entering at many joints, <a href="/trenchless-sewer-repair/">trenchless lining</a> or <a href="/sewer-line-repair/">replacement</a> removes the joints and ends the cycle permanently.</p>

<h2>Rodding Forever vs. Fixing the Pipe</h2>
<p>Many homeowners rod every year for a decade. That can make sense when roots are light and the pipe is sound. To decide, compare the yearly cost of rodding (plus the risk of a backup between visits) with the one-time cost of a repair or liner. Cost details: <a href="/guides/sewer-rodding-cost/">rodding cost</a> and <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost</a>. If roots are cracking the pipe, waiting only makes the eventual repair bigger.</p>

<h2>Can I Make the Village Remove the Parkway Tree?</h2>
<p>Parkway trees belong to the village, and villages generally won't remove a healthy tree because of sewer roots. Call Public Works if you think a tree is dying or dangerous. The practical fix is sealing the pipe, which protects both your sewer and the tree. If excavation near a parkway tree is needed, the village will want tree protection in place: Oak Park requires it during construction, and River Forest coordinates parkway work through Public Works.</p>

<h2>Preventing Roots From Coming Back</h2>
<ul>
<li>Seal or replace leaking joints. That's the only permanent solution.</li>
<li>Rod on a schedule if you're not ready to repair yet.</li>
<li>Avoid planting water-loving trees near the sewer route.</li>
<li>Keep wipes and grease out of the line, so roots have less to catch on.</li>
</ul>
"""

ROOTS_FAQS = [
    ("How do I know if tree roots are in my sewer line?",
     "<p>Recurring backups, slow drains everywhere, gurgling, and roots on the rodding cutter are strong signs. A sewer camera inspection confirms it and shows exactly where roots are entering.</p>"),
    ("Will roots come back after rodding?",
     "<p>Almost always, yes, because rodding cuts roots but doesn't seal the joints they came through. Regrowth can take months to a couple of years.</p>"),
    ("Can roots break a sewer pipe?",
     "<p>Yes. Roots enter through small gaps, then thicken and can widen joints, crack pipe and eventually cause sections to break or collapse.</p>"),
    ("Is root damage covered by homeowners insurance?",
     "<p>Generally no. Root intrusion is usually treated as maintenance or gradual damage. Service line endorsements may cover some repairs. Check your policy.</p>"),
    ("What's the permanent fix for roots in a sewer line?",
     "<p>Sealing or replacing the joints roots use to get in, with a liner, spot repair or full replacement. A camera inspection shows which fits your line.</p>"),
]

# ===========================================================================
# SEWER RODDING COST
# ===========================================================================
RODDING_COST = """
<p>Sewer rodding cost depends on how the contractor gets into the line, how long and blocked the line is, whether roots are involved, and whether you need service after hours. A routine main line rodding through an accessible cleanout is the simplest and least expensive case. Pulling a toilet, working through a roof vent, heavy roots, or an emergency call all add to the price. Here's what to expect and when rodding stops being the most economical answer.</p>

<h2>Sewer Rodding Cost at a Glance</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Service</th><th>Typical range</th></tr></thead>
<tbody>
<tr><td>Main sewer line rodding (accessible cleanout, business hours)</td><td>$200–$450</td></tr>
<tr><td>Main line rodding through toilet or roof vent</td><td>$300–$600</td></tr>
<tr><td>Kitchen, tub or sink drain rodding</td><td>$150–$350</td></tr>
<tr><td>After-hours / weekend / holiday</td><td>Add $100–$250, or about 1.5× the daytime rate</td></tr>
<tr><td>Hydro jetting</td><td>$400–$1,000</td></tr>
<tr><td>Camera inspection added after rodding</td><td>$150–$350</td></tr>
</tbody></table></div>

<h2>What Affects Sewer Rodding Cost</h2>
<h3>Access</h3>
<p>A clean, accessible cleanout near where the line leaves the house is the fastest setup. If the cleanout is buried, seized or missing, the tech may need to pull a toilet or go through the roof, which takes more time. Adding a proper cleanout can make every future visit cheaper. See <a href="/guides/sewer-cleanout-installation-cost/">sewer cleanout installation cost</a>.</p>
<h3>Type and severity of the clog</h3>
<p>Grease and paper clear quickly. Heavy root masses take more passes and may need several blade sizes.</p>
<h3>Line length</h3>
<p>Longer laterals, common on deep lots, mean more cable and more time.</p>
<h3>Time of day</h3>
<p>Nights, weekends and holidays often cost more. Ask for the after-hours rate before the truck rolls.</p>
<h3>Add-ons</h3>
<p>A camera inspection, root treatment or hydro jetting adds cost but often saves money by showing whether the problem will just come back.</p>

{{IMG:sewer-rodding-cost-cleanout|Sewer rodding through a basement cleanout in a Forest Park, IL home|Close-up of a rodding cable entering an open basement cleanout fitting}}

<h2>What a Rodding Visit Should Include</h2>
<ul>
<li>Clearing the main line to the village main (not just past the clog)</li>
<li>Testing flow afterward</li>
<li>Telling you what came back on the cutter: roots, grease, paper or debris</li>
<li>A recommendation on whether a camera inspection is warranted</li>
<li>A clear price before work starts</li>
</ul>

<h2>Watch Out for Bait Pricing</h2>
<p>A very low advertised rodding price can come with surprise charges for "heavy roots," "difficult access" or required add-ons. Ask for the total expected price, what might change it, and whether there's a guarantee if the line clogs again soon after. Some contractors guarantee a rodding job for 30 to 90 days. Ask whether yours does, and get it in writing.</p>

<h2>When Rodding Stops Making Financial Sense</h2>
<p>Rodding is the right answer for a first-time clog, or for light roots in a sound pipe. It stops being the economical choice when:</p>
<ul>
<li>You're rodding more than once a year</li>
<li>Each backup causes cleanup costs or damage to finished space</li>
<li>The camera shows cracked, offset or broken pipe, not just roots</li>
<li>Roots return faster each time</li>
</ul>
<p>Add up a few years of rodding, plus the cost and stress of backups between visits, and compare it with a one-time spot repair or liner. See <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost</a> and <a href="/guides/tree-roots-in-sewer-line/">tree roots in sewer lines</a>.</p>

<h2>Maintenance Rodding</h2>
<p>If you know you have roots and aren't ready to repair, scheduled rodding before the line fully blocks, typically every 12 to 18 months, is cheaper and far less stressful than an emergency call. Some contractors offer maintenance pricing, so ask.</p>
"""

RODDING_COST_FAQS = [
    ("How much does sewer rodding cost?",
     "<p>Most main-line rodding visits cost $200 to $600, depending on access, the clog, line length and timing. You should get a price before work starts. Call {{CALL}}.</p>"),
    ("Why is rodding more expensive without a cleanout?",
     "<p>Going through a toilet or roof vent takes more time and setup, and carries more risk. Installing an accessible cleanout can lower future rodding costs.</p>"),
    ("Is hydro jetting better than rodding?",
     "<p>Jetting cleans the pipe more thoroughly, especially for grease and fine roots, but it costs more and isn't right for badly damaged clay pipe. Rodding is the standard first step.</p>"),
    ("How often should I rod my sewer line?",
     "<p>If you've had root backups, every 12 to 18 months is common for maintenance. If you need it more often, it's time to look at a repair.</p>"),
    ("Does rodding include a camera inspection?",
     "<p>Not usually. It's typically a separate service. It's worth adding if the clog is recurring or roots came back on the cutter.</p>"),
]

# ===========================================================================
# CLAY SEWER PIPE REPLACEMENT
# ===========================================================================
CLAY = """
<p>Clay sewer pipe replacement is one of the most common sewer projects in older west suburb homes, because most houses built before about the 1960s here were connected to the main with vitrified clay tile pipe. The clay itself can last a century or more. What fails are the joints between its short sections, which let roots in, shift out of line and leak. Your options range from a spot repair of one joint to lining or replacing the whole run.</p>

<h2>Why So Many West Suburb Homes Have Clay Sewer Pipe</h2>
<p>Vitrified clay was the standard material for residential sewer laterals for most of the 20th century. It resists corrosion and household chemicals, and it was widely available. When Oak Park, Berwyn, Forest Park and River Forest were building out, clay tile was the default. Most homes in Oak Park and Berwyn, and many in Forest Park and River Forest, were built before 1940. PVC became common for home sewer lines starting in the 1970s. So unless your line has already been replaced, it's probably clay outside the house and cast iron inside.</p>

<h2>How Clay Sewer Pipe Fails</h2>
<ul>
<li><strong>Joint failure:</strong> older clay joints were sealed with mortar or packing that deteriorates over time, opening gaps.</li>
<li><strong>Root intrusion</strong> through those gaps, the most common problem. See <a href="/guides/tree-roots-in-sewer-line/">tree roots in sewer lines</a>.</li>
<li><strong>Offset joints:</strong> sections shift as soil settles, freezes and thaws.</li>
<li><strong>Cracks and breaks</strong> from roots, ground movement or surface loads.</li>
<li><strong>Sags (bellies)</strong> where the bedding under the pipe settles.</li>
<li><strong>Collapse</strong> in the worst cases.</li>
</ul>

{{IMG:clay-sewer-pipe-replacement-old-tile|Old clay tile sewer pipe removed during sewer replacement in Berwyn, IL|Sections of old cracked clay tile sewer pipe lying beside a trench, with new PVC pipe in the trench}}

<h2>Signs Your Clay Sewer Line Needs Attention</h2>
<ul>
<li>Recurring clogs that need rodding</li>
<li>Slow drains throughout the house</li>
<li>Basement floor drain backups in dry weather</li>
<li>Sewer odor in the yard or basement</li>
<li>Sunken or soggy spots over the sewer route</li>
</ul>
<p>A <a href="/sewer-camera-inspection/">sewer camera inspection</a> shows the condition of every joint, and it's essential before deciding on any repair.</p>

<h2>Clay Sewer Pipe Replacement Options</h2>
<h3>Spot repair</h3>
<p>Replace one or a few failing sections with new pipe and proper couplings. It's best when the damage is limited and the rest of the clay line is in good shape.</p>
<h3>Sectional (spot) liner</h3>
<p>Seal one or two bad joints from inside the pipe, without digging. It's good for a root-infested joint under a parkway tree.</p>
<h3>Full cured-in-place lining</h3>
<p>Line the entire clay run, which eliminates every joint without trenching. The clay pipe must still hold its shape, and lining won't correct sags. <a href="/trenchless-sewer-repair/">More on trenchless repair</a>.</p>
<h3>Pipe bursting</h3>
<p>Split the old clay pipe and pull new pipe in along the same path through two pits.</p>
<h3>Full open-cut replacement</h3>
<p>Dig up the clay line and lay new pipe at the correct slope. It's the right choice for collapsed or badly sagging lines. New sewer lines are usually PVC or cast iron, laid to the Illinois Plumbing Code, with HDPE for pipe bursting where the village allows it. Your contractor will use whatever your village approves.</p>

<h2>Partial vs. Full Replacement</h2>
<p>If one joint has failed and the rest look good on camera, a spot repair is reasonable. But if the video shows roots at many joints, several offsets, or cracking along the run, fixing one spot often just moves the problem to the next joint. In that case full lining or replacement is usually better value. Ask the contractor to walk you through the video joint by joint.</p>

<h2>What It Costs</h2>
<p>Cost depends on how much pipe is involved, depth, method and whether the parkway or street is opened. See our <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost guide</a> for the factors and typical ranges.</p>
"""

CLAY_FAQS = [
    ("How long does clay sewer pipe last?",
     "<p>The clay material can last a century or more, but joints often fail much sooner because of roots, shifting and deteriorating seals. Condition matters more than age, and a camera inspection shows it.</p>"),
    ("Should I replace my clay sewer line before it fails?",
     "<p>Not necessarily. If a camera shows sound pipe with tight joints, there's no reason to replace it. If it shows multiple failing joints, planning a repair before a backup is usually cheaper and less stressful.</p>"),
    ("Can a clay sewer pipe be lined?",
     "<p>Yes. Clay is one of the most commonly lined pipes, as long as it still holds its shape and doesn't have major sags or collapsed sections.</p>"),
    ("What replaces clay sewer pipe?",
     "<p>New sewer laterals are usually PVC or cast iron, laid to the Illinois Plumbing Code, with HDPE for pipe bursting where the village allows it. Lining creates a new resin pipe inside the old clay.</p>"),
    ("Do I need a permit to replace a clay sewer line?",
     "<p>Yes. Each of the four villages requires a plumbing permit and an inspection for sewer replacement. Your contractor should pull it.</p>"),
]

# ===========================================================================
# EJECTOR PUMP REPLACEMENT COST
# ===========================================================================
EJECTOR_COST = """
<p>Ejector pump replacement cost depends on whether only the pump is swapped or the check valve, float, alarm, pit or wiring also needs work, and on whether it's an emergency call with sewage in the basement. In Oak Park, Berwyn, River Forest and Elmwood Park, thousands of homes with overhead sewers rely on a basement ejector pump, and most of them will need a new pump every 7 to 15 years. Here's what goes into the price, how to tell if you need a pump or a whole new pit, and how to avoid paying emergency rates.</p>

<h2>Ejector Pump Replacement Cost at a Glance</h2>
<p>These are approximate ranges for homes in Oak Park and the west suburbs. A site visit and a written quote set your actual price.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Job</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Sewage ejector pump replacement, like for like</td><td>$800–$2,500</td><td>Existing pit, piping and wiring reused</td></tr>
<tr><td>Emergency or after-hours replacement</td><td>$2,500–$4,000</td><td>Often includes cleanup of the pit area</td></tr>
<tr><td>New check valve on the discharge line</td><td>$150–$400</td><td>Often replaced with the pump</td></tr>
<tr><td>Float switch replacement only</td><td>$150–$350</td><td>When the pump is fine but won't turn on</td></tr>
<tr><td>High-water alarm, added or replaced</td><td>$150–$400</td><td>Cheap insurance for a finished basement</td></tr>
<tr><td>Battery or water-powered backup</td><td>$500–$1,500</td><td>Keeps basement fixtures usable in an outage</td></tr>
<tr><td>New sealed basin (pit) with pump</td><td>$2,500–$4,500</td><td>Cracked, undersized or unsealed pits</td></tr>
<tr><td>New ejector system where none existed</td><td>$3,500–$6,500+</td><td>See <a href="/guides/overhead-sewer-cost/">overhead sewer cost</a> for full conversions</td></tr>
</tbody></table></div>

<h2>What Drives Ejector Pump Replacement Cost</h2>
<h3>Pump type and size</h3>
<p>A sewage ejector pump has to pass solids, usually 2 inches, so it costs more than a sump pump. Cast iron pumps cost more up front than thermoplastic ones but usually last longer. The new pump should match the horsepower and lift your system needs. Undersizing it to save money shortens its life.</p>
<h3>What else has failed</h3>
<p>Many "dead pump" calls are really a stuck float, a tripped breaker or a worn check valve. A good contractor tests those first. If the pump is 10 or more years old, replacing the check valve and float with it usually makes sense, because you're already paying for the visit.</p>
<h3>Condition of the pit</h3>
<p>An old pit with a cracked basin, a lid that isn't sealed, or no vent should be fixed while the pump is out. That's when the price jumps from a swap to a basin replacement.</p>
<h3>Access</h3>
<p>Pits in a finished basement, under stairs or behind built-ins take longer. A pit in an open utility area is the quickest job.</p>
<h3>Emergency timing</h3>
<p>If the pump fails during a storm with water rising, you'll pay for a same-day visit, often at night or on a weekend. Replacing an aging pump on your schedule is almost always cheaper.</p>
<h3>Permits</h3>
<p>A like-for-like pump swap often doesn't need a permit, but a new pit, new wiring or re-piping may. Rules differ by village, so ask your contractor who pulls the permit and what it costs.</p>

{{IMG:overhead-sewer-ejector-pit-oak-park|Sewage ejector pit and pump in an Oak Park, IL basement with an overhead sewer|Basement corner with a sealed ejector pit, pump discharge pipe and new overhead sewer line along the ceiling}}

<h2>Signs Your Ejector Pump Needs Replacing</h2>
<ul>
<li>The high-water alarm goes off, or water rises in the floor drain or basement toilet</li>
<li>The pump runs constantly, cycles on and off quickly, or never shuts off</li>
<li>Loud grinding, rattling or humming without water moving</li>
<li>A sewage smell near the pit, which can mean a failed lid seal or vent</li>
<li>The pump is more than 10 years old and has never been serviced</li>
<li>The breaker trips whenever the pump starts</li>
</ul>
<p>If the alarm is going off, stop using basement fixtures, such as the washer, basement toilet and laundry tub, until it's checked. Upstairs fixtures on an overhead sewer still drain normally.</p>

<h2>Ejector Pump vs. Sump Pump: Not the Same Job</h2>
<p>Sump pumps handle clear groundwater from drain tile around the foundation. Ejector pumps handle sewage from basement fixtures. They're priced differently and aren't interchangeable. Putting a sump pump in a sewage pit is a common cause of early failure. Many west suburb basements have both, so make sure the quote names the right one.</p>

<h2>Repair or Replace?</h2>
<p>Repair makes sense when the pump is under about 7 years old and the problem is a float, switch or check valve. Replace it when the motor has failed, the pump is past 10 years, or it has been run dry or burned out. When a pump is replaced, ask the contractor to inspect the pit, lid seal, vent and discharge piping and tell you in writing if anything else is near the end of its life.</p>

<h2>Keeping Ejector Pump Costs Down</h2>
<ul>
<li><strong>Test it twice a year.</strong> Run water into a basement fixture and watch the pump start and stop. Test the alarm button.</li>
<li><strong>Keep wipes and grease out.</strong> "Flushable" wipes, paper towels and grease are the top causes of clogged ejector pumps.</li>
<li><strong>Replace on your schedule.</strong> If the pump is past 10 years, replacing it before storm season costs less than an emergency call in July.</li>
<li><strong>Add a backup.</strong> A battery backup costs less than one cleanup after a power outage.</li>
<li><strong>Ask about village programs.</strong> Pump swaps usually aren't covered, but new flood control often is. Oak Park, Berwyn and River Forest help pay for overhead sewers and backflow valves. See <a href="/guides/overhead-sewer-cost/">overhead sewer cost</a> for details.</li>
</ul>
"""

EJECTOR_COST_FAQS = [
    ("How much does it cost to replace a sewage ejector pump?",
     "<p>A like-for-like replacement in an existing pit usually costs about $800 to $2,500. Emergency calls, a new check valve, alarm or backup, or a new basin raise the total. A new pit and pump together often run $2,500 to $4,500.</p>"),
    ("How long does a sewage ejector pump last?",
     "<p>Most last about 7 to 10 years. Well-maintained cast iron pumps can last 15 years or more. Wipes, grease and running the pump dry shorten its life.</p>"),
    ("Can I replace an ejector pump myself?",
     "<p>It involves sewage, a sealed gas-tight lid and electrical work, and some villages require a licensed plumber or a permit for this work. Most homeowners hire a licensed plumber, who can also check the vent, seal and check valve.</p>"),
    ("What happens if my ejector pump stops working?",
     "<p>Basement fixtures that drain to the pit, like the floor drain, washer or basement toilet, can't empty, and water can rise in the pit and back up. Upstairs fixtures still drain on an overhead sewer. Stop using basement fixtures and call for service.</p>"),
    ("Does homeowners insurance cover ejector pump replacement?",
     "<p>Usually not the pump itself, because it's treated as wear and tear. A water backup or sump/ejector overflow endorsement may cover damage from a failed pump. Check your policy before you need it.</p>"),
]

# ===========================================================================
# BACKWATER VALVE INSTALLATION COST
# ===========================================================================
BACKWATER_COST = """
<p>Backwater valve installation cost in the west suburbs depends mostly on where the valve goes, how much basement floor has to be cut open, how deep the building drain is, and whether your village helps pay. A backwater valve (villages here usually call it a backflow valve) is a one-way gate in your sewer line that closes when the street sewer surcharges, so storm water and sewage can't push up through the basement floor drain. It costs much less than an <a href="/overhead-sewer/">overhead sewer</a>, and Oak Park, Berwyn and River Forest all help pay for one.</p>

<h2>Backwater Valve Installation Cost at a Glance</h2>
<p>These are approximate ranges for older homes in Oak Park, Berwyn, Forest Park, River Forest and Elmwood Park. The valve is cheap. Most of the cost is cutting concrete, digging to the pipe and restoring the floor.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Item</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Main-line backwater valve, installed in the basement floor</td><td>$3,000–$7,000</td><td>Includes saw-cutting, excavation, access box, concrete patch</td></tr>
<tr><td>Valve installed outside in the yard</td><td>$4,000–$8,000+</td><td>Deeper dig, needs an access riser</td></tr>
<tr><td>Valve on the floor-drain branch only</td><td>$1,000–$2,500</td><td>Protects one opening, not the whole house</td></tr>
<tr><td>Floor-drain standpipe or float plug</td><td>$50–$300</td><td>Low-cost, partial protection</td></tr>
<tr><td>Camera inspection before installing</td><td>$250–$500</td><td>Finds the right spot and checks the pipe</td></tr>
<tr><td>Village plumbing permit</td><td>Usually a few hundred dollars</td><td>Required for rebate programs</td></tr>
<tr><td>Annual inspection and cleaning</td><td>$150–$300</td><td>Keeps the flap sealing</td></tr>
<tr><td>Village cost-share (where offered)</td><td>Oak Park up to $3,500; Berwyn up to $3,500; River Forest up to $4,000–$7,500</td><td>Pre-approval usually required</td></tr>
</tbody></table></div>

<h2>What Drives Backwater Valve Cost</h2>
<h3>Where the valve goes</h3>
<p>Most valves here go in the basement floor on the building drain, just inside the front wall, so they protect every basement opening at once. That means saw-cutting the slab, digging down to the pipe, cutting in the valve and building an access box so it can be cleaned. An outdoor installation means a deeper dig in the yard and an access riser to grade.</p>
<h3>Depth and pipe condition</h3>
<p>A deep building drain, or old cast iron or clay that crumbles when it's cut, adds labor and pipe. A camera inspection first tells the contractor what they'll find and whether the line needs repair anyway.</p>
<h3>Floor and finish work</h3>
<p>Unfinished concrete is the simplest. Finished floors, walls or built-ins near the pipe have to come out and go back.</p>
<h3>Plumbing layout</h3>
<p>Some older homes have several drains entering the line in different places, or an old house trap. Each one can change where the valve has to go to protect the whole basement.</p>
<h3>Permits and paperwork</h3>
<p>The work needs a village plumbing permit and inspection. If you're using a village program, the paperwork and pre-approval add a step but often cut your cost in half.</p>

{{IMG:sewer-backup-basement-floor-drain-berwyn|Basement floor drain in a Berwyn, IL bungalow where a backwater valve can stop storm backups|Close-up of a basement floor drain in an older brick bungalow, with a wet concrete floor around it}}

<h2>Backwater Valve vs. Overhead Sewer: Which Is Worth It?</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th></th><th>Backwater valve</th><th>Overhead sewer</th></tr></thead>
<tbody>
<tr><td>Typical cost</td><td>$3,000–$7,000</td><td>$10,000–$20,000</td></tr>
<tr><td>How it protects</td><td>A flap closes when the street sewer backs up</td><td>No low opening for sewage to come up through</td></tr>
<tr><td>Maintenance</td><td>Clean and inspect yearly</td><td>Test the ejector pump and alarm yearly</td></tr>
<tr><td>Use fixtures during a storm?</td><td>Limit water use while the valve is closed</td><td>Yes, upstairs fixtures drain normally</td></tr>
<tr><td>Village cost-share?</td><td colspan="2">Oak Park, Berwyn and River Forest cover both</td></tr>
</tbody></table></div>
<p>A backwater valve is a strong choice for an unfinished or lightly finished basement, a tight budget, or a house where raising the sewer is hard. An overhead sewer is better for a finished basement, repeated serious backups, or a household that can't be careful about water use during a storm. For more, see <a href="/guides/overhead-sewer-cost/">overhead sewer cost</a>.</p>

<h2>Village Cost-Share Programs</h2>
<ul>
<li><a href="/oak-park-il/">Oak Park</a>: the Sewer Backup Protection Grant pays 50% of the cost of an overhead sewer or backflow valve, up to $3,500, for owner-occupied homes of 1 to 4 units</li>
<li><a href="/berwyn-il/">Berwyn</a>: the Residential Flood Mitigation Shared Cost Program has paid 50%, up to $3,500, for backflow valves and overhead sewers (call 708-788-2660 ext. 6434 to confirm what's open)</li>
<li><a href="/river-forest-il/">River Forest</a>: 50% up to $4,000, or 80% up to $6,000 in high-risk locations ($7,500 where access is limited)</li>
<li><a href="/forest-park-il/">Forest Park</a>: no program listed online; call the village before you start</li>
<li><a href="/elmwood-park-il/">Elmwood Park</a>: has helped pay for home flood control in the past; call Village Hall at 708-452-7300 to ask what's offered now</li>
</ul>
<p>Most programs require approval before any work starts, a permit and a passed final inspection. Don't sign a contract until you know whether your village needs to approve it first.</p>

<h2>Living With a Backwater Valve</h2>
<ul>
<li><strong>During a big storm,</strong> go easy on water. When the valve is closed, water from your own house can't leave either, so skip laundry and long showers until the rain eases.</li>
<li><strong>Once a year,</strong> open the access cover and have the flap and seat cleaned and checked. Debris that keeps the flap from closing is the most common cause of failure.</li>
<li><strong>Keep the access box clear</strong> so it can be reached quickly.</li>
<li><strong>Rod through the right access.</strong> Tell anyone rodding your line that there's a valve, so the cable doesn't damage the flap.</li>
</ul>
"""

BACKWATER_COST_FAQS = [
    ("How much does it cost to install a backwater valve?",
     "<p>A main-line backwater valve installed in the basement floor of an older west suburb home usually costs about $3,000 to $7,000, mostly for concrete cutting, excavation and restoration. Village programs in Oak Park, Berwyn and River Forest can cover up to half or more.</p>"),
    ("Is a backwater valve the same as a backflow valve?",
     "<p>In this context, yes. Villages and plumbers here often say backflow valve or check valve for a valve that stops sewer water from coming into the house. It's different from the backflow preventer on your water supply, which protects drinking water.</p>"),
    ("Does a backwater valve stop all basement flooding?",
     "<p>It stops sewage and storm water from coming up through drains connected to the sewer. It doesn't stop groundwater seeping through walls or water from overland flooding, which are sump pump and grading problems.</p>"),
    ("How long does it take to install a backwater valve?",
     "<p>Usually one to two days, plus time for the concrete patch to cure and for the village inspection.</p>"),
    ("Do I need a permit for a backwater valve?",
     "<p>Yes, a plumbing permit and inspection are standard, and village cost-share programs require them. Your contractor should pull the permit.</p>"),
]

# ===========================================================================
# SEWER CLEANOUT INSTALLATION COST
# ===========================================================================
CLEANOUT_COST = """
<p>Sewer cleanout installation cost depends on whether the cleanout goes inside on an exposed pipe or outside in the yard, how deep the sewer is, and whether it's a one-way or two-way cleanout. Many older homes in Oak Park, Berwyn, Forest Park and River Forest have no usable cleanout at all, so every rodding or camera visit starts by pulling a toilet or working through the floor drain. A proper cleanout usually pays for itself in cheaper, faster service calls. Here's what it costs and when it's worth adding.</p>

<h2>Sewer Cleanout Installation Cost at a Glance</h2>
<p>These are approximate ranges for homes in Oak Park and the west suburbs. A camera inspection and written quote set the real price.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Type of cleanout</th><th>Typical range</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Interior cleanout on an exposed pipe</td><td>$300–$900</td><td>Cut in a fitting where the pipe is reachable</td></tr>
<tr><td>Interior cleanout under the basement floor</td><td>$1,000–$2,500</td><td>Saw-cut and patch the slab</td></tr>
<tr><td>Exterior one-way cleanout</td><td>$1,400–$2,500</td><td>Excavation to the lateral, riser to grade</td></tr>
<tr><td>Exterior two-way cleanout</td><td>$2,000–$5,000</td><td>Access toward the house and toward the street</td></tr>
<tr><td>Added during a sewer repair or replacement</td><td>$300–$800 extra</td><td>The trench is already open</td></tr>
<tr><td>Replacing a broken or seized cap</td><td>$50–$250</td><td>When the old cap won't come off</td></tr>
<tr><td>Camera inspection with it</td><td>$250–$500</td><td>Often done right after the cleanout goes in</td></tr>
<tr><td>Village plumbing permit</td><td>Usually a few hundred dollars</td><td>Usually pulled by the contractor</td></tr>
</tbody></table></div>

<h2>What Drives Sewer Cleanout Cost</h2>
<h3>Inside vs. outside</h3>
<p>If the main drain is exposed in the basement, adding a cleanout fitting is a short job. If it's under the slab, the floor must be cut and patched. An outside cleanout means digging down to the lateral, which is the most expensive option but gives the best access.</p>
<h3>Depth</h3>
<p>Laterals in these towns are often several feet down. Deeper digs need more labor, more shoring and more restoration.</p>
<h3>One-way vs. two-way</h3>
<p>A one-way cleanout points toward the street. A two-way cleanout lets a contractor rod or camera both toward the house and toward the main, which is the most useful setup for future work.</p>
<h3>What's on top</h3>
<p>Lawn is cheap to restore. Concrete walks, pavers and landscaping cost more. Ask whether restoration is in the quote.</p>
<h3>Pipe condition</h3>
<p>When old clay or cast iron is opened up, it sometimes turns out to need more repair than expected. A camera inspection first reduces surprises.</p>

{{IMG:sewer-rodding-cost-cleanout|Basement sewer cleanout used for rodding in a Forest Park, IL home|Close-up of a rodding cable entering an open basement cleanout fitting}}

<h2>Is a Sewer Cleanout Worth It?</h2>
<p>For a house that needs rodding every year or two because of roots, usually yes. Without one, many visits start by pulling a toilet and resetting it, which adds time and cost, and some lines can't be cleared fully from inside the house. A cleanout also makes a <a href="/sewer-camera-inspection/">sewer camera inspection</a> faster and more accurate, and gives a crew quick access in an emergency. Signs you'd benefit:</p>
<ul>
<li>Rodding visits that start by pulling a toilet or going through the roof</li>
<li>A cleanout cap that's buried, seized, cracked or painted over</li>
<li>Root backups that come back regularly</li>
<li>A planned sewer repair or replacement, when adding one costs little extra</li>
</ul>
<p>See <a href="/guides/sewer-rodding-cost/">sewer rodding cost</a> for how access changes the price of each visit.</p>

<h2>Where Cleanouts Are in Older West Suburb Homes</h2>
<p>In many older homes here, the main access is a capped fitting near the front basement wall where the sewer leaves the house, or a plug inside the floor drain. Some houses have an old house trap with two caps in the floor. These work for some jobs, but they're often small, rusted shut or awkwardly placed. A modern cleanout at the building drain or just outside the foundation gives full-size access to the lateral.</p>

<h2>Permits</h2>
<p>A new cleanout is plumbing work on the sewer and usually needs a permit and inspection. In <a href="/river-forest-il/">River Forest</a>, for example, cleanouts need a plumbing permit signed by an Illinois-licensed plumber. Your contractor should pull the permit for whichever village you're in.</p>

<h2>Ways to Keep the Cost Down</h2>
<ul>
<li><strong>Add it during other work.</strong> If you're replacing or lining the sewer, a cleanout costs far less while the line is open. See <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost</a>.</li>
<li><strong>Go inside when it's enough.</strong> If the pipe is exposed in the basement, an interior cleanout may give all the access you need.</li>
<li><strong>Camera first.</strong> Know the depth and pipe condition before anyone digs.</li>
<li><strong>Get the scope in writing,</strong> including the cleanout type, location, restoration and permit.</li>
</ul>
"""

CLEANOUT_COST_FAQS = [
    ("How much does it cost to install a sewer cleanout?",
     "<p>An interior cleanout on an exposed pipe often costs about $300 to $900. An exterior cleanout usually runs $1,400 to $2,500 for one-way and $2,000 to $5,000 for two-way, depending on depth and what has to be restored.</p>"),
    ("Do I need a sewer cleanout?",
     "<p>It isn't always required for an existing home, but it makes rodding and camera inspections faster and cheaper. If your line clogs regularly or every visit means pulling a toilet, it's usually worth adding.</p>"),
    ("What is a two-way cleanout?",
     "<p>A two-way cleanout has openings that point both toward the house and toward the street, so the whole line can be rodded or inspected from one spot outside.</p>"),
    ("Can a cleanout be added without digging up the yard?",
     "<p>Often, yes. If the main drain is exposed in the basement, a cleanout can be cut in there. An outside cleanout needs a small excavation down to the lateral.</p>"),
    ("Where is my sewer cleanout?",
     "<p>In older west suburb homes, look for a capped pipe near the front basement wall where the sewer leaves the house, a plug in the floor drain, or two caps in the floor from an old house trap. Some homes have an outside cleanout near the foundation.</p>"),
]

# ===========================================================================
# HOW TO CHOOSE A SEWER COMPANY IN OAK PARK
# ===========================================================================
LICENSE_URL = "https://dph.illinois.gov/topics-services/environmental-health-protection/plumbing.html"

CHOOSE = f"""
<p>Choosing a sewer company in Oak Park comes down to a few things you can check before anyone starts digging: an Illinois plumbing license, insurance, a camera inspection you can see for yourself, and a written quote that spells out the method, permits and restoration. Oak Park's old clay laterals, big parkway trees and village permit rules make some companies a better fit than others. Below is a checklist for comparing them, the questions to ask, and a list of established companies that serve Oak Park.</p>

<h2>What to Check Before You Hire a Sewer Company</h2>
<ul>
<li><strong>Illinois plumbing license.</strong> Sewer work in Illinois must be done by, or under, a plumber licensed by the Illinois Department of Public Health, and plumbing contractors must register with the state every year. You can check a license on the <a href="{LICENSE_URL}" rel="nofollow noopener">IDPH plumbing program page</a>.</li>
<li><strong>Liability insurance.</strong> Ask for a certificate of insurance. Work in the parkway or street needs it, and River Forest requires plumbers working there to carry at least $1 million in coverage and post a $25,000 bond.</li>
<li><strong>Camera first.</strong> A good company puts a camera in the line before quoting a repair, and gives you the video. See <a href="/sewer-camera-inspection/">sewer camera inspection</a>.</li>
<li><strong>A written, itemized quote.</strong> It should name the method (spot repair, full replacement, lining), the length of pipe, the pipe material, the permit, restoration and the warranty.</li>
<li><strong>They pull the permit.</strong> Sewer repairs in Oak Park need a village plumbing permit, plus a right-of-way permit for parkway or street work. The contractor should handle both.</li>
<li><strong>Experience with old homes and parkway trees.</strong> Oak Park requires tree protection around parkway trees during construction. A company that works here often knows the rules and how to work around the roots.</li>
<li><strong>Clear pricing for rodding.</strong> Be wary of very low advertised rodding prices that grow once the truck arrives. See <a href="/guides/sewer-rodding-cost/">sewer rodding cost</a> for typical local ranges.</li>
</ul>

<h2>Questions to Ask on the Phone</h2>
<ol>
<li>Are you licensed in Illinois, and who is the licensed plumber on my job?</li>
<li>What does a main line rodding cost through my cleanout, and what if you have to pull a toilet?</li>
<li>Will you run a camera, and will I get a copy of the video?</li>
<li>Do you do spot repairs and lining, or only full replacement?</li>
<li>Who pulls the Oak Park permit, and is it in the quote?</li>
<li>What restoration is included: lawn, sidewalk, driveway, street patch?</li>
<li>What warranty do you give on labor and materials, in writing?</li>
<li>Do you charge more for nights, weekends or emergencies?</li>
</ol>

<h2>Red Flags</h2>
<ul>
<li>A full replacement quote with no camera video to back it up</li>
<li>Pressure to sign the same day, or a price that's only good "right now"</li>
<li>No written quote, or a quote that leaves out permits and restoration</li>
<li>Asking you to pull the permit yourself</li>
<li>Large cash deposits before any work is scheduled</li>
</ul>

{{{{IMG:sewer-camera-inspection-oak-park-home|Sewer camera inspection at an older Oak Park, IL home before choosing a repair company|Technician feeding a sewer inspection camera into a basement cleanout of an older home}}}}

<div class="callout"><p><strong>Rather not call around?</strong> Call {{{{CALL}}}} or use the free estimate form. We'll match you with an independent, licensed and insured local contractor who serves Oak Park, usually the same day. You can still compare them against the checklist above.</p></div>

<h2>Sewer and Plumbing Companies That Serve Oak Park</h2>
<p>These are established companies that list sewer or drain services in Oak Park. The list is in alphabetical order, and details come from each company's own website as of December 2026. West Suburbs Sewer Pros is not affiliated with these companies, and listing them isn't an endorsement. Check the license, insurance and recent reviews of any company before you hire it.</p>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Company</th><th>Based in</th><th>Sewer services listed on their site</th></tr></thead>
<tbody>
<tr><td><a href="https://www.baethkeplumbing.com/plumbing/oak-park/" rel="nofollow noopener">John Baethke &amp; Son Plumbing</a></td><td>Chicago (since 1993)</td><td>Main sewer line repair, sewer line cleaning</td></tr>
<tr><td><a href="https://mrrooter.com/oak-park" rel="nofollow noopener">Mr. Rooter Plumbing of Oak Park</a></td><td>Oak Park area (franchise)</td><td>Sewer repair, camera inspection, trenchless repair, pipe lining, drain jetting</td></tr>
<tr><td><a href="https://www.nuzzoplumbing.com/oak-park-plumber" rel="nofollow noopener">Nuzzo Sewer &amp; Plumbing</a></td><td>Chicago (since 1948)</td><td>Sewer repair, sewer installation, sewer rodding</td></tr>
<tr><td><a href="https://reegplumbing.com/" rel="nofollow noopener">Reeg Plumbing</a></td><td>Oak Park (Madison Street)</td><td>General plumbing and drain clearing</td></tr>
<tr><td><a href="https://www.rotorooter.com/oakparkil/" rel="nofollow noopener">Roto-Rooter (Oak Park)</a></td><td>National company, local service</td><td>Sewer line service, camera inspection, excavation; 24/7</td></tr>
<tr><td><a href="https://www.scottishplumber.com/areas-served/oak-park/" rel="nofollow noopener">The Scottish Plumber</a></td><td>Villa Park</td><td>Camera inspection, rodding, trenchless lining, overhead sewers</td></tr>
</tbody></table></div>
<p>Own a sewer company that serves Oak Park and want to be listed, or to have your details corrected? <a href="/contact/">Contact us</a>.</p>

<h2>Oak Park Details Any Good Sewer Company Should Know</h2>
<ul>
<li><strong>Who owns what.</strong> The homeowner generally owns the lateral all the way to the village main, which is often under the middle of the street. See <a href="/guides/does-the-village-pay-for-sewer-line-repair/">does the village pay for sewer line repair?</a></li>
<li><strong>Permits.</strong> Plumbing permits go through the village's Permits Processing Division (708-358-5430). Parkway and street work also needs a right-of-way permit.</li>
<li><strong>Flood control grant.</strong> Oak Park's Sewer Backup Protection Grant pays 50% of the cost of an overhead sewer or backflow valve, up to $3,500, for owner-occupied homes of 1 to 4 units. A company that knows the program can help with the paperwork. More: <a href="/oak-park-il/">sewer repair in Oak Park</a>.</li>
<li><strong>Insurance.</strong> Most policies don't pay to fix the pipe itself. See <a href="/guides/does-insurance-cover-sewer-line-repair/">does insurance cover sewer line repair?</a></li>
</ul>
"""

CHOOSE_FAQS = [
    ("How do I find a good sewer company in Oak Park?",
     "<p>Check the Illinois plumbing license and insurance, ask for a camera inspection and the video, and get a written, itemized quote that includes the permit and restoration. Compare two or three quotes for the same scope.</p>"),
    ("How do I check if a plumber is licensed in Illinois?",
     f"<p>Plumbers are licensed by the Illinois Department of Public Health, and plumbing contractors register with IDPH every year. You can look them up through the <a href=\"{LICENSE_URL}\" rel=\"nofollow noopener\">IDPH plumbing program</a>, and ask the company for the license number of the plumber on your job.</p>"),
    ("Should I get more than one quote for sewer repair?",
     "<p>For anything beyond rodding, yes. Two or three quotes based on the same camera video make it easy to see whether a spot repair, lining or full replacement is really needed.</p>"),
    ("Is the cheapest sewer company the best choice?",
     "<p>Not always. A low quote that leaves out permits, restoration or a warranty can cost more in the end. Compare what's included, not just the total.</p>"),
    ("What does West Suburbs Sewer Pros do?",
     "<p>We're a referral service. We connect Oak Park and west suburb homeowners with independent, licensed and insured local sewer contractors. We don't do the work ourselves.</p>"),
]

# ===========================================================================
# DOES THE VILLAGE PAY FOR SEWER LINE REPAIR?
# ===========================================================================
VILLAGE_PAYS = """
<p>In most cases, no: in Oak Park, Berwyn, Forest Park, River Forest and Elmwood Park, the homeowner owns the sewer lateral from the house all the way to the public main, and pays to repair it, even the part under the parkway and street. The village maintains the main itself. There are a few important exceptions, though. River Forest helps pay for structural repairs under the roadway, and several villages help pay for flood control like overhead sewers and backflow valves. Here's who pays for what, town by town.</p>

<h2>Who Owns the Sewer Line: You or the Village?</h2>
<p>Your sewer has two parts:</p>
<ul>
<li><strong>The lateral</strong> (also called the service line or house sewer) runs from your foundation, under the yard and parkway, to the main. In these towns the homeowner generally owns and maintains all of it, including the connection to the main. The main is often under the middle of the street, so your pipe can run under the sidewalk, parkway and half the road.</li>
<li><strong>The main</strong> is the large public sewer under the street. The village or city owns and maintains it.</li>
</ul>
<p>So a root clog, crack or collapse in the lateral is usually the homeowner's to fix and pay for, even if it's under the street. A blockage or break in the main is the village's.</p>

<h2>Town-by-Town: What the Village Pays For</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Town</th><th>Lateral repair</th><th>Flood control help</th></tr></thead>
<tbody>
<tr><td><a href="/oak-park-il/">Oak Park</a></td><td>Homeowner pays</td><td>50% of an overhead sewer or backflow valve, up to $3,500 (owner-occupied, 1 to 4 units)</td></tr>
<tr><td><a href="/berwyn-il/">Berwyn</a></td><td>Homeowner pays (the city says the owner is responsible from the house to the main)</td><td>50%, up to $3,500, for overhead sewers and backflow valves; call 708-788-2660 ext. 6434 to confirm what's open</td></tr>
<tr><td><a href="/forest-park-il/">Forest Park</a></td><td>Homeowner pays</td><td>No program listed online; call the village</td></tr>
<tr><td><a href="/river-forest-il/">River Forest</a></td><td>Homeowner pays, but the village reimburses structural repairs under the roadway, up to $7,500</td><td>50% up to $4,000, or 80% up to $6,000 in high-risk locations ($7,500 where access is limited)</td></tr>
<tr><td><a href="/elmwood-park-il/">Elmwood Park</a></td><td>Homeowner pays</td><td>Has helped in the past; call Village Hall at 708-452-7300</td></tr>
</tbody></table></div>
<p>Programs change, run out of money or pause, and most require approval before work starts. Always check with the village before you sign a contract.</p>

<h2>When the Village Does Pay</h2>
<h3>The problem is in the main</h3>
<p>If a camera shows your lateral is clear and the blockage or break is in the public main, it's the village's problem. Report it to public works with the camera video and the locator's distance to the problem. In Forest Park, main-line problems go to the Department of Streets and Public Improvements at 708-615-6266.</p>
<h3>A village reimbursement program applies</h3>
<p>River Forest's Sewer Lateral Repair Reimbursement Program helps pay for structural repairs to the part of the lateral under the roadway, up to $7,500. Approval and village rules apply, so contact the village before the work.</p>
<h3>You're adding flood control</h3>
<p>Oak Park, Berwyn and River Forest help pay for overhead sewers and backflow valves that stop storm backups. These programs don't pay to fix a broken lateral, but they can cut the cost of protecting your basement by half or more. See <a href="/guides/overhead-sewer-cost/">overhead sewer cost</a> and <a href="/guides/backwater-valve-installation-cost/">backwater valve installation cost</a>.</p>

{{IMG:sewer-line-repair-excavation-berwyn|Sewer lateral repair under the parkway in front of a Berwyn, IL home|Excavation in a parkway between the sidewalk and street, with a crew repairing an old sewer lateral}}

<h2>How to Prove the Problem Is the Village's</h2>
<ol>
<li>Have the line rodded if it's backed up, then run a <a href="/sewer-camera-inspection/">camera inspection</a> all the way to the main.</li>
<li>Ask for the video and the locator readings: the distance from the cleanout and the depth of the problem.</li>
<li>If the problem is at or past the connection to the main, send the video to the village's public works department and ask them to inspect.</li>
<li>Don't dig in the street yourself. Work in the right-of-way needs a village permit.</li>
</ol>

<h2>Why the Street Portion Costs So Much</h2>
<p>When the break is under the street, the repair needs a right-of-way permit, traffic control, saw-cutting pavement and a street patch to village standards. That can add thousands of dollars. Trenchless lining can often fix the street section without opening the road. See <a href="/trenchless-sewer-repair/">trenchless sewer repair</a> and <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost</a>.</p>

<h2>Other Ways to Lower What You Pay</h2>
<ul>
<li><strong>Insurance:</strong> a service line endorsement may cover the pipe. See <a href="/guides/does-insurance-cover-sewer-line-repair/">does insurance cover sewer line repair?</a></li>
<li><strong>Spot repair or lining</strong> instead of full replacement, if the camera shows the damage is limited</li>
<li><strong>Bundle work:</strong> fix the lateral and add flood control at the same time to share permits and digging</li>
<li><strong>Get two or three quotes</strong> based on the same camera video. See <a href="/guides/choose-sewer-company-oak-park/">how to choose a sewer company</a>.</li>
</ul>
"""

VILLAGE_PAYS_FAQS = [
    ("Does the village pay for sewer line replacement?",
     "<p>Usually not. In Oak Park, Berwyn, Forest Park, River Forest and Elmwood Park, the homeowner generally owns the lateral all the way to the main and pays for its repair or replacement. River Forest reimburses structural repairs under the roadway, up to $7,500.</p>"),
    ("Is the sewer line under the street my responsibility?",
     "<p>In these towns, generally yes. Your lateral runs to the main, which is often under the middle of the street, and the homeowner owns that whole run. The main itself belongs to the village.</p>"),
    ("Who pays if the village main is blocked?",
     "<p>The village. If a camera inspection shows your lateral is clear and the problem is in the main, report it to public works with the video.</p>"),
    ("Do villages help pay to prevent sewer backups?",
     "<p>Several do. Oak Park and Berwyn have paid 50% up to $3,500 for overhead sewers and backflow valves, and River Forest pays 50% up to $4,000, or more in high-risk spots. Approval is usually required before work starts.</p>"),
    ("Does a parkway tree make the village responsible for root damage?",
     "<p>Generally no. Roots get into the lateral through leaking joints, and the lateral is the homeowner's. Parkway trees are village property, though, so the village has to approve any work near them.</p>"),
]

# ===========================================================================
# DOES INSURANCE COVER SEWER LINE REPAIR?
# ===========================================================================
INSURANCE = """
<p>Standard homeowners insurance usually doesn't pay to repair or replace a sewer line. Most policies treat a cracked, root-filled or worn-out pipe as wear and tear, which they exclude. Two add-ons change that: a <strong>service line endorsement</strong>, which can cover the pipe itself, and a <strong>sewer or water backup endorsement</strong>, which covers damage inside your home when sewage backs up. Many Oak Park and west suburb homeowners have one but not the other. Here's what each covers and what to do before you file a claim.</p>

<h2>What Homeowners Insurance Usually Covers (and Doesn't)</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Situation</th><th>Standard policy</th><th>With the right endorsement</th></tr></thead>
<tbody>
<tr><td>Repairing or replacing the sewer pipe</td><td>Usually not covered</td><td>Service line endorsement may cover it</td></tr>
<tr><td>Tree roots in the line</td><td>Usually not covered</td><td>Service line coverage may cover the repair; read the exclusions</td></tr>
<tr><td>Damage to the basement from a sewer backup</td><td>Usually excluded</td><td>Sewer/water backup endorsement, up to its limit</td></tr>
<tr><td>Routine rodding</td><td>Not covered (maintenance)</td><td>Usually still not covered</td></tr>
<tr><td>Street flooding coming in from outside</td><td>Not covered</td><td>Flood insurance, not a backup endorsement</td></tr>
<tr><td>Overhead sewer or backflow valve</td><td>Not covered (prevention)</td><td>Some insurers offer a discount; ask</td></tr>
</tbody></table></div>
<p>Every policy is different. This is general information, not insurance advice. Your policy and agent have the final word.</p>

<h2>Service Line Coverage: Paying for the Pipe</h2>
<p>A service line endorsement covers buried utility lines on your property, often including the sewer lateral. It's usually an inexpensive add-on with its own limit and deductible. Things to check:</p>
<ul>
<li><strong>The limit.</strong> Many are $10,000 to $25,000. A full replacement with a street opening can cost more.</li>
<li><strong>Where coverage ends.</strong> In these towns you own the lateral all the way to the main under the street. Make sure the coverage doesn't stop at the property line.</li>
<li><strong>Wear and tear and roots.</strong> Some endorsements exclude gradual deterioration or roots. Read the exclusions.</li>
<li><strong>Restoration and excavation.</strong> Ask whether digging, lawn, sidewalk and street restoration are included.</li>
</ul>

<h2>Sewer Backup Coverage: Paying for the Basement</h2>
<p>A sewer or water backup endorsement pays for damage when sewage or water backs up through your drains: cleanup, drywall, flooring and belongings, up to its limit. It usually doesn't pay to fix the pipe that caused it. With older combined sewers that surcharge in heavy storms, this coverage matters in Oak Park, Berwyn, Forest Park, River Forest and Elmwood Park. If you have a finished basement, check that the limit is high enough to cover it. See <a href="/sewer-backup-basement/">basement flooding and sewer backup</a>.</p>

{{IMG:basement-flooding-sewer-backup-oak-park|Basement sewer backup damage in an Oak Park, IL home that may be covered by a water backup endorsement|Water pooled around a basement floor drain after a heavy storm in an older home}}

<h2>Before You File a Claim</h2>
<ol>
<li><strong>Stop the damage.</strong> Stop using water and get the line rodded if it's backed up.</li>
<li><strong>Document everything.</strong> Take photos and video of the water, the damage and the floor drain before cleanup.</li>
<li><strong>Get a camera inspection.</strong> The video shows the cause (roots, a break, a sag or a storm surcharge), which is what the insurer will ask about. See <a href="/sewer-camera-inspection/">sewer camera inspection</a>.</li>
<li><strong>Call your agent promptly.</strong> Ask which coverage applies and what the deductible and limit are.</li>
<li><strong>Keep every receipt</strong> for rodding, cleanup, repairs and anything you throw away.</li>
<li><strong>Get a written repair quote</strong> with the method, length, permit and restoration. See <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost</a>.</li>
</ol>

<h2>Home Warranties and Utility Line Plans</h2>
<p>Home warranties and third-party utility line plans sometimes cover sewer laterals, often with low limits and many exclusions. Read the contract closely before relying on one, and compare it with a service line endorsement from your own insurer.</p>

<h2>If Insurance Won't Pay</h2>
<ul>
<li>Check whether your village helps. River Forest reimburses some repairs under the street, and Oak Park, Berwyn and River Forest help pay for flood control. See <a href="/guides/does-the-village-pay-for-sewer-line-repair/">does the village pay for sewer line repair?</a></li>
<li>Ask about a spot repair or <a href="/trenchless-sewer-repair/">trenchless lining</a> if the damage is limited.</li>
<li>Get two or three quotes based on the same camera video. See <a href="/guides/choose-sewer-company-oak-park/">how to choose a sewer company</a>.</li>
<li>Add service line and backup coverage now, so the next problem is covered.</li>
</ul>
"""

INSURANCE_FAQS = [
    ("Does homeowners insurance cover sewer line repair?",
     "<p>A standard policy usually doesn't, because a worn, cracked or root-filled pipe is treated as wear and tear. A service line endorsement can cover the pipe repair, up to its limit.</p>"),
    ("Does insurance cover tree roots in a sewer line?",
     "<p>Usually not under a standard policy. Some service line endorsements cover root damage and some exclude it, so read yours.</p>"),
    ("Does homeowners insurance cover a sewer backup in the basement?",
     "<p>Only if you have a sewer or water backup endorsement, which covers the damage inside your home up to its limit. It usually doesn't cover fixing the pipe.</p>"),
    ("Is sewer backup the same as flood insurance?",
     "<p>No. Flood insurance covers water coming in from outside, like street flooding. Sewer backup coverage is a separate endorsement on your homeowners policy.</p>"),
    ("How much does service line coverage cost?",
     "<p>It's usually an inexpensive add-on to a homeowners policy, but prices and limits vary by insurer. Ask your agent for the cost, limit, deductible and exclusions.</p>"),
]

# ===========================================================================
# GUIDES HUB
# ===========================================================================
_cards = "".join(
    f'<div class="card"><h3><a href="/guides/{g["slug"]}/">{g["name"]}</a></h3><p>{g["blurb"]}</p></div>'
    for g in C.GUIDES)

HUB = f"""
<p>These sewer repair guides answer the questions homeowners in Oak Park, Berwyn, Forest Park, River Forest and Elmwood Park ask most: what things cost, what causes the problem, and what the options are. They're written in plain language, without sales pressure. Where local facts, prices or village rules need confirming, we say so instead of guessing.</p>
<h2>Sewer Cost Guides &amp; How-To Articles</h2>
<div class="cards">{_cards}</div>
<h2>Need Help Right Now?</h2>
<p>If sewage is backing up, skip the reading: stop running water and call {{{{CALL}}}}. Then see <a href="/sewer-backup-basement/">what to do when your basement floods</a>.</p>
"""

HUB_FAQS = [
    ("Where do your cost ranges come from?",
     "<p>Cost ranges are based on input from licensed contractors serving these towns and are reviewed before publishing. Every house is different, so a camera inspection and written quote are the only way to get your actual price.</p>"),
    ("Can I get a quote over the phone?",
     "<p>You can get the price of rodding or a camera inspection over the phone. Repair and replacement prices depend on what the camera finds, so a firm quote comes after the inspection.</p>"),
    ("Which guide should I start with?",
     "<p>If you have recurring clogs, start with <a href=\"/guides/tree-roots-in-sewer-line/\">tree roots in sewer lines</a>. If you've been quoted a replacement, read the <a href=\"/guides/sewer-line-replacement-cost/\">sewer line replacement cost</a> guide. If you are comparing companies, read <a href=\"/guides/choose-sewer-company-oak-park/\">how to choose a sewer company</a>. If storms flood your basement, see <a href=\"/guides/overhead-sewer-cost/\">overhead sewer cost</a> or <a href=\"/guides/backwater-valve-installation-cost/\">backwater valve installation cost</a>. If your ejector pump alarm is going off, read <a href=\"/guides/ejector-pump-replacement-cost/\">ejector pump replacement cost</a>.</p>"),
]


PAGES = [
    {
        "path": "/guides/",
        "kind": "hub",
        "crumbs": [("Guides", "/guides/")],
        "title": "Sewer Repair &amp; Cost Guides | West Suburbs Sewer Pros",
        "meta": "Plain-language sewer guides for Oak Park &amp; west suburb homeowners: repair costs, tree roots, clay pipe &amp; overhead sewers. Call {{PHONE}}.",
        "h1": "Sewer Repair Guides for West Suburb Homeowners",
        "lede": "Costs, causes and options, explained plainly. Have a backup right now? Call {{CALL}}.",
        "body": HUB, "faqs": HUB_FAQS, "faq_heading": "About Our Guides",
    },
    page("sewer-line-replacement-cost", "sewer-line-repair",
         title="Sewer Line Replacement Cost in the West Suburbs",
         meta="Sewer line replacement cost &amp; sewer line repair cost in Oak Park &amp; the west suburbs: what drives price, trenchless vs. dig. Call {{PHONE}}.",
         h1="Sewer Line Replacement Cost: What West Suburb Homeowners Should Expect",
         lede="What drives the price of sewer line repair and replacement, how trenchless compares, and how to read a quote.",
         hero_img=("sewer-line-replacement-cost-oak-park", "Sewer line replacement in progress at an Oak Park, IL home",
                   "Excavation crew replacing a sewer line in front of an older home, with new pipe ready beside the trench"),
         body=REPLACEMENT_COST, faqs=REPLACEMENT_COST_FAQS, faq_heading="Sewer Line Replacement Cost FAQ",
         cta_heading="Get a Real Price for Your Sewer Line"),
    page("overhead-sewer-cost", "overhead-sewer",
         title="Overhead Sewer Cost: Price Factors &amp; Rebates",
         meta="Overhead sewer cost for west suburb homes: what drives the price, backflow valve comparison and village rebates. Free estimate: {{PHONE}}.",
         h1="Overhead Sewer Cost: What Goes Into the Price",
         lede="Price factors, backflow valve comparison, and how village rebates can offset an overhead sewer conversion.",
         hero_img=("overhead-sewer-cost-ejector-pump", "Overhead sewer ejector pump and pit in a west suburban basement",
                   "New sewage ejector pump being lowered into a basement pit, with discharge piping"),
         body=OVERHEAD_COST, faqs=OVERHEAD_COST_FAQS, faq_heading="Overhead Sewer Cost FAQ",
         cta_heading="Get an Itemized Overhead Sewer Quote"),
    page("tree-roots-in-sewer-line", "sewer-rodding",
         title="Tree Roots in Sewer Line: Signs, Fixes &amp; Prevention",
         meta="Tree roots in your sewer line? Warning signs, why roots keep coming back, and permanent fixes for older west suburb homes. Call {{PHONE}}.",
         h1="Tree Roots in Your Sewer Line: Signs, Fixes and Prevention",
         lede="Why roots keep coming back, and how to stop the yearly rodding cycle for good.",
         hero_img=("tree-roots-sewer-line-parkway-tree", "Mature parkway tree above a sewer line in Oak Park, IL",
                   "Large parkway elm or maple in front of an older home, with the sewer route marked on the grass"),
         body=ROOTS, faqs=ROOTS_FAQS, faq_heading="Tree Roots in Sewer Line FAQ",
         cta_heading="Roots Back Again? Find a Permanent Fix"),
    page("sewer-rodding-cost", "sewer-rodding",
         title="Sewer Rodding Cost: What to Expect in the West Suburbs",
         meta="Sewer rodding cost in Oak Park &amp; the west suburbs: price factors, what's included, and when rodding stops making sense. Call {{PHONE}}.",
         h1="Sewer Rodding Cost: What to Expect",
         lede="What changes the price of a rodding visit, what should be included, and when it's time to fix the pipe instead.",
         hero_img=("sewer-rodding-cost-technician", "Sewer rodding technician at work in a Berwyn, IL basement",
                   "Technician operating a drum-style sewer rodding machine in an unfinished basement"),
         body=RODDING_COST, faqs=RODDING_COST_FAQS, faq_heading="Sewer Rodding Cost FAQ",
         cta_heading="Get a Rodding Price Before Anyone Comes Out"),
    page("clay-sewer-pipe-replacement", "sewer-line-repair",
         title="Clay Sewer Pipe Replacement: Options &amp; What to Expect",
         meta="Clay sewer pipe replacement for older west suburb homes: how clay fails, spot repair vs. lining vs. replacement. Free quote: {{PHONE}}.",
         h1="Clay Sewer Pipe Replacement: Your Options",
         lede="Why so many older homes still drain through clay tile, how it fails, and how to choose between repair, lining and replacement.",
         hero_img=("clay-sewer-pipe-replacement-trench", "Clay sewer pipe replacement trench at a River Forest, IL home",
                   "Trench showing old clay tile sewer pipe sections being replaced with new pipe"),
         body=CLAY, faqs=CLAY_FAQS, faq_heading="Clay Sewer Pipe FAQ",
         cta_heading="Find Out What Shape Your Clay Line Is In"),
    page("ejector-pump-replacement-cost", "overhead-sewer",
         title="Ejector Pump Replacement Cost in the West Suburbs",
         meta="Sewage ejector pump replacement cost in Oak Park &amp; the west suburbs: pump, pit, alarm &amp; backup prices, and repair vs. replace. Call {{PHONE}}.",
         h1="Ejector Pump Replacement Cost: What to Expect",
         lede="What a new sewage ejector pump costs, what else may need replacing, and how to avoid paying emergency rates.",
         hero_img=("overhead-sewer-cost-ejector-pump", "Sewage ejector pump replacement in a west suburban basement pit",
                   "New sewage ejector pump being lowered into a basement pit, with discharge piping"),
         service_schema={"name": "Sewage Ejector Pump Replacement", "type": "Ejector pump replacement"},
         published="2026-12-14",
         body=EJECTOR_COST, faqs=EJECTOR_COST_FAQS, faq_heading="Ejector Pump Replacement Cost FAQ",
         cta_heading="Get a Price on a New Ejector Pump"),
    page("backwater-valve-installation-cost", "sewer-backup-basement",
         title="Backwater Valve Installation Cost &amp; Village Rebates",
         meta="Backwater valve installation cost for Oak Park &amp; west suburb homes: price factors, overhead sewer comparison and village cost-share. Call {{PHONE}}.",
         h1="Backwater Valve Installation Cost: Prices, Rebates and Options",
         lede="What a backwater (backflow) valve costs to install in an older basement, how it compares with an overhead sewer, and how village programs cut the price.",
         hero_img=("basement-flooding-sewer-backup-oak-park", "Basement sewer backup in an Oak Park, IL home that a backwater valve can prevent",
                   "Water pooled around a basement floor drain after a heavy storm in an older home"),
         service_schema={"name": "Backwater Valve Installation", "type": "Backwater valve / backflow valve installation"},
         published="2026-12-14",
         body=BACKWATER_COST, faqs=BACKWATER_COST_FAQS, faq_heading="Backwater Valve Cost FAQ",
         cta_heading="Find Out What a Backwater Valve Costs for Your Home"),
    page("sewer-cleanout-installation-cost", "sewer-line-repair",
         title="Sewer Cleanout Installation Cost in the West Suburbs",
         meta="Sewer cleanout installation cost in Oak Park &amp; the west suburbs: inside vs. outside, one-way vs. two-way, and when it's worth it. Call {{PHONE}}.",
         h1="Sewer Cleanout Installation Cost: What to Expect",
         lede="What it costs to add a sewer cleanout to an older home, inside or out, and why it can make every future service call cheaper.",
         hero_img=("sewer-rodding-machine-basement-forest-park", "Sewer cleanout access in a Forest Park, IL basement",
                   "Sewer rodding cable machine set up next to a basement floor cleanout in an older home"),
         service_schema={"name": "Sewer Cleanout Installation", "type": "Sewer cleanout installation"},
         published="2026-12-14",
         body=CLEANOUT_COST, faqs=CLEANOUT_COST_FAQS, faq_heading="Sewer Cleanout Cost FAQ",
         cta_heading="Get a Cleanout Quote"),
    page("choose-sewer-company-oak-park", "sewer-line-repair",
         title="How to Choose a Sewer Company in Oak Park, IL",
         meta="How to choose a sewer company in Oak Park, IL: license and insurance checks, questions to ask, red flags and companies that serve Oak Park. {{PHONE}}.",
         h1="How to Choose a Sewer Company in Oak Park",
         lede="A checklist for comparing sewer companies, the questions to ask, red flags, and established companies that serve Oak Park.",
         hero_img=("sewer-repair-oak-park-il", "Sewer contractor at an older home in Oak Park, IL",
                   "Sewer contractor's truck and crew in front of an older Oak Park home"),
         published="2026-12-15",
         body=CHOOSE, faqs=CHOOSE_FAQS, faq_heading="Choosing a Sewer Company FAQ",
         cta_heading="Want Us to Match You With a Local Pro?"),
    page("does-the-village-pay-for-sewer-line-repair", "sewer-line-repair",
         title="Does the Village Pay for Sewer Line Repair?",
         meta="Does the village pay for sewer line repair in Oak Park, Berwyn &amp; nearby towns? Who owns the line, what each village covers. Call {{PHONE}}.",
         h1="Does the Village Pay for Sewer Line Repair?",
         lede="Who owns the sewer line under your yard and street, when the village pays, and the programs that help in each town.",
         hero_img=("sewer-line-repair-excavation-berwyn", "Sewer lateral excavation between the sidewalk and street in Berwyn, IL",
                   "Excavation in a parkway between the sidewalk and street, with a crew repairing an old sewer lateral"),
         published="2026-12-15",
         body=VILLAGE_PAYS, faqs=VILLAGE_PAYS_FAQS, faq_heading="Village and Sewer Line FAQ",
         cta_heading="Find Out Where the Problem Is"),
    page("does-insurance-cover-sewer-line-repair", "sewer-backup-basement",
         title="Does Insurance Cover Sewer Line Repair?",
         meta="Does homeowners insurance cover sewer line repair or a basement sewer backup? Service line vs. backup coverage, and how to file a claim. {{PHONE}}.",
         h1="Does Homeowners Insurance Cover Sewer Line Repair?",
         lede="What a standard policy covers, what service line and sewer backup endorsements add, and how to document a claim.",
         hero_img=("sewer-backup-basement-floor-drain-berwyn", "Basement floor drain sewer backup in a Berwyn, IL home",
                   "Close-up of a basement floor drain in an older brick bungalow, with a wet concrete floor around it"),
         published="2026-12-15",
         body=INSURANCE, faqs=INSURANCE_FAQS, faq_heading="Sewer Insurance FAQ",
         cta_heading="Get the Camera Video Your Insurer Will Ask For"),
]
