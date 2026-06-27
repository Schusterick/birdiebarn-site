# CLAUDE.md — birdiebarn-site

Project guidance for Claude Code. Read this first before editing.

## What this is

The marketing site for **Birdie Barn LLC**, an independent disc golf app studio in
Dalton, Georgia. It's a tiny static site — no framework, no build step, no
dependencies. Two hand-written HTML files with inline CSS.

It does double duty: it's the public face of the studio **and** the organization
website Apple requires to verify Birdie Barn LLC as a legal entity (see "Apple
context" below). Treat it as a real, professional company site, not a placeholder.

## Critical: account separation

This project lives under the **`Schusterick`** GitHub account (Will's personal /
Birdie Barn account), NOT `WillProdigy` (his Prodigy Disc work account). **Birdie
Barn and Prodigy Disc are deliberately kept separate** — different companies,
different legal entities. Never push Birdie Barn work to a Prodigy repo or account,
and don't mix Prodigy branding/assets into this site.

- Repo: `github.com/Schusterick/birdiebarn-site` (public)
- Domain: `birdiebarnapps.com` (registered via GoDaddy)
- Studio email: `birdiebarnapps@gmail.com`

## Files

| File | Purpose |
|------|---------|
| `index.html` | Single-page landing site. Self-contained: inline `<style>`, no external CSS/JS except Google Fonts. |
| `privacy.html` | Privacy policy. Same styling system. **Starter template — must be reviewed/tailored to actual data practices** (see TODO). |
| `CNAME` | (To be added) Single line: `birdiebarnapps.com` — tells GitHub Pages the custom domain. |

There is **no package.json, no build, no bundler**. Edit the HTML directly. Open the
file in a browser to preview. That's the whole workflow.

## Design system

Keep edits on-brand. The visual identity is "dusk at the disc golf course" — earthy,
clean, sporty. The signature element is the **disc flight arc** in the hero (an
animated dashed hyzer trajectory with the disc tracing it). Don't replace it with a
generic gradient/hero-number layout.

CSS variables (defined in `:root` in each file):

```
--ink:#12201A        /* deep pine, primary dark background */
--ink-soft:#1B2D24   /* slightly lifted dark panel */
--paper:#F3F0E7      /* warm chalk, light background + text on dark */
--fairway:#3E9D57    /* primary green accent */
--fairway-bright:#54B86E
--clay:#C56B33       /* warm amber, used sparingly (disc, flight arc) */
--moss:#8AA08F       /* muted gray-green, secondary text */
```

Type: **Bricolage Grotesque** (display/headings), **Inter** (body), **Space Mono**
(eyebrows, labels, scorecard-style metadata). Loaded from Google Fonts.

Quality floor to preserve on every change: responsive down to mobile, visible
keyboard focus states, and `prefers-reduced-motion` respected (animations disabled).

## Content & voice rules

- **Be honest about app status.** Current truth:
  - **DiscGolfRankings** — bag-tag club rankings app. Status: *In beta / TestFlight* (iOS).
  - **Putting Simulator** — first-person putting game. Status: *In development* (iOS).
  - Do not label anything "Available on the App Store" until it actually is.
- Founder is a **former world No. 1 disc golfer**. Fine to reference; don't embellish.
- Plain, confident, no filler. Sentence case. Active voice on buttons ("See the apps").

## Deployment (GitHub Pages)

The site auto-deploys from `main`. Update loop: **edit → commit → push → live in ~30s.**

One-time setup (do once, then never again):
1. Repo **Settings → Pages → Build and deployment → Deploy from a branch**.
2. Branch: `main`, folder: `/ (root)`. Save.
3. Add a `CNAME` file at repo root containing exactly: `birdiebarnapps.com`
4. In **Settings → Pages → Custom domain**, enter `birdiebarnapps.com`, save, and
   enable **Enforce HTTPS** once the cert provisions.
5. In **GoDaddy DNS** for birdiebarnapps.com, point it at GitHub Pages:
   - Four `A` records on `@` → `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153`
   - One `CNAME` on `www` → `schusterick.github.io`
   - (Verify these against GitHub's current Pages IPs before relying on them.)
6. Allow DNS to propagate (15–60 min), then confirm `https://birdiebarnapps.com` loads.

## Apple context (why the site matters right now)

Birdie Barn is mid-conversion from an **Individual** to an **Organization** Apple
Developer account (so apps publish under "Birdie Barn LLC" instead of a personal
name). Apple's migration form requires an **organization website on the company's
domain** — that's what this site is for. The form is filled out except the website
field; once the site is live at `https://birdiebarnapps.com`, that URL goes in the
**Organization Website** field and the form gets submitted.

Reference details for that form / verification:
- Legal entity: **Birdie Barn LLC**
- D-U-N-S Number: **145052517**
- Address: 1104 Cavender Dr, Dalton, GA 30720
- Current Apple Team ID: `TC7RHXK5LK`

## TODO / open items

- [ ] Commit `index.html` and `privacy.html` to `main` (repo is currently empty).
- [ ] Add `CNAME` file and enable GitHub Pages.
- [ ] Set GoDaddy DNS records; confirm HTTPS.
- [ ] **Tailor `privacy.html`** to real data practices — DiscGolfRankings uses
      Firebase (auth/Firestore) and Stripe (Connect for club payments); name those
      as service providers and describe what's actually collected.
- [ ] Once live, put `https://birdiebarnapps.com` in the Apple Organization Website
      field and submit the Individual→Organization migration.
- [ ] (Later) Add real app screenshots and App Store links when the apps ship.

## Conventions for edits

- Keep everything in the two HTML files; don't introduce a framework or build tool
  unless explicitly asked.
- Preserve the CSS variable names and the design system above.
- Keep both files' shared styling consistent (nav, footer, fonts, colors).
- Commit messages: short and descriptive (e.g., "Add About section", "Fix mobile
  hero spacing").
