# The Bridge Ministries — Static Site

A clean, hand-coded site ready to push to GitHub Pages, Netlify, Cloudflare Pages, or any static host.

## Structure

```
bridge-site/
├── index.html          Home
├── our-story.html      About / mission / reach
├── get-food.html       Pantry hours, what to expect, FAQ
├── volunteer.html      Volunteer roles and onboarding
├── donate.html         One-time · NINE:37 monthly · Food drives
├── sponsors.html       Corporate sponsors page
├── contact.html        Form, address, phone, socials
├── assets/
│   ├── css/style.css   All styling (brand guide tokens at top)
│   ├── js/main.js      Mobile nav toggle + current-page highlight
│   └── images/
│       └── logo.png    <-- DROP YOUR LOGO HERE
├── build_pages.py      Optional: regenerates secondary pages from a shared shell
└── README.md
```

## Images — current setup (hot-linked, migrate later)

All photos on the site are currently **hot-linked from your existing WordPress site** at `https://thebridgeministries.org/wp-content/uploads/...`. That means:

- **Right now:** The photos appear instantly with no extra work from you.
- **Long-term:** If you ever retire the WordPress site, move hosts, or change the image URLs, the photos will break.

**Recommended migration (when you have 15 min):**
1. Log into your WordPress admin → Media Library.
2. Download each photo used on the new site (see the `<img src="…">` URLs in the HTML files).
3. Drop them into `assets/images/` on this site.
4. Find/replace `https://thebridgeministries.org/wp-content/uploads/` with `assets/images/` across the HTML files.
5. Strip the year/month path (e.g. `2025/07/Pantry-Volunteers-2.jpg` → `Pantry-Volunteers-2.jpg`).

## Before you deploy — 5 things to do

1. **Update pantry hours.** Edit the schedules in `index.html` and `get-food.html` (search for `9:00 AM`). Placeholder hours are shown.
2. **Add your street address.** Drop it into `contact.html` where it currently says "Bryan, Texas."
3. **Fill in the stats.** On `index.html` and `our-story.html`, replace the `XX` placeholders (families served, volunteers, pounds of food).
4. **Wire up donation links.** On `donate.html`, replace the three `href="#"` buttons with your Givebutter / Stripe / PayPal URLs. Same for the NINE:37 recurring link.
5. **Wire up the contact form.** `contact.html` currently uses a placeholder `onsubmit` alert. Point the form at Formspree, Netlify Forms, or your preferred handler.

## Optional nice-to-haves

- Replace the `Sponsor logo` placeholder cards on `sponsors.html` with real logos.
- Add a Google Map embed to `contact.html` once the full address is in.
- Drop real pantry/volunteer photos into `assets/images/` and reference them on `index.html` and `our-story.html` if you want more imagery.

## Deploying to GitHub Pages

```bash
# from inside bridge-site/
git init
git add .
git commit -m "Initial site"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

Then in the repo settings: **Pages → Source → Deploy from branch → main → / (root)**.

## Regenerating the secondary pages

If you want to tweak the shared header/footer, edit `build_pages.py` and run `python3 build_pages.py`. It rewrites `our-story.html`, `get-food.html`, `volunteer.html`, `donate.html`, `sponsors.html`, and `contact.html` from a single template. (`index.html` is standalone and untouched by the script.)

## Brand tokens

All colors and fonts live at the top of `assets/css/style.css` as CSS variables:

```css
--terra:  #C8553D;   /* primary warm accent / CTAs */
--navy:   #1E2D48;   /* headlines, nav, structure */
--cream:  #FAF4EC;   /* default page background */
--sand:   #E5D4BC;   /* soft surfaces */
--char:   #1F1F1F;   /* body text */
--white:  #FFFFFF;   /* max-contrast moments */

--ff-display: "Anton";   /* headlines — matches the logo */
--ff-body:    "Inter";   /* body + UI */
--ff-accent:  "Lora";    /* pull quotes, scripture */
```

Change them in one place and every page updates.
