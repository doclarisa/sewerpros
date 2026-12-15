import config as C

_SVC = {s["slug"]: s for s in C.SERVICES}


def page(slug, **kw):
    s = _SVC[slug]
    d = {
        "path": f"/{slug}/",
        "kind": "service",
        "service_ref": s,
        "problem": s["problem"],
        "crumbs": [("Services", "/#services"), (s["name"], f"/{slug}/")],
    }
    d.update(kw)
    return d


# ===========================================================================
# 1. SEWER LINE REPAIR
# ===========================================================================
REPAIR_BODY = """
<p>Sewer line repair fixes the buried pipe that carries everything from your house to the village sewer main. It covers a spot repair of one bad section, a full sewer line replacement, or trenchless lining. In Oak Park, Berwyn, Forest Park and River Forest, that pipe is often a clay tile line about as old as the house, and the usual failures are roots, separated joints, sags and collapsed sections. The right repair depends on what a camera inspection shows, so that's where every job should start.</p>

<h2>Signs You Need Sewer Line Repair</h2>
<p>Most sewer lines give warnings before they fail completely. Call for an inspection if you notice:</p>
<ul>
<li><strong>Backups in the lowest drain:</strong> water or sewage coming up through the basement floor drain, laundry tub or basement toilet.</li>
<li><strong>Several slow drains at once.</strong> One slow sink is usually a local clog. Everything slow together points to the main line.</li>
<li><strong>Gurgling</strong> in a toilet or floor drain when the washing machine drains or someone showers upstairs.</li>
<li><strong>Repeat rodding.</strong> If the line needs rodding every year, or more often, something in the pipe is catching debris.</li>
<li><strong>Sewer odor</strong> in the basement or yard, or a soggy, sunken strip of lawn or parkway along the sewer route.</li>
<li><strong>Sinkholes or settling</strong> over the line, or cracks in the basement floor near where the pipe leaves the house.</li>
</ul>

{{IMG:sewer-line-repair-excavation-berwyn|Sewer line repair excavation exposing old clay tile pipe in Berwyn, IL|Open trench in a front yard showing an old clay tile sewer pipe next to new PVC pipe}}

<h2>What Causes Sewer Lines to Fail in Older West Suburb Homes</h2>
<p>Age alone isn't the problem. Clay pipe can last a very long time. The trouble is what happens at the joints and in the ground around the pipe over 80 to 120 years.</p>
<h3>Root intrusion</h3>
<p>Tree roots grow toward the moisture leaking from small gaps in clay joints. Once inside, they spread into a mat that catches paper and grease. The parkway trees that make these towns attractive are often the main source.</p>
<h3>Offset and separated joints</h3>
<p>As soil settles, freezes and thaws, sections of clay pipe shift out of line. The lip of an offset joint catches debris and lets roots and soil in.</p>
<h3>Sags (bellies)</h3>
<p>A low spot in the line holds standing water and solids. Rodding clears it temporarily, but the belly fills up again.</p>
<h3>Cracks, breaks and collapse</h3>
<p>Heavy roots, settling, nearby construction or a vehicle crossing a shallow line can crack or crush the pipe. A collapsed section stops flow completely and usually has to be dug up and replaced.</p>
<h3>Deteriorated cast iron</h3>
<p>Inside the house and just past the foundation, old cast iron can rust through along the bottom or build up heavy scale. That can look like a main line problem from inside the house.</p>

<h2>Sewer Line Repair Options</h2>
<p>There are four basic choices. A good contractor will explain which ones fit your pipe and why, and show you the camera footage.</p>
<h3>1. Spot (point) repair</h3>
<p>If the line is mostly sound but has one broken section, such as a root-damaged joint under the parkway, the contractor excavates just that spot and replaces a few feet of pipe. It costs less up front, but the rest of an old line can still fail later.</p>
<h3>2. Full sewer line replacement (open cut)</h3>
<p>The traditional method: dig a trench along the line, remove the old pipe, and lay new pipe at the correct slope from the house to the main. It fixes sags and offsets for good. On the other hand, it disturbs the lawn, landscaping, walk or parkway, and may require a street opening.</p>
<h3>3. Trenchless sewer repair</h3>
<p>Lining (a resin-soaked liner cured inside the old pipe) or pipe bursting (pulling new pipe through as the old one is broken outward) replaces or renews the pipe through one or two small access pits. It's a strong option under mature trees, driveways and patios. See <a href="/trenchless-sewer-repair/">trenchless sewer repair</a> for details and limits.</p>
<h3>4. Rodding and maintenance</h3>
<p>If the pipe is structurally OK and roots are light, scheduled <a href="/sewer-rodding/">sewer rodding</a> may be the most economical choice for now. The camera tells you whether that's realistic.</p>

<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Option</th><th>Best for</th><th>Disruption</th><th>Fixes sags?</th></tr></thead>
<tbody>
<tr><td>Spot repair</td><td>One bad section in an otherwise sound line</td><td>One small excavation</td><td>Only at that spot</td></tr>
<tr><td>Full replacement (dig)</td><td>Collapsed, badly sagging or failing lines</td><td>Trench along the route</td><td>Yes</td></tr>
<tr><td>Lining (CIPP)</td><td>Cracked or root-damaged pipe that still holds its shape</td><td>Minimal; access points only</td><td>No</td></tr>
<tr><td>Pipe bursting</td><td>Full replacement where digging is a problem</td><td>Two pits</td><td>Partly</td></tr>
<tr><td>Rodding only</td><td>Light roots, structurally sound pipe</td><td>None</td><td>No</td></tr>
</tbody></table></div>

<h2>Sewer Line Replacement: What to Expect</h2>
<ol class="steps">
<li><strong>Camera inspection and locate.</strong> The contractor records the line, measures where the problems are, and marks the route and depth with a locator.</li>
<li><strong>Quote and permit.</strong> You get a written price. The plumber pulls a village plumbing permit, plus a right-of-way permit if the dig reaches the parkway or street. Permits often take a few days to a couple of weeks, depending on the village.</li>
<li><strong>Utility marking.</strong> Before digging, JULIE (Illinois 811) marks the buried gas, electric and communication lines. This is required by law and is free.</li>
<li><strong>Excavation and pipe work.</strong> Old pipe comes out and new pipe goes in at the correct slope, with a <a href="/guides/sewer-cleanout-installation-cost/">cleanout</a> so future maintenance is easier. New sewer lines are usually PVC or cast iron, laid to the Illinois Plumbing Code. Your contractor will use whatever your village approves.</li>
<li><strong>Inspection.</strong> Many villages require the work to be inspected before the trench is backfilled.</li>
<li><strong>Backfill and restoration.</strong> The trench is filled and compacted. Ask in advance who restores the lawn, walk, parkway and any street patch, and when.</li>
</ol>

<h2>Repairs Under the Parkway and Street</h2>
<p>In most of these towns, the homeowner owns the lateral all the way to the main, and the main is often under the street. Repairs there take extra permits, traffic control and street restoration, which adds cost and time. River Forest helps pay for structural repairs under the street through its Sewer Lateral Repair Reimbursement Program. Parkway trees belong to the village, and villages protect them during digging: Oak Park requires tree protection during construction, and River Forest coordinates parkway work through Public Works. Trenchless methods are often chosen to avoid both problems.</p>

<h2>What Does Sewer Line Repair Cost?</h2>
<p>A spot repair, a full replacement and a liner can differ by thousands of dollars on the same house. The main factors are the length and depth of the line, whether the street or parkway is involved, the repair method, access to the cleanout, and village permit and restoration fees. We cover typical local ranges in our <a href="/guides/sewer-line-replacement-cost/">sewer line replacement cost guide</a>, and the fair way to get a real price is a camera inspection and a written quote.</p>

<h2>How to Choose a Sewer Repair Contractor</h2>
<p>For a full checklist, questions to ask and a list of companies, see <a href="/guides/choose-sewer-company-oak-park/">how to choose a sewer company in Oak Park</a>.</p>
<ul>
<li>Ask for a copy of the camera video and a marked-up explanation of what it shows.</li>
<li>Get the scope in writing: method, length, pipe material, permit, restoration and warranty.</li>
<li>Confirm license and insurance. Sewer work in Illinois must be done by a plumber licensed by the Illinois Department of Public Health. Plumbing contractors must also register with the state every year. Some villages, like Berwyn and River Forest, add their own contractor registration.</li>
<li>Ask who pulls the permit. It should be the contractor, not you.</li>
<li>If you're told you need a full replacement, ask whether a spot repair or lining was considered and why it was ruled out.</li>
</ul>
"""

REPAIR_FAQS = [
    ("How do I know if I need sewer line repair or just rodding?",
     "<p>If rodding clears the line and a camera shows a structurally sound pipe with light roots, maintenance rodding may be enough. If the camera shows broken pipe, collapse, a deep sag or heavy roots at failed joints, rodding only buys time and a repair is the better investment.</p>"),
    ("Does homeowners insurance cover sewer line repair?",
     "<p>Standard policies usually don't cover the pipe itself, because it's considered wear and tear, or damage from roots. Some insurers offer a service line endorsement that does. Sewer backup endorsements cover damage inside your home, not the pipe repair. Ask your agent which you have. See <a href=\"/guides/does-insurance-cover-sewer-line-repair/\">does insurance cover sewer line repair?</a></p>"),
    ("Who is responsible for the sewer line: me or the village?",
     "<p>In these towns, the homeowner generally owns and maintains the sewer lateral all the way to the village main, which is often under the middle of the street. The village maintains the main itself. River Forest helps pay for some repairs under the street (see the <a href=\"/river-forest-il/\">River Forest page</a>). A camera inspection with a locator shows whether the problem is in your lateral or the main. See <a href=\"/guides/does-the-village-pay-for-sewer-line-repair/\">does the village pay for sewer line repair?</a></p>"),
    ("How long does sewer line replacement take?",
     "<p>A typical residential replacement is often finished in one to three days of work once the permit is issued. Street openings, deep lines, and waiting for a village inspection can add days. Spot repairs are often one day.</p>"),
    ("Can a sewer line be repaired without digging up my yard?",
     "<p>Often, yes. Trenchless lining or pipe bursting can renew the line through small access points. It isn't right for every pipe, since collapsed sections and deep sags usually need excavation. The camera inspection decides it.</p>"),
    ("Will my water be shut off during the repair?",
     "<p>Your water supply stays on, but you can't use drains while the sewer is disconnected, usually for part of a day or more. The contractor should tell you when you can and can't use water.</p>"),
    ("Do I need a permit for sewer line repair?",
     "<p>Yes, in most cases. Sewer repair and replacement usually require a village permit, and work in the parkway or street usually needs a right-of-way permit too. Your contractor should pull it. Rules vary by village. See the <a href=\"/oak-park-il/\">Oak Park</a>, <a href=\"/berwyn-il/\">Berwyn</a>, <a href=\"/forest-park-il/\">Forest Park</a> and <a href=\"/river-forest-il/\">River Forest</a> pages.</p>"),
]

# ===========================================================================
# 2. SEWER RODDING
# ===========================================================================
RODDING_BODY = """
<p>Sewer rodding clears a clogged main sewer line by feeding a cable machine with a rotating cutting head through the pipe to cut out roots, grease and debris. In the Chicago area, "rodding" is what most people call it, while elsewhere it's "snaking" or "augering." Drain rodding covers the smaller lines inside the house. If your basement floor drain is backing up or every drain in the house is slow, main line sewer rodding is usually the fastest way to get water moving again, often the same day.</p>

<h2>Signs You Need Sewer Rodding</h2>
<ul>
<li>Water backing up through the basement floor drain, especially when the washer drains</li>
<li>Toilets, tubs and sinks draining slowly all at the same time</li>
<li>Gurgling from the floor drain or a toilet when other fixtures run</li>
<li>A sewer smell in the basement</li>
<li>The line backed up around the same time last year, a classic sign of roots</li>
</ul>
<p>If it's only one sink or tub, the clog is probably in that branch, and a smaller drain rodding job will do.</p>

{{IMG:sewer-rodding-machine-basement-forest-park|Sewer rodding machine clearing a main line from a basement cleanout in Forest Park, IL|Sewer rodding cable machine set up next to a basement floor cleanout in an older home}}

<h2>Sewer Rodding Near Me: What Happens During a Visit</h2>
<ol class="steps">
<li><strong>Find the access point.</strong> In many local homes, the main cleanout is in the basement near the front foundation wall, or it's a cap in the floor drain. If there's no usable cleanout, the tech may pull a toilet or go through a roof vent.</li>
<li><strong>Choose the right cutter.</strong> Root saws and cutting blades are sized to the pipe, usually a 4-inch or 6-inch line, to cut roots back to the pipe wall.</li>
<li><strong>Rod to the main.</strong> The cable runs out through the lateral, under the parkway, toward the village main, cutting as it goes.</li>
<li><strong>Test the flow.</strong> Water is run to confirm the line drains freely.</li>
<li><strong>Camera recommended.</strong> If this is a repeat clog, or roots came back on the cutter, a <a href="/sewer-camera-inspection/">sewer camera inspection</a> right after rodding shows why.</li>
</ol>

<h2>Main Line Rodding vs. Drain Rodding</h2>
<p><strong>Main line sewer rodding</strong> clears the large pipe that leaves the house and runs to the street. It's the job for basement backups and whole-house slow drains, and it uses a heavier machine.</p>
<p><strong>Drain rodding</strong> clears smaller interior lines such as a kitchen sink, tub or laundry standpipe. It's usually quicker and cheaper, and it uses a smaller cable.</p>
<p>A contractor can usually tell which one you need from a few questions over the phone: which drains are slow, and whether water is coming up in the basement.</p>

<h2>Rodding vs. Hydro Jetting</h2>
<p>Rodding cuts a path through the clog and is the standard first step for root blockages. Hydro jetting uses high-pressure water to scour the whole inside of the pipe, removing grease, sludge and fine roots more completely. Jetting can work well after rodding on lines with heavy grease or scale. It isn't always recommended for fragile clay pipe with badly broken sections, which is one more reason to put a camera in first on an old line.</p>

<h2>Why Roots Keep Coming Back</h2>
<p>Rodding cuts roots off at the pipe wall, but it doesn't seal the joint they came through. The root keeps growing, and within months to a couple of years the clog can return. That's why many homeowners in Oak Park and River Forest, where parkway trees are big and old, end up on a yearly rodding schedule. Some contractors offer a foaming root treatment after rodding to slow regrowth. Ask whether it's allowed in your village and safe for your pipe. The permanent fix is sealing or replacing the damaged section. See <a href="/guides/tree-roots-in-sewer-line/">tree roots in sewer lines</a>.</p>

<h2>How Often Should You Rod Your Sewer?</h2>
<p>If you've had a root backup before, rodding every 12 to 18 months, before the line fully blocks, is a common maintenance approach. It costs less than an emergency call and saves the cleanup. If you're rodding more than once a year, it's usually time to compare that ongoing cost with a <a href="/sewer-line-repair/">sewer line repair</a> or <a href="/trenchless-sewer-repair/">trenchless lining</a>.</p>

<h2>What Does Sewer Rodding Cost?</h2>
<p>Price depends on access (a clean cleanout vs. pulling a toilet), length of the line, how heavy the roots are, and whether it's an after-hours emergency. See our <a href="/guides/sewer-rodding-cost/">sewer rodding cost guide</a> for typical local ranges, and ask for the price before work starts.</p>

<h2>Before the Rodding Tech Arrives</h2>
<p>A few minutes of prep makes the visit faster and the cleanup easier:</p>
<ul>
<li><strong>Stop all water use</strong>, including the washing machine, dishwasher and showers, so the backup doesn't get worse.</li>
<li><strong>Clear a path</strong> to the basement and the area around the floor drain or cleanout. Move boxes, rugs and laundry out of the way.</li>
<li><strong>Find the cleanout</strong> if you can. It's usually a capped pipe or plug near the front basement wall or inside the floor drain. Don't open it if the line is backed up, since sewage can rush out.</li>
<li><strong>Note the timeline:</strong> when it started, which drains are affected, whether it's raining, and when the line was last rodded. That helps the tech decide where to start.</li>
<li><strong>Ask about the camera up front</strong> if this has happened before. Running it on the same visit saves a second trip.</li>
</ul>

<h2>Help Prevent the Next Clog</h2>
<ul>
<li>Don't flush wipes, even ones labeled "flushable." They don't break down like toilet paper and they snag on roots.</li>
<li>Keep grease and oil out of the kitchen sink. Let it cool and put it in the trash.</li>
<li>Keep a screen on the basement floor drain and laundry tub to catch lint.</li>
<li>Know where your cleanout is and keep it accessible, so a contractor can get to it quickly. No cleanout? See <a href="/guides/sewer-cleanout-installation-cost/">sewer cleanout installation cost</a>.</li>
</ul>
"""

RODDING_FAQS = [
    ("What is sewer rodding?",
     "<p>Sewer rodding is clearing a sewer or drain line with a cable machine that spins a cutting head through the pipe. It cuts through roots, grease and debris so water can flow again. It's the Chicago-area term for what's called snaking or augering elsewhere.</p>"),
    ("How long does sewer rodding take?",
     "<p>A typical main line rodding takes about one to two hours, including setup and testing. Heavy roots, no accessible cleanout, or a long line can add time.</p>"),
    ("Will rodding damage my old clay pipe?",
     "<p>Rodding done by an experienced tech with the right size cutter is routine on clay lines. If the pipe is already broken or collapsed, the cable can catch at the break, and that's a sign the line needs repair, not more rodding. A camera inspection shows the condition first.</p>"),
    ("How do I know if tree roots are in my sewer line?",
     "<p>Roots on the rodding cutter are the clearest sign. Recurring backups around the same time each year and slow drains house-wide are others. A camera inspection confirms where the roots are getting in and how much damage they've done.</p>"),
    ("Can I rod my own sewer line?",
     "<p>You can rent a machine, but main line rodding is physical and can be risky: cables can kink, snap or get stuck, and you can't see what you're cutting. For a backup with sewage present, a professional with the right equipment and a camera is the safer call.</p>"),
    ("Is sewer rodding covered by insurance?",
     "<p>Routine rodding is usually treated as maintenance and isn't covered. Damage from a sewer backup inside your home may be covered if you have a sewer/water backup endorsement. Check your policy.</p>"),
    ("Do I need a permit for sewer rodding?",
     "<p>Generally no. Rodding and camera inspections are maintenance and usually don't require a village permit. Repairs and replacements do. Rules vary by village. See the <a href=\"/oak-park-il/\">Oak Park</a>, <a href=\"/berwyn-il/\">Berwyn</a>, <a href=\"/forest-park-il/\">Forest Park</a> and <a href=\"/river-forest-il/\">River Forest</a> pages.</p>"),
]

# ===========================================================================
# 3. SEWER CAMERA INSPECTION
# ===========================================================================
CAMERA_BODY = """
<p>A sewer camera inspection (also called a sewer scope inspection) puts a waterproof camera on a flexible cable into your main sewer line and records video all the way to the village main. You see exactly what's inside: roots, cracks, sags, offset joints or a collapsed section, plus how far from the house each problem is and how deep. In older Oak Park, Berwyn, Forest Park and River Forest homes, it's the single most useful step before paying for any sewer repair, and before buying a house.</p>

<h2>What a Sewer Camera Inspection Shows</h2>
<ul>
<li><strong>Root intrusion</strong>, from fine hair roots at a joint to a full root mass</li>
<li><strong>Offset or separated joints</strong> where clay sections have shifted</li>
<li><strong>Bellies (sags)</strong> holding standing water</li>
<li><strong>Cracks, fractures and broken pipe</strong></li>
<li><strong>Collapsed sections</strong> where the camera can't pass</li>
<li><strong>Scale and corrosion</strong> in cast iron pipe inside the house</li>
<li><strong>Grease buildup</strong>, foreign objects, or a previous repair that's failing</li>
<li><strong>Pipe material changes</strong>, for example cast iron to clay at the foundation wall, or an earlier PVC repair</li>
</ul>
<p>Most camera systems include a locating transmitter (sonde) in the camera head. Above ground, the tech uses a receiver to mark exactly where a problem is and how deep, so a repair can be planned precisely.</p>

{{IMG:sewer-scope-inspection-monitor-river-forest|Sewer scope inspection monitor showing tree roots in a clay pipe joint in River Forest, IL|Close-up of a sewer camera monitor screen showing roots growing through a clay pipe joint}}

<h2>Buying an Older Home? Get the Sewer Scoped Before Closing</h2>
<p>If you're buying a house built before about 1960, get a sewer scope inspection before your inspection contingency expires. A standard home inspection usually doesn't include the buried sewer line, and the inspector can't see it. Many of the most charming homes in these towns sit on 80- to 120-year-old clay laterals running under big parkway trees.</p>
<h3>Why it's worth it</h3>
<p>A scope costs a small fraction of what a sewer replacement can, and it's one of the few big-ticket defects you can find before you own it. If the line is in good shape, you have peace of mind. If it isn't, you have video evidence to use in negotiation.</p>
<h3>When to schedule it</h3>
<p>Book it as soon as your offer is accepted. In most Chicago-area home sales, the contract gives the buyer about 5 business days for inspections, so the sewer scope needs to happen right away. Ask the seller's agent to make sure the basement cleanout is accessible.</p>
<h3>What to ask for</h3>
<ul>
<li>A copy of the full video, not just a summary</li>
<li>Distances from the cleanout to each defect, and the depth</li>
<li>A note on whether the camera reached the main, and if not, why</li>
<li>Repair options and a written estimate if anything is found</li>
</ul>
<h3>Using the results</h3>
<p>A documented defect gives you something concrete to talk about: a repair before closing, a price reduction, or a closing credit. Your attorney and agent will advise on the right approach for your contract.</p>

<h2>Other Times a Sewer Camera Inspection Makes Sense</h2>
<ul>
<li><strong>After rodding a backup</strong>, to find out why it backed up</li>
<li><strong>When backups keep coming back</strong> even after <a href="/sewer-rodding/">sewer rodding</a></li>
<li><strong>Before agreeing to a big repair</strong>, so you can see the problem yourself or get a second opinion</li>
<li><strong>Before an <a href="/overhead-sewer/">overhead sewer</a> conversion or <a href="/trenchless-sewer-repair/">trenchless lining</a></strong>, to confirm the outside line is sound or a good lining candidate</li>
<li><strong>Before finishing a basement</strong>, so you don't put new drywall and flooring over a problem</li>
<li><strong>After major work nearby</strong>, such as street or water main projects, or tree removal</li>
</ul>

<h2>Sewer Camera Inspection Near Me: How It Works</h2>
<p>Searching for a sewer camera inspection near me in Oak Park, Berwyn, Forest Park or River Forest? A licensed local contractor can usually scope your line the same day or the next. Here's what happens on the visit.</p>
<ol class="steps">
<li><strong>Access.</strong> The tech enters through a cleanout, usually in the basement. If the line is backed up, it's rodded first so the camera can see.</li>
<li><strong>Record.</strong> The camera is pushed slowly to the main while the tech records video and notes distances.</li>
<li><strong>Locate.</strong> Any problem spots are located from above ground and marked.</li>
<li><strong>Review.</strong> The tech walks you through the video and explains what it shows in plain terms.</li>
<li><strong>Quote.</strong> If repairs are needed, you get written options. The quote is free.</li>
</ol>

<h2>Reading the Video: Common Findings</h2>
<p><strong>Light roots at one or two joints:</strong> often manageable with periodic rodding, for now.<br>
<strong>Heavy roots, cracked or offset joints:</strong> candidates for lining or spot repair.<br>
<strong>Sag holding water:</strong> lining won't fix the slope. Excavation is usually needed at the sag.<br>
<strong>Collapse or missing pipe:</strong> needs excavation and replacement of that section.<br>
<strong>Heavily scaled cast iron inside the house:</strong> descaling or replacement under the floor.</p>
<h2>Getting a Second Opinion With Your Camera Video</h2>
<p>If you've been told you need a full sewer replacement, the video is your best protection. Ask for the complete recording, not a few screenshots, with distances noted on screen. A second contractor can review the same footage and tell you whether they see the same problems, and whether a spot repair or liner might work instead of a full dig. Watch the video yourself, too. Roots, cracks, offset joints and standing water are easy to recognize once someone points them out. A contractor who won't share the footage, or who rushes you to sign the same day for a non-emergency repair, is a reason to slow down. Unless water is actively backing up, there's almost always time to get a second look.</p>
"""

CAMERA_FAQS = [
    ("How much does a sewer camera inspection cost?",
     "<p>A sewer camera inspection usually costs about $250 to $500 when it's booked on its own, and less when it's added to a rodding visit. The price depends on access and whether the line must be rodded first. The quote is free. Call {{CALL}} and you'll get the price before anyone comes out.</p>"),
    ("Does a regular home inspection include the sewer line?",
     "<p>Usually not. Most standard home inspections look at visible plumbing only. A sewer scope is a separate inspection you have to request, and it's strongly recommended for older homes.</p>"),
    ("How long does a sewer scope inspection take?",
     "<p>Typically about 30 minutes to an hour on site, longer if the line needs to be cleared first. You can usually watch and get the video the same day.</p>"),
    ("Can the camera tell me who is responsible for the problem?",
     "<p>The camera and locator show where the problem is: in your lateral, at the connection, or in the public main. In these towns, the homeowner generally owns the lateral all the way to the village main, which is often under the middle of the street, and the village maintains the main. That documentation is what you'd bring to the village.</p>"),
    ("Should I get a sewer scope on a newer house?",
     "<p>It's most important on older homes with clay or cast iron, but newer homes can have construction debris, bellies or root problems too. If the house is surrounded by large trees or has a history of backups, it's worth it.</p>"),
    ("What if the camera can't get through?",
     "<p>That usually means a blockage or collapse. The line may need rodding first, or the camera may have found the failure point. The tech will locate where it stopped so the next step can be planned.</p>"),
    ("Can I get a copy of the sewer camera video?",
     "<p>You should. Ask for the full recording with distances on screen. It's useful for comparing quotes, for a home purchase negotiation, and for future maintenance.</p>"),
    ("Do I need a permit for a camera inspection?",
     "<p>No. Camera inspections don't require a permit in the towns we serve. Only repairs and replacements do.</p>"),
]

# ===========================================================================
# 4. OVERHEAD SEWER
# ===========================================================================
OVERHEAD_BODY = """
<p>An overhead sewer system is a flood control system that stops sewage from the village sewer from backing up into your basement. Instead of draining by gravity through a floor-level pipe, everything in the basement drains into a sealed ejector pit. A pump lifts the wastewater up to a new sewer line that leaves the house above the level where the street sewer can rise. In towns with older combined sewers, an overhead sewer conversion is one of the most reliable ways to stop storm-related basement backups for good.</p>

<h2>How an Overhead Sewer System Works</h2>
<p>In a typical older home, the main sewer leaves through the basement floor or low on the foundation wall, and the basement floor drain connects directly to it. When heavy rain fills the street sewer, water rises back up the lateral and comes out of the lowest opening, which is usually the floor drain.</p>
<p>An overhead sewer changes that:</p>
<ol class="steps">
<li><strong>The main line is raised.</strong> The house's sewer pipe is re-routed to leave the house higher up the basement wall.</li>
<li><strong>Upstairs fixtures drain by gravity</strong> into that raised line, as they always have.</li>
<li><strong>Basement fixtures drain into an ejector pit</strong>: the floor drain, laundry, basement toilet or shower.</li>
<li><strong>An ejector pump</strong> pushes that water up and into the overhead line.</li>
<li><strong>The old low connection is sealed off</strong>, so there's no low opening for street sewage to come through.</li>
</ol>
<p>Even if the street sewer surcharges, it can't reach the overhead line, so it has no way into the basement.</p>

{{IMG:overhead-sewer-ejector-pit-oak-park|Overhead sewer ejector pit and pump installed in an Oak Park, IL basement|Basement corner with a sealed ejector pit, pump discharge pipe and new overhead sewer line along the ceiling}}

<h2>The Ejector Pit and Pump</h2>
<p>The ejector pit is a sealed basin set into the basement floor. It needs a pump rated for sewage, not a sump pump, because it handles solids. A good installation includes:</p>
<ul>
<li>A sealed, vented lid, so no sewer gas gets out</li>
<li>A check valve on the discharge line</li>
<li>A high-water alarm</li>
<li>A dedicated electrical circuit</li>
</ul>
<p>Ejector pumps usually last about 7 to 10 years. When yours wears out, see <a href="/guides/ejector-pump-replacement-cost/">ejector pump replacement cost</a> for what a new pump, alarm or backup costs.</p>
<p><strong>About power outages:</strong> if the power goes out, the ejector pump stops. Upstairs fixtures still drain, but don't use basement fixtures until power is back. Street sewage still can't get in. Ask the contractor about a battery or water-powered backup pump, so the system keeps working during a power outage.</p>

<h2>Modified Overhead Sewer</h2>
<p>Some houses can't easily raise the main line, for example when the sewer leaves through a tight crawlspace or under a finished wall. A <strong>modified overhead sewer</strong> keeps the existing low exit pipe but still removes every gravity opening in the basement floor. Basement fixtures drain to the ejector pit, the pump lifts the water above the flood level, and the discharge drops back down into the existing line through a loop that sits higher than the street sewer can rise. Protection is close to a full overhead sewer, often with less excavation outside. Berwyn's flood mitigation program lists modified overhead sewers as eligible work, so ask your contractor whether it suits your house.</p>

<h2>What an Overhead Sewer Conversion Involves</h2>
<p>An overhead sewer conversion is a real construction project. Most take 2 to 5 days, plus inspection scheduling, and they require a permit and inspection. A typical job:</p>
<ul>
<li>Camera inspection of the existing line to the main</li>
<li>Permit application to the village</li>
<li>Saw-cutting and breaking the basement floor to re-pipe basement drains to the pit</li>
<li>Installing the ejector pit and pump, plus electrical work</li>
<li>Running the new overhead line and connecting it to the existing lateral at the foundation, sometimes with a new section outside</li>
<li>Capping the old floor drain and low connection</li>
<li>Inspection, then patching the concrete floor</li>
</ul>
<p>Plan for basement disruption: furniture moved, dust, and a few days of limited basement plumbing.</p>

<h2>Overhead Sewer vs. Backflow Valve vs. Standpipe</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th></th><th>Overhead sewer</th><th>Backflow (check) valve</th><th>Standpipe / drain plug</th></tr></thead>
<tbody>
<tr><td>How it works</td><td>No low opening; basement water is pumped up</td><td>Flap closes when sewer flows backward</td><td>Pipe or plug in the floor drain holds back rising water</td></tr>
<tr><td>Protection level</td><td>Highest</td><td>Good when maintained</td><td>Limited; can fail under pressure</td></tr>
<tr><td>Weak spots</td><td>Needs power for basement fixtures</td><td>Debris can keep it from sealing; needs regular checks</td><td>Water can come up other low fixtures</td></tr>
<tr><td>Cost</td><td>Highest</td><td>Moderate</td><td>Lowest</td></tr>
<tr><td>Rebate eligible?</td><td colspan="3">Oak Park, Berwyn and River Forest programs all cover both overhead sewers and backflow valves</td></tr>
</tbody></table></div>
<p>A backflow valve can be a good middle ground for some houses. Backflow valves are an accepted alternative in Oak Park, Berwyn and River Forest, which all help pay for them. See <a href="/guides/backwater-valve-installation-cost/">backwater valve installation cost</a> for typical prices.</p>

<h2>When Is an Overhead Sewer Worth It?</h2>
<p>It's most worth it if:</p>
<ul>
<li>Your basement has backed up during heavy rain more than once</li>
<li>The basement is finished, or you plan to finish it</li>
<li>You have a basement bathroom, bedroom or laundry you can't afford to lose</li>
<li>Your block has a history of backups during storms (ask the neighbors)</li>
<li>Your village offers a cost-share program that cuts the price significantly</li>
</ul>
<p>It's less likely to be necessary if your backups are caused only by roots or a broken lateral. Those happen in dry weather too, and a <a href="/sewer-line-repair/">sewer line repair</a> fixes them. A camera inspection tells you which problem you have. Many homes have both.</p>

<h2>How to Tell If You Already Have an Overhead Sewer</h2>
<p>Many buyers in Oak Park and Berwyn aren't sure what's in the basement. Signs you already have one:</p>
<ul>
<li>A large pipe, usually 4 inches, runs along the basement wall or ceiling and exits the foundation several feet above the floor</li>
<li>There's a sealed pit with a bolted lid and a vent pipe, not an open sump crock</li>
<li>The floor drain is gone, capped, or drains into that pit</li>
<li>There's a pump alarm or a dedicated outlet near the pit</li>
</ul>
<p>An open floor drain that goes straight down usually means a gravity system with no backup protection. If you're unsure, a <a href="/sewer-camera-inspection/">sewer camera inspection</a> shows exactly how the house is plumbed.</p>

<h2>Maintaining an Overhead Sewer System</h2>
<p>An overhead sewer needs little attention, but the pump is a moving part and it will wear out eventually:</p>
<ul>
<li><strong>Test it a few times a year.</strong> Run water into a basement fixture and listen for the pump to start and stop.</li>
<li><strong>Test the high-water alarm</strong> so you know it works before you need it.</li>
<li><strong>Keep wipes, grease and paper towels out</strong> of basement drains. They are the most common cause of pump clogs.</li>
<li><strong>Watch for warning signs:</strong> the pump running constantly, short cycling, humming without moving water, or sewer odor near the pit.</li>
<li><strong>Plan for pump replacement.</strong> Replacing the pump is a much smaller job than the original conversion, because the pit and piping stay in place.</li>
</ul>

<h2>Village Rebate and Cost-Share Programs</h2>
<p>Several west suburbs have offered programs that pay part of the cost of flood control such as overhead sewers or backflow valves. Programs change, fill up, or pause, so check before you sign a contract, and know that many require approval before work begins.</p>
<ul>
<li><strong><a href="/oak-park-il/">Oak Park</a>:</strong> the Sewer Backup Protection Grant pays 50% of the cost of an overhead sewer or backflow valve, up to $3,500, for owner-occupied homes of 1 to 4 units.</li>
<li><strong><a href="/berwyn-il/">Berwyn</a>:</strong> the Residential Flood Mitigation Shared Cost Program has paid 50%, up to $3,500, for overhead sewers, modified overhead sewers and backflow valves. A Cook County-funded expansion raised the caps for some work and opened it to properties that aren't owner-occupied. Call the Engineering Division at 708-788-2660 ext. 6434 to confirm what's offered now.</li>
<li><strong><a href="/forest-park-il/">Forest Park</a>:</strong> no flood control cost-share program is listed online. Call the village before you start work, in case one is offered.</li>
<li><strong><a href="/river-forest-il/">River Forest</a>:</strong> pays 50% of the cost, up to $4,000. High-risk locations get 80%, up to $6,000, or up to $7,500 where access is limited.</li>
<li><strong><a href="/elmwood-park-il/">Elmwood Park</a>:</strong> the village has helped pay for home flood control systems in the past. Call Village Hall at 708-452-7300 to ask what's offered now before you start work.</li>
</ul>
<p>The contractor you're connected with can usually help with the paperwork and the inspection the program requires.</p>

<h2>What Does an Overhead Sewer Cost?</h2>
<p>Cost depends on the basement layout, how many fixtures need to go to the pit, how much floor has to be opened, whether outside work is needed, and permit fees. See our <a href="/guides/overhead-sewer-cost/">overhead sewer cost guide</a> for the factors and typical ranges.</p>
"""

OVERHEAD_FAQS = [
    ("What is an overhead sewer system?",
     "<p>An overhead sewer is a plumbing setup where the main sewer leaves the house above the basement floor, and basement drains are pumped up to it from a sealed ejector pit. Because there's no low opening, sewage from the street sewer can't back up into the basement.</p>"),
    ("Is an overhead sewer the same as a flood control system?",
     "<p>An overhead sewer is one type of flood control system. Backflow valves and standpipes are others. Overhead sewers generally give the most reliable protection against sewer backups.</p>"),
    ("Does an overhead sewer stop all basement water?",
     "<p>It stops sewage backing up from the sewer. It doesn't stop groundwater seepage through walls or floors, or overland flooding through windows and doors. Those are handled by a sump pump, grading and waterproofing.</p>"),
    ("What happens to my overhead sewer when the power goes out?",
     "<p>The ejector pump stops, so you shouldn't use basement fixtures until power returns. Upstairs fixtures still drain, and street sewage still can't enter. A generator or battery backup can keep the pump running.</p>"),
    ("Do I need a permit for an overhead sewer conversion?",
     "<p>Yes. Each of the four villages requires a plumbing permit and inspection for an overhead sewer conversion, and the rebate programs require the permits and a passed final inspection.</p>"),
    ("Does my village offer an overhead sewer rebate?",
     "<p>Oak Park: 50% up to $3,500. Berwyn: 50% up to $3,500, with higher caps under a Cook County-funded expansion (call 708-788-2660 ext. 6434 to confirm what's open). River Forest: 50% up to $4,000, or 80% up to $6,000 in high-risk spots ($7,500 where access is limited). Forest Park: none listed online. Elmwood Park: has helped in the past, so call 708-452-7300 to ask. Check with your village before signing a contract, since many programs require pre-approval.</p>"),
    ("What is a modified overhead sewer?",
     "<p>A modified overhead sewer keeps the existing low sewer exit but removes all gravity drains from the basement floor. Basement fixtures drain to an ejector pit and are pumped above flood level before dropping into the existing line. It often needs less outside digging than a full conversion.</p>"),
    ("How do I know if my house has an overhead sewer?",
     "<p>Look for a large pipe leaving the foundation several feet above the floor, a sealed ejector pit with a bolted lid and vent, and no open floor drain. An open floor drain that goes straight down usually means a gravity system. A camera inspection confirms it.</p>"),
    ("How long does an overhead sewer installation take?",
     "<p>Most take 2 to 5 days, plus inspection scheduling, depending on the basement layout. You'll have limited basement plumbing during the work.</p>"),
]

# ===========================================================================
# 5. SEWER BACKUP / BASEMENT FLOODING
# ===========================================================================
BACKUP_BODY = """
<p>If your basement is flooding with sewage, stop using water in the house right now and keep everyone out of the water. Basement flooding from a sewer backup is a health and electrical hazard, but you can usually get it under control fast: stop the flow, stay safe, document the damage, and get the line cleared. Here's exactly what to do, then what causes sewer backups in basements and how to keep it from happening again.</p>

<h2>What to Do Right Now</h2>
<ol class="steps">
<li><strong>Stop using water.</strong> No flushing, showers, dishwasher or laundry anywhere in the house. Water from upstairs drains comes out at the lowest point, which is your basement. Ask everyone in the house, and in a two-flat, your neighbors upstairs.</li>
<li><strong>Stay out of the water if it's near outlets, appliances or cords.</strong> If you can't reach the breaker panel safely, call ComEd or the fire department. Don't touch electrical equipment while standing in water.</li>
<li><strong>Keep kids and pets away.</strong> Sewage carries bacteria and viruses. If you must go in, wear rubber boots and gloves, and wash thoroughly after.</li>
<li><strong>If you smell gas,</strong> leave the house and call Nicor Gas or 911 from outside.</li>
<li><strong>Take photos and video</strong> of the water, the source (usually the floor drain) and damaged belongings before you move anything. Your insurer will want them.</li>
<li><strong>Call for help.</strong> Call {{CALL}}. A contractor can rod the line to stop the backup and run a camera to find the cause.</li>
<li><strong>Air it out</strong> if it's safe: open windows and run fans or a dehumidifier once the electrical is safe.</li>
</ol>

<div class="callout"><p><strong>Is it raining hard right now?</strong> If the backup started during a heavy storm and your neighbors have water too, the street sewer may be overloaded. Rodding can't fix that while it's happening. Stop using water and wait for the sewer to recede, and when it's safe, report it to your village's public works department: Oak Park Public Works, 708-358-5700. Forest Park Streets and Public Improvements, 708-615-6266. River Forest Public Works, 708-366-8500 (weekdays 8 am–4:30 pm). Berwyn Public Works, 708-749-4700 (business hours). Prevention, such as an <a href="/overhead-sewer/">overhead sewer</a> or backflow valve, is the long-term answer.</p></div>

<h2>Sewer Backup or Groundwater? How to Tell</h2>
<p>A <strong>sewer backup</strong> usually comes up through the floor drain, basement toilet, shower or laundry tub. It's often dark or gray, smells like sewage, and may contain toilet paper.</p>
<p><strong>Groundwater seepage</strong> usually comes through wall cracks, the floor-wall joint or window wells. It's mostly clear and doesn't smell like sewage. It's a different problem, handled by a sump pump, grading, downspouts and waterproofing.</p>
<p>The difference matters for cleanup, for insurance, and for which fix you need. Some storms cause both.</p>

{{IMG:sewer-backup-basement-floor-drain-berwyn|Sewer backup in a basement floor drain in a Berwyn, IL brick bungalow|Basement floor drain with standing water around it in an older brick bungalow basement}}

<h2>Common Causes of a Sewer Backup in the Basement</h2>
<h3>A blocked sewer lateral</h3>
<p>This is the most common cause in dry weather. Tree roots, grease, wipes and debris build up in the line between your house and the main, and eventually nothing gets through. It often shows up first as gurgling or a slow floor drain, and it's fixed by <a href="/sewer-rodding/">sewer rodding</a>, then a camera.</p>
<h3>Overloaded combined sewers during heavy rain</h3>
<p>These towns are served mainly by combined sewers, where one pipe carries both household wastewater and street runoff. A big storm can fill it faster than it drains, and the water rises up house laterals into basements. This is why whole blocks can flood at once.</p>
<h3>A broken or collapsed sewer line</h3>
<p>A cracked, sagging or collapsed pipe slows flow until it backs up. The camera finds it. The fix is <a href="/sewer-line-repair/">sewer line repair</a> or <a href="/trenchless-sewer-repair/">trenchless lining</a>.</p>
<h3>Ejector or sump pump failure</h3>
<p>If your home already has an ejector pit or sump pump, a failed pump, a stuck float or a power outage can cause water in the basement. Check whether the pump is running and whether its alarm is on. If it needs replacing, see <a href="/guides/ejector-pump-replacement-cost/">ejector pump replacement cost</a>.</p>
<h3>A blockage in the village main</h3>
<p>Less common, but it happens. If a camera shows your line is clear to the main and the main is full, call the village.</p>

<h2>Cleaning Up After a Sewer Backup</h2>
<p>Sewage is "Category 3" (black) water, the most contaminated kind. For anything more than a small amount on bare concrete, professional cleanup is worth it.</p>
<ul>
<li>Throw out porous items that got wet: carpet, pad, upholstered furniture, mattresses, cardboard and paper.</li>
<li>Wet drywall and insulation usually need to be cut out above the water line.</li>
<li>Clean hard surfaces with detergent, then disinfect. Never mix bleach with ammonia-based cleaners.</li>
<li>Dry everything thoroughly and quickly. Mold can start within 24 to 48 hours.</li>
<li>Have the furnace, water heater and electrical checked if water reached them.</li>
</ul>

<h2>Will Insurance Cover a Sewer Backup?</h2>
<p>Only if you have sewer/water backup coverage. Most standard homeowners policies exclude it unless you've added a water backup endorsement, which usually has its own limit. Flood insurance generally covers surface flooding, not sewer backup alone. Call your agent right away, document everything, and keep receipts for cleanup and repairs. More detail: <a href="/guides/does-insurance-cover-sewer-line-repair/">does insurance cover sewer line repair?</a> The contractor's camera report can help show the cause.</p>

<h2>How to Prevent Basement Flooding From the Sewer</h2>
<ul>
<li><strong>Install an overhead sewer</strong>, the most reliable protection against street sewer surcharge. <a href="/overhead-sewer/">How it works</a>.</li>
<li><strong>Install a backflow (check) valve</strong> where allowed by code, and have it checked regularly. See <a href="/guides/backwater-valve-installation-cost/">what a backwater valve costs</a>.</li>
<li><strong>Use a floor-drain standpipe or plug</strong> as a low-cost, partial measure.</li>
<li><strong>Rod on a schedule</strong> if you have roots, before the line fully blocks.</li>
<li><strong>Fix the pipe</strong> if the camera shows breaks, sags or heavy root entry.</li>
<li><strong>Keep wipes, grease and paper towels out of drains.</strong></li>
<li><strong>Manage roof water.</strong> Downspouts that drain into the sewer add to the load in storms. Oak Park and Berwyn both ask homeowners to disconnect downspouts from the sewer, and both flood-control grants require it (or a waiver).</li>
<li><strong>Back up the backup.</strong> A battery backup for sump and ejector pumps covers the storms that knock out power.</li>
</ul>
"""

BACKUP_FAQS = [
    ("What should I do first if sewage is backing up into my basement?",
     "<p>Stop using all water in the house immediately, keep everyone out of the water, make sure it isn't near electrical equipment, and take photos. Then call a sewer contractor to clear the line and find the cause.</p>"),
    ("Why does my basement floor drain back up when it rains?",
     "<p>In areas with combined sewers, heavy rain can fill the sewer main so high that water pushes back up your lateral and out the lowest opening, the floor drain. An overhead sewer or backflow valve prevents this. If it also backs up in dry weather, you likely have a blockage in your own line too.</p>"),
    ("Is sewer backup water dangerous?",
     "<p>Yes. Sewage contains bacteria, viruses and parasites. Avoid skin contact, keep children and pets away, wear boots and gloves, wash well afterward, and discard porous items that got soaked.</p>"),
    ("Does homeowners insurance cover sewer backup in a basement?",
     "<p>Usually only if you have a sewer/water backup endorsement. Standard policies typically exclude it. Check your policy, call your agent promptly, and document all damage before cleanup. See <a href=\"/guides/does-insurance-cover-sewer-line-repair/\">does insurance cover sewer line repair?</a></p>"),
    ("Who is responsible for a sewer backup: me or the village?",
     "<p>If the blockage is in your private lateral, which is common with roots, it's typically the homeowner's responsibility. If the camera shows the blockage or damage is in the village main, report it to the village's public works department. The village is responsible for the main. A camera inspection shows which it is.</p>"),
    ("How can I stop my basement from flooding again?",
     "<p>Find the cause first. Root or pipe problems are fixed with rodding, repair or lining. Storm surcharge is fixed with an overhead sewer or backflow valve. Many older homes need both. Oak Park, Berwyn and River Forest help pay for overhead sewers and backflow valves. See your town page for details.</p>"),
    ("Can I use bleach to clean up after a sewer backup?",
     "<p>You can disinfect hard surfaces with a diluted bleach solution after cleaning them, but never mix bleach with ammonia or other cleaners. For anything beyond a small area of bare concrete, professional cleanup is safer.</p>"),
]

# ===========================================================================
# 6. TRENCHLESS SEWER REPAIR
# ===========================================================================
TRENCHLESS_BODY = """
<p>Trenchless sewer repair renews or replaces your sewer line without digging a trench along its whole length. The two main methods are sewer lining, also called pipe lining or CIPP, and pipe bursting. Both work through one or two small access points. For older homes in Oak Park, River Forest, Berwyn and Forest Park, with long laterals under parkway trees, front walks and driveways, trenchless sewer repair can mean far less disruption than a traditional dig, when the pipe is a good candidate.</p>

<h2>What Is Trenchless Sewer Repair?</h2>
<p>Instead of opening the ground from the house to the street, trenchless methods work inside the existing pipe or along its path. The old clay or cast iron line becomes either a host for a new pipe-within-a-pipe (lining) or a path for a new pipe pulled through as the old one is split apart (bursting). You get a sealed, jointless pipe with far less restoration work.</p>

<h2>Sewer Lining (Cured-in-Place Pipe)</h2>
<p>Sewer lining, often called CIPP (cured-in-place pipe), installs a new pipe inside the old one.</p>
<ol class="steps">
<li><strong>Clean and inspect.</strong> The line is rodded or jetted to remove roots and buildup, then camera-inspected and measured.</li>
<li><strong>Prepare the liner.</strong> A flexible felt or fiberglass tube is soaked with resin, often epoxy, and cut to length.</li>
<li><strong>Install.</strong> The liner is pulled or inverted into the pipe through a cleanout or small access pit.</li>
<li><strong>Cure.</strong> Air pressure holds the liner against the old pipe while the resin hardens, using hot water, steam, UV light or ambient cure depending on the system.</li>
<li><strong>Reopen and verify.</strong> Any branch connections are reopened and a final camera run confirms the result.</li>
</ol>
<p>The result is a smooth, seamless pipe with no joints for roots to get into. Liner makers rate CIPP liners for about 50 years. Ask each contractor for their written warranty on the work.</p>
<h3>Limits of lining</h3>
<ul>
<li>The old pipe must still hold its basic shape. A collapsed section has to be dug up first.</li>
<li>Lining follows the old pipe, so <strong>it doesn't fix sags (bellies)</strong>.</li>
<li>It slightly reduces the inside diameter. That's rarely a problem on residential lines, but it's worth knowing.</li>
<li>Lining a private lateral still needs a village plumbing permit and inspection. Ask your contractor to confirm the village accepts lining for your line before you sign.</li>
</ul>

{{IMG:trenchless-sewer-lining-oak-park|Trenchless sewer lining crew installing a pipe liner at an Oak Park, IL home|Crew feeding a resin-soaked liner into a small access pit beside a front walk, with mature parkway tree nearby}}

<h2>Pipe Bursting</h2>
<p>Pipe bursting replaces the line along the same path. A bursting head is pulled through the old pipe, breaking it outward into the soil while drawing a new HDPE pipe in behind it. It needs a launch pit and a receiving pit, usually one near the house and one near the main.</p>
<ul>
<li><strong>Good for:</strong> badly cracked pipe, upsizing the line, and pipe too damaged to line</li>
<li><strong>Not ideal for:</strong> lines close to other utilities or foundations, or lines with deep sags</li>
</ul>

<h2>Spot (Sectional) Liners</h2>
<p>If the camera finds one or two bad joints in an otherwise good line, a short sectional liner can seal just those spots, often for much less than lining the whole run. It's a common fix for a single root-infested joint under a parkway tree.</p>

<h2>Is Your Sewer Line a Good Candidate for Trenchless Repair?</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th>Usually a good candidate</th><th>Usually needs a dig (at least in part)</th></tr></thead>
<tbody><tr><td>
<ul>
<li>Root intrusion at joints</li>
<li>Cracks and fractures</li>
<li>Minor offset joints</li>
<li>Line runs under trees, driveways, patios or landscaping</li>
<li>Line runs under the parkway or street</li>
</ul></td><td>
<ul>
<li>Collapsed or missing sections</li>
<li>Significant sags holding water</li>
<li>Severely offset joints the liner can't bridge</li>
<li>Wrong slope from the start</li>
<li>Village won't accept lining for that situation</li>
</ul></td></tr></tbody></table></div>
<p>Many jobs are hybrids: dig one spot to fix a collapse or sag, then line the rest.</p>

<h2>Trenchless vs. Traditional Sewer Line Replacement</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th></th><th>Trenchless (lining/bursting)</th><th>Traditional dig</th></tr></thead>
<tbody>
<tr><td>Yard &amp; hardscape</td><td>One or two small pits</td><td>Trench along the whole route</td></tr>
<tr><td>Parkway trees</td><td>Usually avoids root zones</td><td>May require tree protection or approval</td></tr>
<tr><td>Fixes sags</td><td>No (lining) / partly (bursting)</td><td>Yes</td></tr>
<tr><td>Typical time</td><td>Often one day</td><td>One to several days</td></tr>
<tr><td>Restoration</td><td>Minimal</td><td>Lawn, walks, landscaping, possibly street</td></tr>
<tr><td>Up-front price</td><td colspan="2">Depends on the job. Restoration savings often make trenchless competitive. See the <a href="/guides/sewer-line-replacement-cost/">cost guide</a>.</td></tr>
</tbody></table></div>

<h2>Protecting Parkway Trees</h2>
<p>The big elms, oaks and maples along these streets are often village-owned, and they're the reason roots got into your pipe in the first place. Open trenching near them can damage their roots, and villages protect them: Oak Park requires tree protection during construction, and River Forest coordinates parkway work through Public Works. Trenchless repair seals the joints roots were using without cutting through the tree's root zone, which is one of the main reasons homeowners here choose it.</p>

<h2>What to Expect on Lining Day</h2>
<p>Most residential lining jobs follow the same pattern. In the morning the crew sets up near the cleanout or access pit and cleans the line, rodding or jetting out roots and buildup. They camera the pipe again to confirm it's ready and measure the exact length. The liner is wet out with resin, installed, and held against the old pipe while it cures. Depending on the system, that takes from under an hour to several hours. Once it's cured, the crew trims the ends, reopens any connections, and runs a final camera so you can see the finished pipe. You won't be able to use your drains during the work, so plan on being without plumbing for most of the day. Ask the contractor when you can start using water again, and get a copy of the before-and-after video for your records.</p>

<h2>Permits and Inspections</h2>
<p>Trenchless sewer repair is still sewer work, so expect a permit. If an access pit is in the parkway or street, a right-of-way permit is usually needed too. Lining a private lateral still needs a village plumbing permit and inspection, so confirm the village accepts lining for your line before you sign. Your contractor should handle the paperwork and give you the before-and-after camera video.</p>
"""

TRENCHLESS_FAQS = [
    ("How long does trenchless sewer lining last?",
     "<p>Liner makers rate CIPP liners for about 50 years. The warranty on the work comes from the installer, so ask each contractor for it in writing.</p>"),
    ("Is trenchless sewer repair cheaper than digging?",
     "<p>Sometimes. The lining itself isn't always cheaper, but you avoid most of the cost of restoring lawns, walks, driveways and street surfaces. On long or deep lines, or lines under hardscape and trees, trenchless is often the better value.</p>"),
    ("Can tree roots get through a pipe liner?",
     "<p>A properly installed liner has no joints, which is how roots got in before. Roots are cut out before lining, and the sealed liner removes the leaks that attracted them.</p>"),
    ("Can every sewer line be lined?",
     "<p>No. Collapsed pipe, major sags and severely offset joints usually need excavation first. A camera inspection is the only way to know whether your line is a candidate.</p>"),
    ("How long does trenchless sewer repair take?",
     "<p>Many residential lining jobs are completed in a day, plus time for permits. Pipe bursting may take one to two days. You'll have limited drain use during the work.</p>"),
    ("Do I need a permit for sewer lining?",
     "<p>Usually yes. Most villages treat lining as sewer repair, and access pits in the parkway need a right-of-way permit. Your contractor should pull it. Rules vary by village. See the <a href=\"/oak-park-il/\">Oak Park</a>, <a href=\"/berwyn-il/\">Berwyn</a>, <a href=\"/forest-park-il/\">Forest Park</a> and <a href=\"/river-forest-il/\">River Forest</a> pages.</p>"),
    ("Does trenchless repair work on clay sewer pipe?",
     "<p>Yes. Root-damaged clay tile is one of the most common pipes lined, as long as the pipe still holds its shape. See our guide to <a href=\"/guides/clay-sewer-pipe-replacement/\">clay sewer pipe replacement</a>.</p>"),
]


PAGES = [
    page("sewer-line-repair",
         title="Sewer Line Repair &amp; Replacement | Oak Park Area",
         meta="Sewer line repair, replacement and trenchless options for Oak Park, Berwyn, Forest Park &amp; River Forest homes. Free camera quote. Call {{PHONE}}.",
         h1="Sewer Line Repair &amp; Replacement in Oak Park &amp; the West Suburbs",
         lede="Broken, root-filled or sagging sewer line? Get a camera inspection and written repair options from a licensed local contractor. Call {{CALL}}.",
         hero_img=("sewer-line-replacement-oak-park", "Sewer line replacement crew excavating in front of an Oak Park, IL home",
                   "Sewer contractor crew with a small excavator replacing a sewer line in front of an older Oak Park home"),
         body=REPAIR_BODY, faqs=REPAIR_FAQS, faq_heading="Sewer Line Repair FAQ",
         service_schema={"name": "Sewer Line Repair and Replacement", "type": "Sewer line repair"},
         cta_heading="Find Out What's Wrong With Your Sewer Line"),
    page("sewer-rodding",
         title="Sewer Rodding Near Me | Oak Park &amp; West Suburbs",
         meta="Sewer rodding and drain rodding for Oak Park, Berwyn, Forest Park &amp; River Forest. Clear roots and backups, same-day service. Call {{PHONE}}.",
         h1="Sewer Rodding in Oak Park &amp; the West Suburbs",
         lede="Floor drain backing up or every drain slow? A licensed contractor can rod your main line and get water flowing, often the same day. Call {{CALL}}.",
         hero_img=("sewer-rodding-oak-park", "Sewer rodding technician clearing tree roots from a main sewer line in Oak Park, IL",
                   "Technician running a sewer rodding machine in a basement, with root-cutting blade visible"),
         body=RODDING_BODY, faqs=RODDING_FAQS, faq_heading="Sewer Rodding FAQ",
         service_schema={"name": "Sewer Rodding", "type": "Sewer and drain rodding"},
         cta_heading="Backed Up? Get Your Line Rodded Today"),
    page("sewer-camera-inspection",
         title="Sewer Camera Inspection Near Me | Oak Park Area",
         meta="Sewer camera and sewer scope inspections in Oak Park, Berwyn, Forest Park &amp; River Forest. Buying an older home? Scope it first. Call {{PHONE}}.",
         h1="Sewer Camera Inspection in Oak Park &amp; the West Suburbs",
         lede="See what's really inside your sewer line before you pay for a repair, or before you buy an older home. Free quote: {{CALL}}.",
         hero_img=("sewer-camera-inspection-oak-park", "Sewer camera inspection of a clay sewer line at an older Oak Park, IL home",
                   "Technician holding a sewer camera reel and monitor beside a basement cleanout"),
         body=CAMERA_BODY, faqs=CAMERA_FAQS, faq_heading="Sewer Camera Inspection FAQ",
         service_schema={"name": "Sewer Camera Inspection", "type": "Sewer scope inspection"},
         cta_heading="Schedule a Sewer Camera Inspection"),
    page("overhead-sewer",
         title="Overhead Sewer System Installation &amp; Cost | Oak Park Area",
         meta="Overhead sewer conversions and flood control systems for Oak Park, Berwyn, Forest Park &amp; River Forest. Stop basement backups. Call {{PHONE}}.",
         h1="Overhead Sewer Systems in Oak Park &amp; the West Suburbs",
         lede="Tired of the floor drain backing up every big storm? An overhead sewer keeps street sewage out of your basement. Free estimate: {{CALL}}.",
         hero_img=("overhead-sewer-conversion-berwyn", "Overhead sewer conversion in a Berwyn, IL bungalow basement",
                   "Basement of a brick bungalow during an overhead sewer conversion, with floor opened for new drain lines"),
         body=OVERHEAD_BODY, faqs=OVERHEAD_FAQS, faq_heading="Overhead Sewer FAQ",
         service_schema={"name": "Overhead Sewer Installation", "type": "Overhead sewer conversion / flood control system"},
         cta_heading="Protect Your Basement Before the Next Storm"),
    page("sewer-backup-basement",
         title="Basement Flooding &amp; Sewer Backup Help | Oak Park Area",
         meta="Basement flooding from a sewer backup? What to do right now, causes and prevention in Oak Park, Berwyn &amp; nearby. Same-day help: {{PHONE}}.",
         h1="Basement Flooding &amp; Sewer Backup: What to Do Now",
         lede="Stop using water, stay out of the water, and call {{CALL}}. A licensed local contractor can clear the line and find the cause, often the same day.",
         emergency=True,
         hero_img=("basement-flooding-sewer-backup-oak-park", "Basement flooding from a sewer backup in an Oak Park, IL home",
                   "Unfinished basement with shallow water around a floor drain, laundry area in background"),
         body=BACKUP_BODY, faqs=BACKUP_FAQS, faq_heading="Sewer Backup &amp; Basement Flooding FAQ",
         service_schema={"name": "Sewer Backup and Basement Flooding Service", "type": "Emergency sewer backup service"},
         cta_heading="Sewage in the Basement? Call Now",
         cta_text="Stop using water and call. A licensed local contractor can usually rod the line and get a camera on the problem the same day."),
    page("trenchless-sewer-repair",
         title="Trenchless Sewer Repair &amp; Pipe Lining | Oak Park Area",
         meta="Trenchless sewer repair, sewer lining and pipe bursting for Oak Park, Berwyn, Forest Park &amp; River Forest. Save your yard. Call {{PHONE}}.",
         h1="Trenchless Sewer Repair in Oak Park &amp; the West Suburbs",
         lede="Fix a root-damaged or cracked sewer line without trenching your yard, walk or parkway. Find out if your line qualifies: {{CALL}}.",
         hero_img=("trenchless-sewer-repair-river-forest", "Trenchless sewer repair access pit beside a River Forest, IL home",
                   "Small access pit with lining equipment next to a front walk, mature trees and older home behind"),
         body=TRENCHLESS_BODY, faqs=TRENCHLESS_FAQS, faq_heading="Trenchless Sewer Repair FAQ",
         service_schema={"name": "Trenchless Sewer Repair", "type": "Trenchless sewer repair / pipe lining"},
         cta_heading="See If Your Line Qualifies for Trenchless Repair"),
]
