"""Generate secondary pages for The Bridge Ministries site from a shared shell.
Uses hot-linked photos from the existing thebridgeministries.org WordPress site.
"""
from pathlib import Path

SITE = Path(__file__).parent

# ---------- shared photo URLs (from the live WordPress site) ----------
BASE = "https://thebridgeministries.org/wp-content/uploads"
IMG = {
    "logo":      f"{BASE}/2025/03/BridgeMinistries-logo.png",
    "three_vols":    f"{BASE}/2025/04/Three-Volunteers.jpg",
    "pantry_vols_2": f"{BASE}/2025/07/Pantry-Volunteers-2.jpg",
    "pantry_vols_3": f"{BASE}/2025/06/Pantry-Volunteers-3.jpg",
    "parking_vol":   f"{BASE}/2025/07/Parking-Voulunteer.jpg",
    "parking":       f"{BASE}/2025/07/Parking-1.png",
    "two_kids":      f"{BASE}/2025/07/Two-Kids-1.png",
    "shane":         f"{BASE}/2025/07/Shane-1.png",
    "you_matter":    f"{BASE}/2025/07/You-Matter-1.png",
    "aggie":         f"{BASE}/2025/07/Aggie-Yell-Leader-1-1024x768.png",
    "bg_hero":       f"{BASE}/2025/03/BridgeMinistries-bg04.jpg",
    "nine37":        f"{BASE}/2025/07/NINE-37Avada-ImageButton-1.png",
}

HEADER = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700&family=Lora:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>

<header class="site-header">
  <div class="nav">
    <a class="nav-brand" href="index.html" aria-label="The Bridge Ministries home">
      <img src="__LOGO__" alt="The Bridge Ministries" onerror="this.src='assets/images/logo.png'; this.onerror=function(){{this.outerHTML='<span class=&quot;logo-placeholder&quot;>TBM</span>';}};">
      <span class="nav-brand-text">The Bridge<small>Ministries &middot; BCS</small></span>
    </a>
    <ul class="nav-list" role="menubar">
      <li><a href="index.html">Home</a></li>
      <li><a href="our-story.html">Our Story</a></li>
      <li><a href="get-food.html">Get Food</a></li>
      <li><a href="volunteer.html">Volunteer</a></li>
      <li><a href="sponsors.html">Sponsors</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
    <a class="nav-cta" href="donate.html">Donate</a>
    <button class="nav-toggle" aria-expanded="false" aria-label="Open menu" aria-controls="mobile-nav">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
  </div>
  <nav class="nav-mobile" id="mobile-nav" aria-label="Main">
    <a href="index.html">Home</a>
    <a href="our-story.html">Our Story</a>
    <a href="get-food.html">Get Food</a>
    <a href="volunteer.html">Volunteer</a>
    <a href="donate.html">Donate</a>
    <a href="sponsors.html">Sponsors</a>
    <a href="contact.html">Contact</a>
  </nav>
</header>
""".replace("__LOGO__", IMG["logo"])

FOOTER = """
<footer class="site-footer">
  <div class="wrap">
    <div class="grid">
      <div>
        <span class="footer-brand">The Bridge Ministries</span>
        <p class="footer-tag">A community food pantry serving Bryan, College Station, and the Brazos Valley. No cost. No conditions. No explanations needed.</p>
        <div class="socials" aria-label="Follow us">
          <a href="https://www.facebook.com/TheBridgeMin" aria-label="Facebook" target="_blank" rel="noopener"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M13 22v-8h3l.5-4H13V7.5c0-1.2.3-2 2-2h2V2h-3c-3.6 0-5 2.1-5 5v3H6v4h3v8h4z"/></svg></a>
          <a href="http://x.com/the_bridge_min" aria-label="X" target="_blank" rel="noopener"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M18.9 2H22l-7.5 8.6L23 22h-6.6l-5.2-6.8L5 22H2l8-9.2L1.5 2H8l4.7 6.2L18.9 2zm-2.3 18h1.8L7.6 4H5.7l10.9 16z"/></svg></a>
          <a href="https://instragram.com/thebridgeministries/" aria-label="Instagram" target="_blank" rel="noopener"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
        </div>
      </div>
      <div>
        <h4>Visit</h4>
        <ul>
          <li>304 Post Office Street<br>Bryan, TX 77801</li>
          <li><a href="contact.html">See address &amp; map</a></li>
          <li><a href="get-food.html">Pantry hours</a></li>
        </ul>
      </div>
      <div>
        <h4>Give</h4>
        <ul>
          <li><a href="donate.html">One-time gift</a></li>
          <li><a href="donate.html#nine37">NINE:37 monthly</a></li>
          <li><a href="donate.html#food-drives">Host a food drive</a></li>
          <li><a href="sponsors.html">Corporate sponsors</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:+19797046037">(979) 704-6037</a></li>
          <li><a href="contact.html">Send a message</a></li>
          <li><a href="volunteer.html">Volunteer</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>&copy; <span id="y"></span> The Bridge Ministries. All rights reserved.</span>
      <span>A 501(c)(3) nonprofit &middot; EIN 27-2067302</span>
    </div>
  </div>
</footer>

<script src="assets/js/main.js"></script>
<script>document.getElementById('y').textContent = new Date().getFullYear();</script>
</body>
</html>
"""

def img(src, alt, style="width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;box-shadow:var(--shadow-md);"):
    return f'<img src="{src}" alt="{alt}" style="{style}">'

def hero_split(eyebrow, title, lead, img_src, img_alt, actions=""):
    return f"""
<section class="hero hero--split">
  <div class="wrap hero-split-inner">
    <div>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{title}</h1>
      <p class="lead" style="max-width:40rem;">{lead}</p>
      {('<div class="hero-actions">' + actions + '</div>') if actions else ''}
    </div>
    <div class="hero-media">
      {img(img_src, img_alt, "width:100%;max-height:520px;object-fit:cover;border-radius:12px;box-shadow:var(--shadow-md);")}
    </div>
  </div>
</section>
"""

def pair(img_src, img_alt, eyebrow, heading, body, reverse=False, extra=""):
    classes = "pair pair--reverse" if reverse else "pair"
    return f"""
<div class="{classes}">
  <div>
    <p class="eyebrow">{eyebrow}</p>
    <h2>{heading}</h2>
    {body}
    {extra}
  </div>
  <div>{img(img_src, img_alt)}</div>
</div>
"""

def write(fname, title, desc, body):
    html = HEADER.format(title=title, desc=desc) + body + FOOTER
    (SITE / fname).write_text(html, encoding="utf-8")
    print(f"wrote {fname}  ({len(html):,} bytes)")


# ============ OUR STORY ============
write("our-story.html",
      "Our Story — The Bridge Ministries",
      "The history and mission of The Bridge Ministries, a food pantry in Bryan/College Station, Texas.",
      hero_split(
        "About us",
        "Our story",
        "For years, The Bridge Ministries has served Bryan, College Station, and the Brazos Valley as a place where anyone can walk in and walk out with groceries &mdash; no questions, no cost.",
        IMG["three_vols"], "Volunteers at The Bridge Ministries",
      ) + f"""
<section class="section">
  <div class="wrap">

    {pair(
      IMG["pantry_vols_3"], "A warm welcome at the pantry",
      "Our mission",
      "A bridge between need and dignity",
      "<p>We exist so that no neighbor has to choose between groceries and the rent, and so that asking for help never has to feel like a transaction. The Bridge is built on one idea: <strong>help should be easy</strong>.</p>"
      "<blockquote class='quote'>We know that you want to be a confident provider for yourself and your family. The help you need is here &mdash; no cost, no conditions.</blockquote>",
    )}

    {pair(
      IMG["two_kids"], "Families we serve",
      "What we believe",
      "Three principles guide us",
      "<ol><li><strong>Dignity first.</strong> No paperwork, no means testing, no gratitude required. Just groceries and a warm welcome.</li>"
      "<li><strong>Faith in action.</strong> We&rsquo;re rooted in the call of Matthew 9:37 &mdash; <em>&ldquo;The harvest is great, but the workers are few.&rdquo;</em> We show up as those workers, week after week.</li>"
      "<li><strong>Community, not clients.</strong> The people we serve are our neighbors. Everyone who walks through our door belongs here.</li></ol>",
      reverse=True,
    )}

    {pair(
      IMG["aggie"], "Community support",
      "Our community",
      "Bryan / College Station stands with us",
      "<p>We&rsquo;re woven into the fabric of the Brazos Valley &mdash; churches, schools, Aggie volunteers, local businesses, and neighbors who show up for each other.</p>"
      "<p>Every week, dozens of volunteers make the pantry run. Every month, corporate partners help us stock the shelves. And every time a family walks in, they&rsquo;re met by someone in this community who said yes.</p>",
    )}
  </div>
</section>

<section class="section section--navy">
  <div class="wrap">
    <div class="section-header">
      <p class="eyebrow" style="color: var(--sand);">Our reach</p>
      <h2>Feeding the Brazos Valley, week after week</h2>
    </div>
    <div class="stats">
      <div><div class="stat-num">XX</div><div class="stat-label">Families each week</div></div>
      <div><div class="stat-num">XX</div><div class="stat-label">Volunteers on the team</div></div>
      <div><div class="stat-num">XXk</div><div class="stat-label">Pounds of food / year</div></div>
      <div><div class="stat-num">$0</div><div class="stat-label">Always, for every neighbor</div></div>
    </div>
    <p class="text-center mt-2" style="color: rgba(250,244,236,.7); font-size:.85rem;"><em>Replace XX with your real numbers.</em></p>
  </div>
</section>

<section class="band">
  <div class="wrap band-inner">
    <div>
      <h2 class="mb-0" style="color:#fff">Want to be part of it?</h2>
      <p class="mb-0" style="color:rgba(255,255,255,.9);font-size:1.1rem;margin-top:.5rem;">Volunteer, give, or host a food drive.</p>
    </div>
    <a class="btn btn-light" href="volunteer.html">Volunteer</a>
  </div>
</section>
""")


# ============ GET FOOD ============
write("get-food.html",
      "Get Food — The Bridge Ministries",
      "How to receive groceries from The Bridge Ministries food pantry in Bryan/College Station. No appointment needed.",
      hero_split(
        "Need groceries?",
        "Getting help is simple.",
        "No appointment. No paperwork. Just show up during food distribution hours and we&rsquo;ll take care of the rest. We strongly encourage bringing a photo ID, though it isn&rsquo;t required.",
        IMG["you_matter"], "You matter — The Bridge Ministries",
        '<a class="btn btn-primary" href="#hours">See pantry hours</a><a class="btn btn-secondary" href="contact.html">Get directions</a>',
      ) + f"""
<section class="section" id="hours">
  <div class="wrap">
    <div class="grid grid-2" style="align-items:start;">
      <div>
        <p class="eyebrow">When to come</p>
        <h2>Hours</h2>

        <h3 style="color: var(--terra); margin-top: 1.25rem; font-family: var(--ff-display); letter-spacing: 0.02em;">Office Hours</h3>
        <dl class="kv">
          <dt>Monday &ndash; Friday</dt><dd>9:00 AM &ndash; 5:00 PM</dd>
        </dl>

        <h3 style="color: var(--terra); margin-top: 1.75rem; font-family: var(--ff-display); letter-spacing: 0.02em;">Food Distribution</h3>
        <dl class="kv">
          <dt>Tuesday &mdash; Neighbor&rsquo;s Choice</dt><dd>3:00 PM &ndash; 7:00 PM</dd>
          <dt>Thursday &mdash; Drive-Through</dt><dd>5:30 PM &ndash; 7:00 PM</dd>
        </dl>
      </div>
      <div>
        {img(IMG["pantry_vols_2"], "Volunteers ready at the pantry")}
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-header">
      <p class="eyebrow">What to expect</p>
      <h2>Your first visit, step by step</h2>
    </div>

    {pair(
      IMG["parking_vol"], "A volunteer greeting cars",
      "Step 1",
      "Arrive during hours",
      "<p>Pull into the parking lot. A volunteer will wave you in and help you get settled. We strongly encourage bringing a photo ID, though it isn&rsquo;t required.</p>",
    )}

    {pair(
      IMG["pantry_vols_2"], "Pantry volunteers packing groceries",
      "Step 2",
      "Get your groceries",
      "<p>We&rsquo;ll bring you pantry staples, fresh produce, and frozen goods &mdash; enough to feed your family for several days.</p>",
      reverse=True,
    )}

    {pair(
      IMG["two_kids"], "Families leaving with groceries",
      "Step 3",
      "Head home",
      "<p>That&rsquo;s it. No forms, no questions. Come back as often as you need &mdash; we&rsquo;re here every week.</p>",
    )}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-header">
      <p class="eyebrow">FAQ</p>
      <h2>Common questions</h2>
    </div>
    <div class="grid grid-2">
      <div>
        <h3>Do I need to prove I qualify?</h3>
        <p>No. There&rsquo;s no income check, no means testing, and no paperwork. If you&rsquo;re here, you&rsquo;re welcome.</p>
        <h3>Do I need a photo ID?</h3>
        <p>We strongly encourage bringing a photo ID, though it isn&rsquo;t required to receive food.</p>
        <h3>How often can I come?</h3>
        <p>As often as you need during food distribution hours. We&rsquo;re here.</p>
      </div>
      <div>
        <h3>Do I need to bring anything?</h3>
        <p>A photo ID is strongly encouraged but not required. Reusable bags or a box are helpful, too.</p>
        <h3>Can someone pick up for me?</h3>
        <p>Yes &mdash; a family member or friend is welcome to come on your behalf.</p>
      </div>
    </div>
  </div>
</section>
""")


# ============ VOLUNTEER ============
write("volunteer.html",
      "Volunteer — The Bridge Ministries",
      "Volunteer with The Bridge Ministries food pantry. Pack groceries, greet neighbors, help in the parking lot.",
      hero_split(
        "Join the team",
        "Volunteer with us",
        "It takes a village. Volunteers make The Bridge possible &mdash; from greeting neighbors at the door to packing boxes in the back.",
        IMG["parking"], "Volunteer directing traffic at the pantry",
        '<a class="btn btn-primary" href="contact.html">Sign up</a><a class="btn btn-secondary" href="#roles">See the roles</a>',
      ) + f"""
<section class="section" id="roles">
  <div class="wrap">
    <div class="section-header">
      <p class="eyebrow">Ways to serve</p>
      <h2>Roles we need</h2>
    </div>
    <div class="cards">
      <div class="card"><h3>Pantry packers</h3><p>Fill boxes and bags with groceries before each pantry session.</p></div>
      <div class="card"><h3>Greeters</h3><p>Welcome neighbors at the door and make sure no one feels lost on their first visit.</p></div>
      <div class="card"><h3>Parking &amp; logistics</h3><p>Direct traffic, load cars, and keep the flow moving on pantry days.</p></div>
      <div class="card"><h3>Food drive hosts</h3><p>Organize a drive at your school, office, or church. We&rsquo;ll coach you through it.</p></div>
      <div class="card"><h3>Drivers</h3><p>Pick up donations from grocery partners and deliver to the pantry.</p></div>
      <div class="card"><h3>Behind the scenes</h3><p>Social media, data entry, phone calls, photography &mdash; there&rsquo;s a role for every skill set.</p></div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    {pair(
      IMG["shane"], "A volunteer at The Bridge",
      "What to expect",
      "Shifts are short. Training is easy.",
      "<p>Most shifts are 2&ndash;3 hours. We&rsquo;ll pair you with an experienced volunteer for your first time, so you&rsquo;ll never be on your own. Show up in comfortable clothes and closed-toe shoes.</p>"
      "<p>Groups welcome: families, youth groups, employee teams, church small groups &mdash; just give us a heads-up so we can plan.</p>"
      "<a class='btn btn-primary' href='contact.html' style='margin-top:1rem;'>Contact us to volunteer</a>",
    )}
  </div>
</section>

<section class="band">
  <div class="wrap band-inner">
    <div>
      <h2 class="mb-0" style="color:#fff">Can&rsquo;t make it in person?</h2>
      <p class="mb-0" style="color:rgba(255,255,255,.9);font-size:1.1rem;margin-top:.5rem;">Give online &mdash; every dollar buys groceries.</p>
    </div>
    <a class="btn btn-light" href="donate.html">Donate instead</a>
  </div>
</section>
""")


# ============ DONATE ============
write("donate.html",
      "Donate — The Bridge Ministries",
      "Give to The Bridge Ministries. One-time gifts, NINE:37 monthly giving, and hosting a food drive.",
      hero_split(
        "Support the pantry",
        "Give, so the shelves stay stocked.",
        "Every gift &mdash; large or small, one-time or monthly &mdash; goes straight to groceries for families who need them.",
        IMG["nine37"], "NINE:37 — The Bridge Ministries",
      ) + f"""
<section class="section">
  <div class="wrap">
    <nav class="donate-tabs" aria-label="Ways to give">
      <a href="#one-time">One-time gift</a>
      <a href="#nine37">NINE:37 monthly</a>
      <a href="#food-drives">Host a food drive</a>
    </nav>

    <article class="donate-section" id="one-time">
      <p class="eyebrow">One-time gift</p>
      <h2>Give once</h2>
      <p>A one-time gift stocks the pantry this week. Every dollar turns into groceries &mdash; no overhead stories, no glossy mailers.</p>
      <div class="cards" style="margin-top:1.5rem;">
        <div class="card"><h3>$25</h3><p>Feeds a family of four for several days.</p></div>
        <div class="card"><h3>$100</h3><p>Stocks the produce table for a pantry morning.</p></div>
        <div class="card"><h3>$500</h3><p>Keeps frozen meats and dairy flowing for a week.</p></div>
      </div>
      <p class="mt-2"><a class="btn btn-primary" href="#">Give now &rarr;</a> <span class="muted" style="margin-left:.75rem;">Replace this link with your giving platform (Givebutter, Stripe, PayPal, etc.).</span></p>
    </article>

    <article class="donate-section" id="nine37">
      <p class="eyebrow">Monthly giving</p>
      <h2>NINE:37 &mdash; become a monthly partner</h2>
      <blockquote class="quote">&ldquo;The harvest is great, but the workers are few.&rdquo; &mdash; Matthew 9:37</blockquote>
      <p>NINE:37 is our monthly giving circle. Steady, recurring gifts let us plan ahead: to buy in bulk, stock fresh produce, and be ready for any neighbor who walks through the door.</p>
      <p>Members receive an occasional note with stories from the pantry &mdash; no fundraising asks, just updates from the people your gift is feeding.</p>
      <div class="cards" style="margin-top:1.5rem;">
        <div class="card"><h3>$9.37 / mo</h3><p>The entry tier. Small steady gifts add up fast.</p></div>
        <div class="card"><h3>$25 / mo</h3><p>Covers a week of groceries for a family every month.</p></div>
        <div class="card"><h3>$93.70 / mo</h3><p>Sustaining partner &mdash; the backbone of the pantry.</p></div>
      </div>
      <p class="mt-2"><a class="btn btn-primary" href="#">Join NINE:37 &rarr;</a> <span class="muted" style="margin-left:.75rem;">Replace this link with your recurring-gift URL.</span></p>
    </article>

    <article class="donate-section" id="food-drives">
      <p class="eyebrow">Host a drive</p>
      <h2>Host a food drive</h2>
      <p>Churches, schools, offices, and neighborhoods make some of our biggest impact. We&rsquo;ll help you plan a drive that actually moves the needle &mdash; which items to collect, how to promote it, and when to deliver.</p>
      <div class="grid grid-2" style="margin-top:1.5rem;">
        <div>
          <h3>Most needed</h3>
          <ul>
            <li>Peanut butter &amp; jelly</li>
            <li>Canned protein (tuna, chicken)</li>
            <li>Canned vegetables &amp; fruit</li>
            <li>Rice, pasta, and cereal</li>
            <li>Shelf-stable milk</li>
          </ul>
        </div>
        <div>
          <h3>How it works</h3>
          <ol>
            <li>Tell us about your group and timeline.</li>
            <li>We&rsquo;ll send you a printable flyer and list.</li>
            <li>Run your drive &mdash; one week, one month, whatever fits.</li>
            <li>Drop it off at the pantry (or we&rsquo;ll pick up for large hauls).</li>
          </ol>
        </div>
      </div>
      <p class="mt-2"><a class="btn btn-primary" href="contact.html">Start a drive &rarr;</a></p>
    </article>
  </div>
</section>
""")


# ============ SPONSORS ============
write("sponsors.html",
      "Corporate Sponsors — The Bridge Ministries",
      "Corporate sponsorship opportunities with The Bridge Ministries food pantry in Bryan/College Station.",
      hero_split(
        "Partners in the work",
        "Corporate sponsors",
        "Businesses and organizations that stand with The Bridge Ministries make our pantry possible. Their gifts go straight to groceries and their teams show up to serve alongside us.",
        IMG["aggie"], "Corporate and community sponsors",
      ) + """
<section class="section">
  <div class="wrap">
    <div class="section-header">
      <p class="eyebrow">Partner with us</p>
      <h2>Three ways companies plug in</h2>
    </div>
    <div class="cards">
      <div class="card">
        <h3>Annual sponsorship</h3>
        <p>A yearly gift that covers a portion of our operating budget &mdash; named on the website, newsletter, and at major events.</p>
      </div>
      <div class="card">
        <h3>Team volunteer days</h3>
        <p>Bring your team to pack and distribute groceries. A meaningful half-day for employees and a huge lift for the pantry.</p>
      </div>
      <div class="card">
        <h3>In-kind giving</h3>
        <p>Groceries, printing, marketing, logistics &mdash; if your business can donate goods or services, we can put them to work.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-header">
      <p class="eyebrow">Our current sponsors</p>
      <h2>Thank you to the businesses standing with us</h2>
    </div>
    <p class="muted text-center"><em>Replace this block with a logo wall of your current corporate sponsors. A simple grid of logos, each linking to the company&rsquo;s site, works well.</em></p>
    <div class="cards" style="margin-top:1.5rem;">
      <div class="card text-center"><h3 style="margin:0;">Sponsor logo</h3></div>
      <div class="card text-center"><h3 style="margin:0;">Sponsor logo</h3></div>
      <div class="card text-center"><h3 style="margin:0;">Sponsor logo</h3></div>
      <div class="card text-center"><h3 style="margin:0;">Sponsor logo</h3></div>
      <div class="card text-center"><h3 style="margin:0;">Sponsor logo</h3></div>
      <div class="card text-center"><h3 style="margin:0;">Sponsor logo</h3></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap band-inner">
    <div>
      <h2 class="mb-0" style="color:#fff">Ready to sponsor?</h2>
      <p class="mb-0" style="color:rgba(255,255,255,.9);font-size:1.1rem;margin-top:.5rem;">Let&rsquo;s find the right fit for your company.</p>
    </div>
    <a class="btn btn-light" href="contact.html">Start a conversation</a>
  </div>
</section>
""")


# ============ CONTACT ============
write("contact.html",
      "Contact — The Bridge Ministries",
      "Get in touch with The Bridge Ministries food pantry in Bryan/College Station, Texas.",
      hero_split(
        "Reach out",
        "Let&rsquo;s talk.",
        "Questions about getting food, volunteering, donating, or hosting a drive? Drop us a message or call us directly.",
        IMG["pantry_vols_3"], "The Bridge Ministries team",
      ) + f"""
<section class="section">
  <div class="wrap grid grid-2" style="align-items:start;">
    <div>
      <p class="eyebrow">Send a message</p>
      <h2>We&rsquo;ll get back to you</h2>
      <form class="contact" action="#" method="post" onsubmit="event.preventDefault(); alert('Replace this form with your form provider (Formspree, Netlify Forms, etc.).');">
        <div>
          <label for="name">Name</label>
          <input id="name" name="name" type="text" required>
        </div>
        <div>
          <label for="email">Email</label>
          <input id="email" name="email" type="email" required>
        </div>
        <div>
          <label for="topic">I&rsquo;m reaching out about</label>
          <select id="topic" name="topic">
            <option>Volunteering</option>
            <option>Donating</option>
            <option>Hosting a food drive</option>
            <option>Corporate sponsorship</option>
            <option>Receiving food</option>
            <option>Something else</option>
          </select>
        </div>
        <div>
          <label for="message">Your message</label>
          <textarea id="message" name="message" required></textarea>
        </div>
        <button type="submit" class="btn btn-primary">Send message</button>
      </form>
    </div>
    <div>
      <p class="eyebrow">Visit or call</p>
      <h2>Find us</h2>
      <dl class="kv">
        <dt>Phone</dt><dd><a href="tel:+19797046037">(979) 704-6037</a></dd>
        <dt>Visit us</dt><dd><a href="https://www.google.com/maps/search/?api=1&amp;query=304+Post+Office+Street+Bryan+TX+77801" target="_blank" rel="noopener">304 Post Office Street<br>Bryan, TX 77801</a></dd>
        <dt>Mailing address</dt><dd>P.O. Box 3012<br>Bryan, TX 77805</dd>
        <dt>Office hours</dt><dd>Monday &ndash; Friday<br>9:00 AM &ndash; 5:00 PM</dd>
        <dt>Food distribution</dt><dd>Tue &mdash; Neighbor&rsquo;s Choice 3&ndash;7 PM<br>Thu &mdash; Drive-Through 5:30&ndash;7 PM</dd>
      </dl>
      <div style="margin-top: 1.5rem;">
        {img(IMG["pantry_vols_2"], "The Bridge Ministries pantry")}
      </div>
    </div>
  </div>
</section>
""")

print("\nAll pages rebuilt with hot-linked photos.")
