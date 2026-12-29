"""Builds every Birdie Barn page as plain static HTML.

Run from the repo root:   python3 _tools/build.py
Edit the copy in this file, re-run, commit. GitHub Pages does not publish folders
that start with an underscore, so this script is never served.
Never touches app-ads.txt or CNAME.
"""
import json, os, re, html

SITE = "https://birdiebarnapps.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_V = "4"
FORM_ACTION = "https://formsubmit.co/a97bdecb6f7c45dbaf05e9ca711596be"

SERVICES = [
    ("resume-websites", "Résumé &amp; personal websites", "Résumé website design"),
    ("business-websites", "Business websites &amp; listings", "Small business website design"),
    ("app-development", "App design &amp; development", "App development"),
    ("consulting", "Consulting", "Website &amp; tech consulting"),
]
AREAS = [
    ("web-design-dalton-ga", "Dalton, GA"),
    ("web-design-chattanooga", "Chattanooga, TN"),
    ("web-design-ringgold-ga", "Ringgold &amp; Fort Oglethorpe"),
    ("web-design-calhoun-ga", "Calhoun, GA"),
]

STAMP = '''<svg class="stamp" viewBox="0 0 140 140" aria-hidden="true">
  <defs><path id="ring" d="M70,70 m-52,0 a52,52 0 1,1 104,0 a52,52 0 1,1 -104,0"/></defs>
  <circle cx="70" cy="70" r="66" fill="#F3EDE0" stroke="#A3311F" stroke-width="2.5"/>
  <circle cx="70" cy="70" r="40" fill="none" stroke="#A3311F" stroke-width="1.2"/>
  <text font-family="Libre Franklin, Arial, sans-serif" font-size="10" font-weight="700" fill="#A3311F"><textPath href="#ring" textLength="320" lengthAdjust="spacing">BIRDIE BARN • DALTON, GEORGIA • WEBSITES &amp; APPS •</textPath></text>
  <g fill="none" stroke="#A3311F" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">
    <path d="M50 90V68l8-10 12-7 12 7 8 10v22z"/><path d="M62 90V74h16v16M62 74l16 16M78 74L62 90"/>
  </g>
</svg>'''


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def head(title, desc, path, ld, noindex=False):
    url = f"{SITE}/{path}"
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    ldtag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if ld else ""
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#F3EDE0">
<meta name="geo.region" content="US-GA">
<meta name="geo.placename" content="Dalton, Georgia">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="Birdie Barn">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Young+Serif&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
{ldtag}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Dalton, Georgia</span><span class="hide-s">Free quotes. Replies within one business day.</span></div></div>
<header class="mast"><div class="wrap">
  <a class="wordmark" href="/">Birdie Barn</a>
  <nav aria-label="Main">
    <a href="/#services">Services</a><a href="/#about">About</a><a href="/#process">How it works</a><a href="/#faq">Questions</a><a class="go" href="/#contact">Start a project</a>
  </nav>
</div></header>
'''


def footer():
    svc = "".join(f'<li><a href="/{s}/">{n}</a></li>' for s, n, _ in SERVICES)
    ar = "".join(f'<li><a href="/{s}/">Web design in {n}</a></li>' for s, n in AREAS)
    return f'''<footer><div class="wrap">
  <div class="fcols">
    <div><a class="wordmark" href="/">Birdie Barn</a>
      <p>Websites, business listings, apps and consulting. Based in Dalton, Georgia. Working across North Georgia and the Chattanooga area.</p></div>
    <div><h4>Services</h4><ul>{svc}</ul></div>
    <div><h4>Areas</h4><ul>{ar}</ul></div>
  </div>
  <div class="legal"><span>© 2026 Birdie Barn LLC, Dalton, Georgia</span><span><a href="/#contact">Start a project</a> &nbsp;·&nbsp; <a href="/privacy.html">Privacy</a></span></div>
</div></footer>
</body>
</html>
'''


def faq_block(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)
    print("wrote", path)


# ------------------------------------------------------------------ homepage
HOME_FAQS = [
    ("How much does a website cost?", "It depends on how big the site is and what it has to do. A résumé or personal site is a small job. A business site with several pages is a bigger one, and apps get scoped one at a time. After we talk I'll send a fixed quote in writing, so you know the number before anything starts."),
    ("How long does it take to build a website?", "Most résumé and personal sites take one to two weeks. Business websites usually take three to six weeks, depending on how much content there is. Apps are planned in stages, and the timeline comes with the quote."),
    ("Do you only work with clients in Dalton and Chattanooga?", "I'm based in Dalton and most of my work is in North Georgia and the Chattanooga area, because I like to meet in person. I also work remotely with clients anywhere."),
    ("Will my website show up on Google?", "I set every site up for search: clear page titles, fast loading, a layout that works on phones, and a connected Google Business Profile if you're a local business. Rankings take time to build, but the groundwork will be done properly from the start."),
    ("Do you set up Google Business Profile and other listings?", "Yes. I'll create or clean up your Google Business Profile along with Apple Maps, Bing, Yelp and the local directories, so your name, hours and phone number match everywhere."),
    ("Who owns the website when it's finished?", "You do. Your domain, the site and every account are registered in your name. If you ever want to move on, you take all of it with you."),
    ("Can you update or redesign a site I already have?", "Yes. I can refresh what's there, fix what's broken, or rebuild it on something faster and easier to manage, and keep the content that's already working."),
]

HOME_ROWS = [
    ("resume-websites", "Résumé &amp; personal websites",
     "A site with your name on it that you can put at the top of a résumé or send to a recruiter. Good for a job search, a career change, freelance work or speaking. Most are finished in a week or two.",
     "résumé and portfolio pages, your own domain, a contact form, a PDF download", "Résumé website design"),
    ("business-websites", "Business websites &amp; listings",
     "A website that tells people what you do and how to reach you, plus the listings they use to find you in the first place: Google Business Profile, Apple Maps, Bing and Yelp. I'll get your hours, photos and phone number right in all of them.",
     "new sites and redesigns, Google Business Profile, local SEO, booking and payments", "Small business website design"),
    ("app-development", "App design &amp; development",
     "iPhone, Android and web apps, from a sketch on paper to a listing in the App Store and Google Play. I've shipped my own apps with accounts, subscriptions and payments, so I know what Apple and Google ask for and what tends to break after launch.",
     "iOS and Android apps, web apps and portals, payments, store submission", "App design and development"),
    ("consulting", "Consulting",
     "If you're not sure what you need, start here. I'll look at your website and the tools you run on, then tell you what I'd fix first and what I'd leave alone. You can take that list to anyone.",
     "website audits, choosing a platform, automation, reviewing another vendor's quote", "Website and tech consulting"),
]


def home():
    ld = [
        {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#business",
         "name": "Birdie Barn LLC", "alternateName": "Birdie Barn", "url": SITE + "/",
         "image": SITE + "/assets/og-image.png", "logo": SITE + "/apple-touch-icon.png",
         "description": "Web design, business listings, app design and development, and consulting for Dalton, North Georgia and Chattanooga.",
         "address": {"@type": "PostalAddress", "addressLocality": "Dalton", "addressRegion": "GA", "postalCode": "30720", "addressCountry": "US"},
         "areaServed": [{"@type": "City", "name": n} for n in ["Dalton, GA", "Chattanooga, TN", "Ringgold, GA", "Fort Oglethorpe, GA", "Calhoun, GA", "Chatsworth, GA", "Rome, GA", "Cleveland, TN"]]
                       + [{"@type": "AdministrativeArea", "name": "North Georgia"}],
         "knowsAbout": ["Web design", "Résumé websites", "Small business websites", "Google Business Profile", "Local SEO", "iOS app development", "Android app development", "Web applications"],
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": strip(n), "url": f"{SITE}/{s}/"}} for s, n, _ in SERVICES]}},
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Birdie Barn", "url": SITE + "/"},
        faq_ld(HOME_FAQS),
    ]
    index = "".join(f'<li><a href="/{s}/"><span class="n">{i}</span><span>{n}</span><span class="dots"></span><span class="go">→</span></a></li>'
                    for i, (s, n, _) in enumerate(SERVICES, 1))
    rows = "".join(f'''
    <article class="row">
      <span class="n">{i}.</span>
      <h3><a href="/{s}/">{n}</a></h3>
      <div><p>{d}</p><p class="inc"><b>Includes:</b> {inc}.</p><a class="more" href="/{s}/">{anchor} →</a></div>
    </article>''' for i, (s, n, d, inc, anchor) in enumerate(HOME_ROWS, 1))
    body = f'''<main id="main">
<section class="hero" style="padding:0"><div class="wrap">
  <div>
    <p class="label red">Web design &amp; app development</p>
    <h1>Websites and apps for people and small businesses, wherever you are.</h1>
    <p class="lead">I build websites, set up business listings and make apps. I'm based in Dalton, Georgia, and work with clients across North Georgia, Chattanooga and anywhere else. <strong>When you call, you get the person doing the work.</strong></p>
    <div class="actions"><a class="btn" href="#contact">Get a free quote</a><a class="textlink" href="#services">See what I build</a></div>
  </div>
  <div class="index">
    <h2>Services</h2>
    <ol>{index}</ol>
    <p>Fixed quote in writing before any work starts.</p>
    {STAMP}
  </div>
</div></section>

<section class="rule-top" id="services"><div class="wrap">
  <p class="label red">Services</p>
  <h2 class="sec-h">What I build</h2>
  <p class="sec-intro">Four kinds of work. Each one starts with a written quote, and when it's finished the site, the domain and the accounts belong to you.</p>
  <div class="rows">{rows}
  </div>
</div></section>

<section class="band" id="about"><div class="wrap">
  <p class="label red">About</p>
  <h2 class="sec-h">Who are you talking to?</h2>
  <div class="letter">
    <div class="body">
      <p>Birdie Barn is one person. I live in Dalton, and I design and build every site and app myself.</p>
      <p>I got into this by making apps of my own. They're in the App Store and Google Play today, with real users and payments running through them. That means I've been through the parts most people never see: store reviews, payment setup, and the support email that shows up at nine at night.</p>
      <p>Most people I talk to don't want to learn any of that. They want something that works, a fair price, and somebody nearby to call when it needs changing. That's the job.</p>
      <p class="sig">Birdie Barn<small>Dalton, Georgia</small></p>
    </div>
    <dl class="terms">
      <div><dt>In person, if you like</dt><dd>I'm glad to meet in Dalton or drive up to Chattanooga.</dd></div>
      <div><dt>A fixed price</dt><dd>You get the number in writing before I start.</dd></div>
      <div><dt>It's yours</dt><dd>The domain, the code and the accounts go in your name.</dd></div>
      <div><dt>Still here after launch</dt><dd>Call me when something needs fixing or changing.</dd></div>
    </dl>
  </div>
</div></section>

<section id="process"><div class="wrap">
  <p class="label red">How it works</p>
  <h2 class="sec-h">How a project goes</h2>
  <ol class="steps">
    <li><span class="n">1</span><div><h3>We talk</h3><p>Thirty minutes by phone or over coffee. You tell me what you need and who it's for. No charge.</p></div></li>
    <li><span class="n">2</span><div><h3>You get a quote</h3><p>A written scope, price and timeline. Nothing starts until you say yes.</p></div></li>
    <li><span class="n">3</span><div><h3>I build, you watch</h3><p>You get a private link to the work in progress and can send changes as it comes together.</p></div></li>
    <li><span class="n">4</span><div><h3>It goes live</h3><p>I launch it, show you how to update it, and stay available for fixes and changes.</p></div></li>
  </ol>
</div></section>

<section class="rule-top" id="faq"><div class="wrap">
  <p class="label red">Questions</p>
  <h2 class="sec-h">Things people ask</h2>
  {faq_block(HOME_FAQS)}
</div></section>

<section class="band where" id="areas"><div class="wrap">
  <p class="label red">Where I work</p>
  <p><a href="/web-design-dalton-ga/">Dalton</a>, <a href="/web-design-chattanooga/">Chattanooga</a>, <a href="/web-design-ringgold-ga/">Ringgold and Fort Oglethorpe</a>, <a href="/web-design-calhoun-ga/">Calhoun</a>, Chatsworth, Rome and Cleveland, Tennessee.</p>
  <p class="note">Somewhere else? I work remotely too.</p>
</div></section>

<section class="contact" id="contact"><div class="wrap">
  <div class="side">
    <p class="label red">Start a project</p>
    <h2 class="sec-h">Tell me what you're thinking.</h2>
    <p>A few sentences is plenty. I'll write back within one business day and we can set up a call.</p>
    <ul>
      <li><b>Based in</b>Dalton, Georgia</li>
      <li><b>Working in</b>North Georgia and the Chattanooga area</li>
      <li><b>First conversation</b>Free</li>
    </ul>
  </div>
  <form class="inquiry" action="{FORM_ACTION}" method="POST">
    <h3>Project inquiry</h3>
    <input type="hidden" name="_subject" value="New Birdie Barn inquiry">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="_next" id="nextUrl" value="{SITE}/thanks.html">
    <div class="hp" aria-hidden="true"><label>Leave blank<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
    <div class="two">
      <div class="field"><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
    </div>
    <div class="two">
      <div class="field"><label for="phone">Phone <span>(optional)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="business">Business <span>(optional)</span></label><input id="business" name="business" type="text" autocomplete="organization"></div>
    </div>
    <fieldset>
      <legend>What do you need?</legend>
      <div class="boxes">
        <label><input type="checkbox" name="services" value="Personal / résumé website">Personal or résumé site</label>
        <label><input type="checkbox" name="services" value="Business website">Business website</label>
        <label><input type="checkbox" name="services" value="Business listings">Business listings</label>
        <label><input type="checkbox" name="services" value="App">An app</label>
        <label><input type="checkbox" name="services" value="Consulting">Consulting</label>
        <label><input type="checkbox" name="services" value="Not sure yet">Not sure yet</label>
      </div>
    </fieldset>
    <div class="two">
      <div class="field"><label for="budget">Budget</label><select id="budget" name="budget"><option>Not sure yet</option><option>Under $1,000</option><option>$1,000 to $3,000</option><option>$3,000 to $10,000</option><option>$10,000 or more</option></select></div>
      <div class="field"><label for="timeline">Timeline</label><select id="timeline" name="timeline"><option>Flexible</option><option>As soon as possible</option><option>Within a month</option><option>1 to 3 months</option><option>3 months or more</option></select></div>
    </div>
    <div class="field"><label for="message">About the project</label><textarea id="message" name="message" required></textarea></div>
    <div class="send"><small>I only use this to reply about your project.</small><button class="btn" type="submit">Send inquiry</button></div>
  </form>
</div></section>
</main>
<script>document.getElementById('nextUrl').value = location.origin + '/thanks.html';</script>
'''
    write("index.html", head(
        "Web Design &amp; Apps in Dalton, GA &amp; Chattanooga | Birdie Barn",
        "Local web design and app development in Dalton, GA and Chattanooga. Résumé and personal websites, small business websites, Google Business Profile and listings, custom apps and consulting. Free quote.",
        "", ld) + body + footer())


# ------------------------------------------------------------------ inner pages
PAGES = [
 {"slug": "resume-websites", "parent": "Services", "crumb": "Résumé websites", "kicker": "Résumé &amp; personal websites",
  "service_name": "Résumé and personal website design",
  "title": "Résumé Website Design | Dalton, GA &amp; Chattanooga | Birdie Barn",
  "desc": "Résumé and personal websites for job seekers, career changers and freelancers in Dalton, North Georgia and Chattanooga. Your own domain, works on phones, done in one to two weeks.",
  "h1": "Résumé and personal websites that get you noticed.",
  "lead": "A clean site with your name on it, built for recruiters, hiring managers and clients to look at. For job seekers, career changers, freelancers and anyone who wants a place of their own online.",
  "s1": "More than a PDF in an inbox",
  "intro": ["Most applications look alike: a résumé attached to an email and a LinkedIn link. A personal website gives a hiring manager somewhere to go. They can see your work, read your story and find out what sets you apart, at a web address with your name in it.",
            "I'll help you write it, design it, set up your domain and keep it simple enough that you can update it yourself as your career moves."],
  "items": [("Job seekers", "Stand out in a stack of applicants", "Your résumé, accomplishments and references in one place that's easy to link from an email or an application."),
            ("Career changers", "Tell the story a résumé can't", "Explain the move, show the skills that carry over and point to projects that prove you can do the new job."),
            ("Freelancers &amp; consultants", "Look established from day one", "A portfolio, a list of services and a contact form, so people can see your work and reach you."),
            ("Executives &amp; speakers", "A professional home base", "A bio, career highlights, press and speaking topics, ready for boards, event organizers and reporters.")],
  "s2": "What you get",
  "ticks": ["A design that suits your field", "Help writing and editing your content", "Your own domain, like yourname.com", "A layout that works on phones", "A PDF résumé people can download", "A contact form that goes to your email", "Search setup so your name finds your site", "Easy updates after launch"],
  "faqs": [("How long does a résumé website take?", "Most personal and résumé sites are ready in one to two weeks, depending on how much content you already have. If you have an application deadline, tell me and I'll plan around it."),
           ("Do I have to write all the content myself?", "No. Send me your current résumé and a few notes, and I'll help turn it into clear website copy. You approve everything before it goes live."),
           ("Can I use my own name as the web address?", "Usually, yes. I'll check what's available (yourname.com, yourname.me and so on), register it in your name and connect it for you."),
           ("Will it show up when someone Googles me?", "I set the site up so search engines can find and read it, which helps it appear for searches of your name. That builds over time."),
           ("What does a résumé website cost?", "It depends on the number of pages and what you want on them. After a short conversation you'll get a fixed quote in writing.")],
  "cta": "Want a résumé site with your name on it?"},
 {"slug": "business-websites", "parent": "Services", "crumb": "Business websites", "kicker": "Business websites &amp; listings",
  "service_name": "Small business website design and local listings",
  "title": "Small Business Website Design | Dalton &amp; Chattanooga | Birdie Barn",
  "desc": "Small business websites, redesigns and local listings (Google Business Profile, Apple Maps, Bing, Yelp) for businesses in Dalton, North Georgia and Chattanooga.",
  "h1": "Business websites and listings that bring in customers.",
  "lead": "A website that makes the phone ring, and the listings people use to find a local business: Google, Apple Maps, Bing and Yelp. Set up properly, kept accurate, and all in your name.",
  "s1": "Get found, then get the call",
  "intro": ["When somebody nearby needs what you sell, they search on their phone, look at the map, read a few reviews and tap a website. If one of those pieces is missing or out of date, they go to the next business on the list.",
            "I build fast, clear websites and set up your local listings so customers can find you, trust what they see and get in touch."],
  "items": [("New websites", "A site that works as hard as you do", "Clear services, real photos, an easy way to call or write, and a layout made for phones first."),
            ("Redesigns", "Bring an old site up to date", "Keep what works, fix what doesn't, and move it onto something faster and easier to manage."),
            ("Google Business Profile", "Show up on the map", "I'll create or claim your profile, fill in categories, hours, photos and services, and set you up to ask for reviews."),
            ("Listings &amp; directories", "The same everywhere", "Apple Business Connect, Bing Places, Yelp, Facebook and local directories, all showing the same name, hours and phone number.")],
  "s2": "What's included",
  "ticks": ["A fast site that works on phones", "Click-to-call and quote request forms", "Local SEO: titles, service pages, area pages", "Google Business Profile setup or cleanup", "Apple Maps, Bing and Yelp listings", "Online booking or payments if you need them", "Google Analytics and Search Console", "You own the domain, the site and the accounts"],
  "faqs": [("Do you set up Google Business Profile?", "Yes. I'll create or claim your profile, get it verified, choose the right categories, add hours, photos and services, and show you how to ask customers for reviews."),
           ("Can you redesign my existing website?", "Yes. I'll go through your current site, keep the content and search rankings that are working, and rebuild it so it's faster, clearer and easier to update."),
           ("Will a new website help me show up on Google?", "I build every site with local search in mind: page titles, service and location pages, structured data and a connected Google Business Profile. Rankings take time, but the groundwork will be right."),
           ("Who owns the website when it's done?", "You do. The domain, the site and every account are in your name. If you ever want to move on, you take everything with you."),
           ("Can you add online booking or payments?", "Yes. I can connect scheduling, quote requests, deposits or a simple online store, depending on what the business needs.")],
  "cta": "Ready to get your business found?"},
 {"slug": "app-development", "parent": "Services", "crumb": "App development", "kicker": "App design &amp; development",
  "service_name": "iOS, Android and web app design and development",
  "title": "App Development in Dalton, GA &amp; Chattanooga | Birdie Barn",
  "desc": "Custom iPhone, Android and web app design and development for businesses and founders in Dalton, North Georgia and Chattanooga. From first sketch to App Store launch.",
  "h1": "App design and development, from sketch to App Store.",
  "lead": "iPhone, Android and web apps for local businesses and for founders with an idea. I design it, build it, get it into the App Store and Google Play, and stay with it after launch.",
  "s1": "Built by someone who runs his own apps",
  "intro": ["Writing the app is half the work. The other half is getting it approved, handling accounts and payments, fixing what real users run into and keeping it running. That second half is where a lot of projects stall.",
            "I build and run my own apps in the App Store and Google Play, with real users, subscriptions and payments. So I plan for what happens after launch from the first day."],
  "items": [("Mobile apps", "iPhone and Android", "Apps for iOS and Android with accounts, notifications and offline use where it matters."),
            ("Web apps &amp; portals", "Tools that run in a browser", "Customer portals, admin dashboards, booking systems and internal tools your team can use from anywhere."),
            ("Payments", "Get paid in the app", "Subscriptions, in-app purchases and card payments, set up to follow each store's rules."),
            ("Launch &amp; support", "Approved and looked after", "App Store and Google Play listings, review submissions, and updates and fixes after launch.")],
  "s2": "The whole job",
  "ticks": ["Planning and scope", "Screens and interface design", "iOS and Android development", "Web apps and admin dashboards", "Accounts, sign-in and data storage", "Payments and subscriptions", "App Store and Google Play submission", "Updates and support after launch"],
  "faqs": [("How much does it cost to build an app?", "It depends on what the app has to do. A focused first version costs far less than one that tries to do everything, so I usually start by scoping the smallest version worth launching. You get a fixed quote before work begins."),
           ("How long does it take to build an app?", "A focused first version usually takes somewhere between a few weeks and a few months. The timeline comes with the quote, and you'll get preview builds to try along the way."),
           ("Can you build for both iPhone and Android?", "Yes. I can build for both and publish to the App Store and Google Play, with a web version too if you need one."),
           ("Do you handle App Store approval?", "Yes. I prepare the listing, screenshots, privacy details and the submission, and deal with any back-and-forth with Apple's and Google's reviewers."),
           ("Do I own the app and the code?", "Yes. The code, the store listings and the accounts belong to you.")],
  "cta": "Have an app idea? Let's scope it."},
 {"slug": "consulting", "parent": "Services", "crumb": "Consulting", "kicker": "Consulting",
  "service_name": "Website, technology and digital consulting",
  "title": "Website &amp; Tech Consulting | Dalton &amp; Chattanooga | Birdie Barn",
  "desc": "Plain-spoken website, software and technology consulting for small businesses in Dalton, North Georgia and Chattanooga. Website audits, platform choice, automation and quote reviews.",
  "h1": "Straight answers about your website, tools and tech.",
  "lead": "Not sure what you need yet? I'll look at your website, your software and how you show up online, then tell you what's worth fixing and what isn't. You don't have to hire me to build any of it.",
  "s1": "A second opinion before you spend",
  "intro": ["Small businesses get pitched all the time: a new website, new software, a new marketing tool. It's hard to tell what's worth the money.",
            "I run a business myself, so I'll start with what you're trying to get done. Then I'll look at what you have and give you an honest recommendation, even when the recommendation is to change nothing."],
  "items": [("Website audit", "What's working and what isn't", "Speed, how it works on phones, search visibility, how people contact you and what the pages say, with a fix list in priority order."),
            ("Platform choice", "Pick the right tool once", "Squarespace, Shopify or custom. Scheduling and CRM tools. The goal is that you don't have to switch again next year."),
            ("Automation", "Stop doing it by hand", "Connect your forms, email, invoicing and CRM so the routine work happens on its own."),
            ("Quote review", "Know what you're buying", "I'll read the proposal another agency or developer sent you and tell you whether it's fair and what's missing.")],
  "s2": "What's included",
  "ticks": ["Website and online presence audits", "Software and platform recommendations", "Workflow automation and integrations", "Reviews of quotes from other vendors", "Google Business Profile and listings review", "Hourly sessions or fixed-scope projects", "A written summary with next steps", "No obligation to hire me for the work"],
  "faqs": [("What does a consulting session look like?", "Usually a short call or coffee so I understand the business, then a review of your website and tools, then a written summary of what I recommend and why."),
           ("Do I have to hire you to build what you recommend?", "No. Take the recommendations to anyone, or do the work yourself. Plenty of people only want an honest second opinion."),
           ("Can you review a quote from another web designer?", "Yes. I'll look at the scope, price and terms and tell you whether it's fair, what's missing and what to ask."),
           ("Do you charge by the hour?", "Consulting can be hourly or a fixed-scope project, whichever fits. We'll agree on it before I start.")],
  "cta": "Want an honest second opinion?"},
 {"slug": "web-design-dalton-ga", "parent": "Areas", "crumb": "Dalton, GA", "kicker": "Web design in Dalton, Georgia",
  "service_name": "Web design and app development in Dalton, Georgia",
  "area_served": ["Dalton, GA", "Whitfield County, GA", "Murray County, GA", "Chatsworth, GA", "Tunnel Hill, GA", "Rocky Face, GA"],
  "title": "Web Design in Dalton, GA | Websites &amp; Apps | Birdie Barn",
  "desc": "Local web design in Dalton, Georgia. Small business websites, Google Business Profile setup, résumé sites and app development for Dalton, Whitfield County and Murray County.",
  "h1": "Web design in Dalton, GA, by someone who lives here.",
  "lead": "Birdie Barn is based in Dalton. I build websites, set up local listings and make apps for businesses and people across Whitfield and Murray counties, and I'm glad to meet in person.",
  "s1": "A Dalton web designer you can sit down with",
  "intro": ["Dalton runs on small and family businesses: contractors, shops, restaurants, churches and the suppliers behind the flooring industry. Plenty of them have an old website or none at all, and a Google listing with the wrong hours and no photos.",
            "I help Dalton businesses look as good online as they do in person. That means a fast website, an accurate Google Business Profile and a simple way for customers to reach you."],
  "items": [("Business websites", "For Dalton businesses", "New sites and redesigns that make it easy for local customers to call, book or ask for a quote."),
            ("Google &amp; map listings", "Show up in “near me” searches", "Google Business Profile, Apple Maps and Bing, set up and kept accurate."),
            ("Résumé websites", "For local job seekers", "Personal sites that help you stand out to employers in Dalton and anywhere else you apply."),
            ("Apps &amp; consulting", "When you need more", "Custom apps, web portals and honest advice about the tools your business runs on.")],
  "s2": "What Dalton clients get",
  "ticks": ["Meetings in person in Dalton", "A site that works on phones", "Google Business Profile setup", "Local SEO for Dalton searches", "Contact and quote request forms", "A fixed quote before work starts", "Your domain and site in your name", "Local support after launch"],
  "faqs": [("Do you meet with clients in person in Dalton?", "Yes. I live in Dalton and I'm happy to meet at your business or over coffee. Phone and video work too if that's easier."),
           ("Which areas near Dalton do you serve?", "Dalton and all of Whitfield County, plus Chatsworth, Calhoun, Ringgold, Rocky Face, Tunnel Hill and the rest of North Georgia."),
           ("Can you help my Dalton business show up on Google Maps?", "Yes. I'll set up or clean up your Google Business Profile, make sure your details match everywhere online, and show you how to collect reviews."),
           ("How soon can you start?", "Usually within a week or two of our first conversation. Small jobs like a résumé site or a listing cleanup can start sooner.")],
  "cta": "Dalton business? Let's talk over coffee."},
 {"slug": "web-design-chattanooga", "parent": "Areas", "crumb": "Chattanooga, TN", "kicker": "Web design in Chattanooga, Tennessee",
  "service_name": "Web design and app development in Chattanooga, Tennessee",
  "area_served": ["Chattanooga, TN", "Hamilton County, TN", "East Ridge, TN", "Hixson, TN", "Ooltewah, TN", "Signal Mountain, TN"],
  "title": "Web Design in Chattanooga, TN | Websites &amp; Apps | Birdie Barn",
  "desc": "Web design and app development for Chattanooga businesses and professionals. Small business websites, Google Business Profile, résumé sites and custom apps for Chattanooga and Hamilton County.",
  "h1": "Web design in Chattanooga, without the agency price tag.",
  "lead": "Websites, local listings, résumé sites and custom apps for Chattanooga businesses and professionals. You work with the person building it, from the first call to launch day.",
  "s1": "One person to deal with, start to finish",
  "intro": ["Chattanooga keeps adding businesses, from downtown and the Southside to the North Shore, East Brainerd and Hixson. More businesses means more competition for the same local searches.",
            "I build sites for Chattanooga businesses and professionals that load fast, read clearly and turn a visit into a call, along with the listings that put you on the map. I'm about half an hour down I-75 in Dalton and glad to drive up."],
  "items": [("Business websites", "For Chattanooga businesses", "Clean, fast sites for service businesses, shops, restaurants and professional practices."),
            ("Local listings", "Compete in local search", "Google Business Profile, Apple Maps and directory listings, set up and kept consistent."),
            ("Résumé &amp; personal sites", "For Chattanooga professionals", "A site that carries your name, for a job market with a lot of good applicants."),
            ("Apps &amp; web portals", "For growing teams", "Custom apps, booking tools and dashboards from someone who runs his own.")],
  "s2": "What Chattanooga clients get",
  "ticks": ["Meetings in Chattanooga or by video", "A site that works on phones", "Google Business Profile setup", "Local SEO for Chattanooga searches", "Booking, quote and contact forms", "A fixed quote before work starts", "Your domain and site in your name", "Support after launch"],
  "faqs": [("Do you work with Chattanooga businesses?", "Yes. I'm based in Dalton, about half an hour down I-75, and I take on work in Chattanooga, Hamilton County and the towns around it."),
           ("Can we meet in person in Chattanooga?", "Yes. I'm happy to meet at your office or somewhere downtown. Video calls work too."),
           ("Do you serve East Ridge, Hixson and Ooltewah?", "Yes, along with Signal Mountain, Lookout Mountain, Red Bank, Cleveland and the North Georgia side of the line."),
           ("How are you different from a Chattanooga agency?", "You deal with the person designing and building your project. There are no account managers and nothing gets handed off, and you get a fixed price before work starts.")],
  "cta": "Chattanooga project? Let's get started."},
 {"slug": "web-design-ringgold-ga", "parent": "Areas", "crumb": "Ringgold &amp; Fort Oglethorpe", "kicker": "Web design in Ringgold &amp; Fort Oglethorpe",
  "service_name": "Web design and app development in Ringgold and Fort Oglethorpe, Georgia",
  "area_served": ["Ringgold, GA", "Fort Oglethorpe, GA", "Catoosa County, GA", "Rossville, GA", "Chickamauga, GA"],
  "title": "Web Design in Ringgold &amp; Fort Oglethorpe, GA | Birdie Barn",
  "desc": "Web design for Ringgold, Fort Oglethorpe and Catoosa County. Small business websites, Google Business Profile setup, résumé sites and apps from a local builder in nearby Dalton.",
  "h1": "Web design for Ringgold, Fort Oglethorpe and Catoosa County.",
  "lead": "Websites, Google listings, résumé sites and apps for businesses and people in Catoosa County. I'm one exit down I-75 in Dalton, so meeting in person is easy.",
  "s1": "Local customers on both sides of the state line",
  "intro": ["Catoosa County sits between Dalton and Chattanooga, and a business in Ringgold or Fort Oglethorpe can draw customers from both. People in East Ridge and East Brainerd search the same map your neighbors do.",
            "I build websites and set up Google listings so that you show up for those searches, whether the customer is on Battlefield Parkway or across the line in Tennessee."],
  "items": [("Business websites", "For Catoosa County businesses", "New sites and redesigns for shops, contractors, restaurants and service businesses."),
            ("Google &amp; map listings", "Found from Georgia and Tennessee", "A Google Business Profile with the right service area, so you appear for nearby searches in both states."),
            ("Résumé websites", "For local job seekers", "A personal site that helps when you're applying in Chattanooga, Dalton or further away."),
            ("Apps &amp; consulting", "When you need more", "Custom apps, booking tools and straight advice about your website and software.")],
  "s2": "What Catoosa County clients get",
  "ticks": ["Meetings in Ringgold or Fort Oglethorpe", "A site that works on phones", "Google Business Profile setup", "Local SEO for Catoosa County searches", "Contact and quote request forms", "A fixed quote before work starts", "Your domain and site in your name", "Support after launch"],
  "faqs": [("Do you work with businesses in Ringgold and Fort Oglethorpe?", "Yes. I'm based in Dalton, a short drive down I-75, and I work across Catoosa County."),
           ("Can my business show up for Chattanooga searches too?", "Often, yes. I'll set your Google Business Profile's service area and build the site so nearby Tennessee searches can find you as well."),
           ("Can we meet in person?", "Yes. I can come to your business in Ringgold or Fort Oglethorpe, or we can meet halfway."),
           ("How soon can you start?", "Usually within a week or two of our first conversation.")],
  "cta": "Catoosa County business? Let's talk."},
 {"slug": "web-design-calhoun-ga", "parent": "Areas", "crumb": "Calhoun, GA", "kicker": "Web design in Calhoun, Georgia",
  "service_name": "Web design and app development in Calhoun, Georgia",
  "area_served": ["Calhoun, GA", "Gordon County, GA", "Resaca, GA", "Fairmount, GA", "Adairsville, GA"],
  "title": "Web Design in Calhoun, GA | Gordon County | Birdie Barn",
  "desc": "Web design for Calhoun and Gordon County, Georgia. Small business websites, Google Business Profile setup, résumé sites and apps from a local builder in nearby Dalton.",
  "h1": "Web design for Calhoun and Gordon County.",
  "lead": "Websites, Google listings, résumé sites and apps for businesses and people in Calhoun. I'm about twenty-five minutes up I-75 in Dalton and happy to come to you.",
  "s1": "A web designer close to Calhoun",
  "intro": ["Calhoun businesses get customers from town, from the rest of Gordon County and from the traffic coming off I-75. Most of those people look you up on a phone before they stop.",
            "I'll build you a website that answers what they want to know, and set up your Google Business Profile so the map shows the right hours, photos and phone number."],
  "items": [("Business websites", "For Calhoun businesses", "New sites and redesigns for shops, restaurants, contractors and professional offices."),
            ("Google &amp; map listings", "Show up for people passing through", "Google Business Profile, Apple Maps and Bing, set up and kept accurate."),
            ("Résumé websites", "For local job seekers", "A personal site that helps you stand out wherever you're applying."),
            ("Apps &amp; consulting", "When you need more", "Custom apps, booking tools and straight advice about your website and software.")],
  "s2": "What Calhoun clients get",
  "ticks": ["Meetings in person in Calhoun", "A site that works on phones", "Google Business Profile setup", "Local SEO for Calhoun searches", "Contact and quote request forms", "A fixed quote before work starts", "Your domain and site in your name", "Support after launch"],
  "faqs": [("Do you work with businesses in Calhoun?", "Yes. I'm based in Dalton, about twenty-five minutes north on I-75, and I work across Gordon County."),
           ("Can we meet in person in Calhoun?", "Yes. I'm glad to come to your business or meet somewhere in town."),
           ("Can you help my Calhoun business show up on Google Maps?", "Yes. I'll set up or clean up your Google Business Profile and make sure your details match everywhere online."),
           ("How soon can you start?", "Usually within a week or two of our first conversation.")],
  "cta": "Calhoun business? Let's talk."},
]


def inner(p):
    slug = p["slug"]; url = f"{SITE}/{slug}/"
    ld = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": strip(p["crumb"]), "item": url}]},
        {"@context": "https://schema.org", "@type": "Service", "name": strip(p["service_name"]), "serviceType": strip(p["service_name"]),
         "url": url, "description": strip(p["desc"]),
         "provider": {"@type": "ProfessionalService", "@id": SITE + "/#business", "name": "Birdie Barn LLC", "url": SITE + "/"},
         "areaServed": p.get("area_served", ["Dalton, GA", "North Georgia", "Chattanooga, TN"])},
        faq_ld(p["faqs"]),
    ]
    items = "".join(f'<div><span class="label">{k}</span><h3>{h}</h3><p>{t}</p></div>' for k, h, t in p["items"])
    ticks = "".join(f"<li>{t}</li>" for t in p["ticks"])
    prose = "".join(f"<p>{x}</p>" for x in p["intro"])
    also = " · ".join([f'<a href="/{s}/">{a}</a>' for s, _, a in SERVICES if s != slug] +
                      [f'<a href="/{s}/">Web design in {n}</a>' for s, n in AREAS if s != slug])
    body = f'''<main id="main">
<div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / {p["parent"]} / {p["crumb"]}</p>
  <div class="phead">
    <p class="label red">{p["kicker"]}</p>
    <h1 style="margin-top:16px">{p["h1"]}</h1>
    <p class="lead">{p["lead"]}</p>
    <div class="actions"><a class="btn" href="/#contact">Get a free quote</a><a class="textlink" href="/#services">All services</a></div>
  </div>
</div>

<section class="rule-top"><div class="wrap">
  <h2 class="sec-h" style="margin-top:0">{p["s1"]}</h2>
  <div class="prose">{prose}</div>
  <div class="pairs">{items}</div>
</div></section>

<section class="band"><div class="wrap">
  <h2 class="sec-h" style="margin-top:0">{p["s2"]}</h2>
  <ul class="checks">{ticks}</ul>
</div></section>

<section><div class="wrap">
  <h2 class="sec-h" style="margin-top:0">Things people ask</h2>
  {faq_block(p["faqs"])}
</div></section>

<section class="rule-top"><div class="wrap">
  <div class="cta-box">
    <div><h2>{p["cta"]}</h2><p>The first conversation is free, and you get a fixed quote before any work starts.</p></div>
    <a class="btn" href="/#contact">Start a project</a>
  </div>
  <p class="also"><b>Also:</b> {also}</p>
</div></section>
</main>
'''
    write(f"{slug}/index.html", head(p["title"], p["desc"], f"{slug}/", ld) + body + footer())


# ------------------------------------------------------------------ small pages
def thanks():
    body = '''<main id="main"><div class="wrap doc">
  <p class="label red">Inquiry received</p>
  <h1 style="margin-top:14px">Thanks. I'll be in touch.</h1>
  <p style="margin-top:20px;font-size:19px">Your message is on its way. I'll write back within one business day to set up a call.</p>
  <a class="back" href="/">← Back to Birdie Barn</a>
</div></main>
'''
    write("thanks.html", head("Thanks | Birdie Barn", "Your inquiry was sent.", "thanks.html", None, noindex=True) + body + footer())


def notfound():
    body = '''<main id="main"><div class="wrap doc">
  <p class="label red">Page not found</p>
  <h1 style="margin-top:14px">That page isn't here.</h1>
  <p style="margin-top:20px;font-size:19px">It may have moved. The home page has everything: services, areas and the project form.</p>
  <a class="back" href="/">← Back to Birdie Barn</a>
</div></main>
'''
    write("404.html", head("Page not found | Birdie Barn", "Page not found.", "404.html", None, noindex=True) + body + footer())


def privacy():
    """Re-wraps the existing privacy policy text in the shared layout. Policy wording is not changed here."""
    path = os.path.join(ROOT, "privacy.html")
    s = open(path).read()
    m = re.search(r"<main[^>]*>\s*<div class=\"wrap[^\"]*\">(.*?)</div>\s*</main>", s, re.S)
    inner_html = m.group(1)
    inner_html = re.sub(r'\s*<a class="back".*?</a>', "", inner_html, flags=re.S)
    if 'class="updated"' in inner_html:  # already wrapped on an earlier run
        inner_html = re.sub(r'^.*?<div class="updated">.*?</div>', "", inner_html, flags=re.S)
    upd = re.search(r"Last updated: ([^<]+)", s).group(1)
    body = f'''<main id="main"><div class="wrap doc">
  <p class="label red">Birdie Barn LLC</p>
  <h1 style="margin-top:14px">Privacy Policy</h1>
  <div class="updated">Last updated: {upd}</div>
  {inner_html.strip()}
  <a class="back" href="/">← Back to Birdie Barn</a>
</div></main>
'''
    write("privacy.html", head("Privacy Policy | Birdie Barn", "Privacy policy for Birdie Barn LLC, its website and its apps.", "privacy.html", None) + body + footer())


def sitemap():
    urls = [("", "1.0")] + [(f"{s}/", "0.9") for s, _, _ in SERVICES] + [(f"{s}/", "0.9") for s, _ in AREAS] + [("privacy.html", "0.2")]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    out += [f"  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-29</lastmod><priority>{p}</priority></url>" for u, p in urls]
    out.append("</urlset>")
    write("sitemap.xml", "\n".join(out) + "\n")


if __name__ == "__main__":
    home()
    for p in PAGES:
        inner(p)
    thanks(); notfound(); privacy(); sitemap()
