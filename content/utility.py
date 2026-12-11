import config as C

_towns = ", ".join(t["name"] for t in C.TOWNS[:-1]) + " and " + C.TOWNS[-1]["name"]

CONTACT = f"""
<p>The fastest way to reach us is by phone: {{{{CALL}}}}. During business hours ({{{{HOURS}}}}), a real person answers and connects you with a licensed, insured local sewer contractor. Prefer to write? Use the form and we'll call you within 15 minutes during business hours.</p>

<h2>If Sewage Is Backing Up Right Now</h2>
<ol>
<li>Stop using all water in the house.</li>
<li>Keep people and pets out of the water, and stay clear of anything electrical.</li>
<li>Call {{{{CALL}}}} instead of using the form, so we can get someone moving immediately.</li>
</ol>

<h2>What to Have Ready When You Call</h2>
<ul>
<li>Your town and street (no need for exact address until a contractor is assigned)</li>
<li>What you're seeing: backup, slow drains, gurgling, odor, water in the basement</li>
<li>Whether it's raining heavily, and whether neighbors have the same problem</li>
<li>Where your cleanout is, if you know</li>
<li>Whether the house has an overhead sewer or ejector pit</li>
</ul>

<h2>Service Area</h2>
<p>{C.TAGLINE}: {_towns}, IL. See <a href="/#areas">all areas we serve</a>.</p>
<p>We are a referral service and do not have a public office. {C.DISCLOSURE}</p>
"""

CONTACT_FAQS = [
    ("How quickly will someone call me back?",
     "<p>Within 15 minutes during business hours ({{HOURS}}). After hours, leave a message at {{CALL}} or send the form, and we'll call first thing.</p>"),
    ("Is the estimate really free?",
     "<p>Yes. Talking through your problem and getting a quote is free. Paid services such as rodding are priced up front before any work begins.</p>"),
    ("Do you serve towns outside Oak Park, Berwyn, Forest Park and River Forest?",
     "<p>Call and ask. If a licensed contractor in our network covers your area, we'll connect you. If not, we'll tell you.</p>"),
    ("Will my information be shared?",
     "<p>Only with the contractor who will handle your request. See our <a href=\"/privacy-policy/\">privacy policy</a>.</p>"),
]

ABOUT = f"""
<p>{C.BRAND} connects homeowners in Oak Park and the west suburbs with independent, licensed and insured local sewer contractors. We don't run our own crews. We make it easy to get a qualified local pro on the phone fast, especially when you're dealing with a backup and don't have time to research contractors.</p>

<h2>How It Works</h2>
<ol class="steps">
<li><strong>You call or send the form.</strong> Tell us what's happening and where.</li>
<li><strong>We connect you</strong> with a licensed, insured contractor who serves your town.</li>
<li><strong>The contractor works for you.</strong> They inspect, quote and do the work under their own license, insurance and warranty. You pay them directly.</li>
</ol>

<h2>How We Choose Contractors</h2>
<p>We only work with contractors who:</p>
<ul>
<li>Hold an Illinois plumbing license or work under a licensed plumber, as state law requires for sewer work, and are registered where the village requires it</li>
<li>Carry general liability insurance (at least [VERIFY: your required minimum per occurrence, e.g. $1,000,000]) and workers' comp for their crew</li>
<li>Pull permits for work that requires them</li>
<li>Give written quotes before starting work</li>
<li>Share camera footage with homeowners</li>
</ul>
<p>You should still verify any contractor's license and insurance yourself before hiring. A good one will be glad you asked.</p>

<h2>Why We Built This Site</h2>
<p>Sewer problems in older homes are stressful, expensive and confusing, and they tend to happen at the worst time. We wrote the service pages and guides on this site to explain the options honestly, in plain language, so you can make a good decision even in a flooded basement. Where facts depend on your village or a contractor's pricing, we say so instead of guessing.</p>

<h2>What We Are Not</h2>
<p>We are not a plumbing or sewer contractor, and we don't perform the work. We don't have a storefront or public office. {C.DISCLOSURE}</p>
<p>Questions? Call {{{{CALL}}}} or use the <a href="/contact/">contact page</a>.</p>
"""

ABOUT_FAQS = [
    ("Do you do the sewer work yourselves?",
     "<p>No. Services are performed by independent, licensed and insured local sewer contractors. We connect you with them.</p>"),
    ("Do I pay you or the contractor?",
     "<p>You pay the contractor directly for the work they do. There's no charge to you for the referral.</p>"),
    ("Who warranties the work?",
     "<p>The contractor who does the work provides the warranty. Get it in writing before work begins.</p>"),
    ("How do I verify a contractor's license?",
     "<p>Ask for their license and certificate of insurance. You can check an Illinois plumbing license with the Illinois Department of Public Health's Plumbing License Verification tool.</p>"),
]

PRIVACY = f"""
<p><strong>Effective date:</strong> [VERIFY: launch date, e.g. January 2, 2027]. This policy explains what information {C.BRAND} ("we," "us") collects through westsuburbssewerpros.com and by phone, how we use it, and your choices. [VERIFY: have this policy reviewed by a qualified attorney before launch.]</p>

<h2>Information We Collect</h2>
<ul>
<li><strong>Information you give us</strong> through the estimate form: name, phone number, town, the problem you're having, urgency and your message.</li>
<li><strong>Phone calls.</strong> We use a call-tracking phone number. Calls may be recorded for quality and lead-tracking purposes. If a call is recorded, you'll hear a notice at the start of the call, because Illinois requires consent from everyone on a recorded call. [VERIFY: if calls are not recorded, delete this item; if they are, turn on the in-call notice]</li>
<li><strong>Technical data</strong> collected automatically, such as IP address, browser type, pages visited and referring site, through server logs. This site doesn't currently use analytics tools. If we add any, we'll list them here.</li>
</ul>

<h2>How We Use Your Information</h2>
<ul>
<li>To connect you with an independent, licensed local sewer contractor who can help with your request</li>
<li>To call or text you back about your request</li>
<li>To measure which pages and advertising bring in requests, and to improve the site</li>
<li>To comply with the law and protect against fraud or abuse</li>
</ul>

<h2>How We Share Your Information</h2>
<p>We share your request details with the independent contractor who will service it. That contractor uses your information to contact you and provide services, under their own privacy practices. We also use service providers that help operate the site, such as hosting, form delivery and call tracking, who process data on our behalf. We do not sell your personal information or share it for cross-context advertising.</p>

<h2>Form Processing</h2>
<p>Form submissions are delivered by FormSubmit (formsubmit.co), which emails your submission to us.</p>

<h2>Cookies</h2>
<p>The site itself does not require cookies to work. Analytics or advertising tools, if used, may set cookies. You can block or delete cookies in your browser settings.</p>

<h2>Data Retention</h2>
<p>We keep request details for up to 24 months, then delete them.</p>

<h2>Your Choices</h2>
<p>To ask what information we have about you, or to ask us to delete it or stop contacting you, call {{{{CALL}}}} or email {{{{EMAIL}}}}. We'll respond within a reasonable time.</p>

<h2>Children</h2>
<p>This site is intended for adults and is not directed to children under 13.</p>

<h2>Changes</h2>
<p>We may update this policy. The effective date above shows when it last changed.</p>

<h2>Contact</h2>
<p>{C.BRAND} &middot; {C.TAGLINE} &middot; {{{{CALL}}}} &middot; {{{{EMAIL}}}}</p>
"""

THANKS = f"""
<p><strong>We'll call you within 15 minutes during business hours</strong> ({{{{HOURS}}}}) to talk through the problem and connect you with a licensed local contractor.</p>
<div class="callout">
<p><strong>Sewage backing up right now?</strong> Don't wait for our call. Call {{{{CALL}}}} now.</p>
<p>In the meantime, stop using water in the house, keep everyone out of standing water, and take photos of any damage for your insurance company.</p>
</div>
<h2>While You Wait</h2>
<ul>
<li>Find your main cleanout if you can, usually in the basement near the front wall or in the floor drain.</li>
<li>Clear a path to the basement and the cleanout.</li>
<li>Check your homeowners policy for sewer/water backup coverage.</li>
</ul>
<p>Helpful reading: <a href="/sewer-backup-basement/">what to do when your basement floods</a> &middot; <a href="/guides/">sewer repair guides</a></p>
"""

NOT_FOUND = """
<p>Sorry, that page doesn't exist or has moved. If you have a sewer problem, call {{CALL}} or use the form.</p>
<ul>
<li><a href="/">Home</a></li>
<li><a href="/sewer-backup-basement/">Sewer backup in the basement</a></li>
<li><a href="/sewer-rodding/">Sewer rodding</a></li>
<li><a href="/sewer-line-repair/">Sewer line repair</a></li>
<li><a href="/guides/">Guides</a></li>
</ul>
"""

PAGES = [
    {"path": "/contact/", "kind": "util", "crumbs": [("Contact", "/contact/")],
     "title": "Contact Us | Free Sewer Repair Estimate | West Suburbs",
     "meta": "Contact West Suburbs Sewer Pros for a free sewer repair estimate in Oak Park, Berwyn, Forest Park &amp; River Forest. Call {{PHONE}}.",
     "h1": "Contact West Suburbs Sewer Pros",
     "lede": "Call {{CALL}} for the fastest help, or send the form and we'll call you back within 15 minutes during business hours.",
     "body": CONTACT, "faqs": CONTACT_FAQS, "faq_heading": "Contact FAQ",
     "cta_heading": "Ready When You Are"},
    {"path": "/about/", "kind": "util", "crumbs": [("About", "/about/")],
     "title": "About Us | How West Suburbs Sewer Pros Works",
     "meta": "We connect Oak Park &amp; west suburb homeowners with vetted, licensed and insured local sewer contractors. Fast callback: {{PHONE}}.",
     "h1": "About West Suburbs Sewer Pros",
     "lede": "We connect homeowners with vetted, licensed and insured local sewer contractors, quickly and honestly.",
     "body": ABOUT, "faqs": ABOUT_FAQS, "faq_heading": "About Us FAQ"},
    {"path": "/privacy-policy/", "kind": "util", "crumbs": [("Privacy Policy", "/privacy-policy/")],
     "title": "Privacy Policy | West Suburbs Sewer Pros",
     "meta": "How West Suburbs Sewer Pros collects, uses and shares information from our website, forms and phone calls. Questions? Call {{PHONE}}.",
     "h1": "Privacy Policy",
     "lede": "What we collect, why, and who we share it with.",
     "body": PRIVACY, "final_cta": False},
    {"path": "/thank-you/", "kind": "thanks", "crumbs": [("Thank You", "/thank-you/")], "noindex": True,
     "title": "Thank You | West Suburbs Sewer Pros",
     "meta": "Thanks for your request. We'll call you within 15 minutes during business hours. Need help now? Call {{PHONE}}.",
     "h1": "Thanks, We've Got Your Request",
     "lede": "Need help right now? Call {{CALL}}.",
     "body": THANKS, "form": False,
     "cta_heading": "Can't Wait? Call Now",
     "cta_text": "If water is actively backing up, call now and we'll get a licensed contractor moving."},
    {"path": "/404.html", "kind": "util", "noindex": True,
     "title": "Page Not Found | West Suburbs Sewer Pros",
     "meta": "Page not found. Need sewer help? Call {{PHONE}}.",
     "h1": "Page Not Found",
     "lede": "Need help with a sewer problem? Call {{CALL}}.",
     "body": NOT_FOUND},
]
