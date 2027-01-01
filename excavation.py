"""The Excavation: standalone sales page for Rob's done-for-you launch build ($897).

Built Dec 29, 2026 as a preview for Rob's review. Not wired into build.py until he approves it.
The free class (Everpitch webinar) sits at the top; the offer letter and the application follow.
"""
import html
from urllib.parse import quote

from salespage import CSS

e = html.escape
SLUG = "excavation"
PRICE = "$897"
WEBINAR_ID = "web_2dce1be8"  # Everpitch: general free training, Jan 1 2027
APPLY_EMAIL = "robcreece@gmail.com"

APPLY_BODY = """Rob, I'd like to apply for The Excavation.

1. What I sell (or want to sell):
2. A link to it, if there is one:
3. About how many I've sold so far:
4. What I've tried that didn't work:
5. When I'd like to go live:
"""


def apply_href():
    return f"mailto:{APPLY_EMAIL}?subject={quote('Excavation application')}&body={quote(APPLY_BODY)}"


FAQ = [
    ("Is this a course?",
     "No. There are no lessons and no homework. You answer my questions, show up to four short calls, and I build the launch."),
    ("Will this make me money?",
     "I can't promise that, and nobody honest can. I promise the work: a full launch built around what your buyers are actually worried about, ready for you to go live. What sells depends on your product, your market and what you do in launch week."),
    ("What if I don't have anything to sell yet?",
     "Then I build the product too. The intake asks where you are, and the plan changes to fit."),
    ("What kind of business does this work for?",
     "Anything you could sell. A course, a book, a digital product, a coaching service, a local business. If it's still an idea, we start there. The digging works the same way."),
    ("How long does it take?",
     "About five weeks from your intake to your launch date. Your launch date needs to be at least five weeks out."),
    ("Do I have to be on camera?",
     "No. The intake asks what you will and won't do. If you won't go on camera, you don't get on-camera scripts. If you have three hours a week, the plan fits in three hours."),
    ("What do I need to run it?",
     "A way to take payments and somewhere to post. If you don't have those yet, you get a setup list matched to how comfortable you are with tech."),
    ("How do I pay?",
     "Apply first. If it's a fit, I send you a payment link and your intake. If it isn't, I'll tell you, and I'll tell you why."),
    ("Who do I ask if I have a question?",
     f"Me. Email {APPLY_EMAIL}."),
]


def render(site):
    apply = e(apply_href())

    def button(label="Apply for The Excavation", note="One or two spots a month"):
        return f'<div class="buy"><a class="btn" href="{apply}">{e(label)}<small>{e(note)}</small></a></div>'

    faq = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in FAQ)

    body = f"""
<main class="letter">
<p class="pre">For anyone with an idea, a skill or a product that should be selling by now</p>
<h1>Your Product Is Probably Fine. <em>Your Buyer Is Lying Awake Over Something Else.</em></h1>
<p class="sub">The Excavation: I find what your buyers are actually worried about, then I build something you can launch around it. The offer, the page, 30 days of posts, the emails and the messages.</p>

<h2>Start With the Free Training</h2>
<p>About seven minutes. The three things every launch needs before it's ready: one buyer, one offer they can say yes to, and your first twenty people.</p>
<div class="class-embed"><script src="https://app.everpitch.co/embed.js" data-webinar="{WEBINAR_ID}"></script></div>

<h2>The Idea in the Drawer</h2>
<p>You've had it for a while. A course. A product. A skill people keep asking you about.</p>
<p>You started once. Maybe twice. Then you hit a wall, and it went back in the drawer.</p>
<p>Or you launched, posted about it, and got three likes. One of them was your aunt.</p>
<p>So you figured the idea must be no good. Or that you're no good at this.</p>
<p>Usually neither one is true.</p>
<p>Usually you're explaining what it is. And the person who should buy it is lying awake over something else, something you never mentioned.</p>
<p class="big">People don't stop for what you made. <span class="hl">They stop when you say the thing that's been keeping them up.</span></p>

<h2>Where I Learned That</h2>
<p>I preach on street corners. Nobody out there asked to hear from me. Most people keep walking.</p>
<p>But say the thing they've been carrying around all day, and they stop.</p>
<p>Selling works the same way. I used it on my own digital product last month. It made fifty-four sales in its first two weeks, and most of those buyers were strangers who found the page and bought.</p>
<p>Now I do it for other people.</p>
{button()}

<h2>What I Build for You</h2>
<ul class="ticks">
<li><strong>The dig.</strong> I find what your buyers say when nobody's selling to them: the complaints, the questions, the exact words.</li>
<li><strong>Your blueprint.</strong> Two pages: who buys, what hurts, what you sell, what it costs and the one message everything hangs on. Nothing gets built until you approve it.</li>
<li><strong>The offer.</strong> What's included, the price and the name. If you don't have a product yet, I build that too.</li>
<li><strong>The sales page.</strong> Finished copy, and a page you can use.</li>
<li><strong>A free lead magnet</strong> that leads people to the offer.</li>
<li><strong>Your emails.</strong> Five welcome emails and five launch emails.</li>
<li><strong>Thirty days of posts</strong> and short video scripts, written to fit what you're willing to do.</li>
<li><strong>Your message scripts.</strong> Openers, follow-ups and answers to the objections your buyers really give.</li>
<li><strong>A setup list</strong> for payments, email and pages, matched to how comfortable you are with tech.</li>
<li><strong>A day-by-day plan for launch week.</strong> One page a day: what to post, who to message, what to check.</li>
</ul>

<h2>How It Works</h2>
<div class="steps">
<div><span>Day 0</span>You apply. If it's a fit, you pay and fill in a 30-minute intake. Messy answers are fine.</div>
<div><span>Week 1</span>I research your buyers. Then we get on a 45-minute kickoff call.</div>
<div><span>Week 2</span>You get your blueprint. We go over it on a 30-minute call, and you approve it.</div>
<div><span>Weeks 3 and 4</span>I build everything. You send one list of changes, and I make them.</div>
<div><span>Launch week</span>A 45-minute handover call, you go live, and a 20-minute check-in mid-week.</div>
</div>
<p>Calls are on Google Meet: Tuesday and Thursday 1 to 3 PM, or Monday to Friday 7 to 9 PM, Central time. You get one round of changes on the blueprint and one on the finished build.</p>

<h2>This Isn't for Everybody</h2>
<ul class="nos">
<li>You want someone to promise you sales. I won't.</li>
<li>You want a course to study. This isn't one.</li>
<li>You want to launch next week. It takes about five weeks.</li>
<li>You won't do anything in launch week. The plan only works if you post and message people.</li>
</ul>

<div class="offer">
<div class="name">The Excavation</div>
<div class="price">{PRICE}</div>
<p>One done-for-you launch. Four calls. About five weeks.</p>
<p>I take one or two a month, because I build every piece myself.</p>
<p class="why"><strong>The honest part:</strong> I can't promise you sales. I promise the work, built around what your buyers are lying awake over, ready for you to go live.</p>
{button("Apply for The Excavation", "I read every application myself")}
</div>

<h2>Quick Answers</h2>
<div class="faq">{faq}</div>

<div class="sig"><img src="/assets/rob.jpg" alt="Rob Reece"><div><b>Rob Reece</b><span>I find the words that make your people stop</span></div></div>

<div class="ps">
<p><strong>P.S.</strong> Not ready yet? Watch the free training at the top and write down your one buyer tonight. It costs you nothing.</p>
<p><strong>P.P.S.</strong> What have you got that should be selling and isn't? Tell me in your application.</p>
</div>
{button()}
</main>
<p class="legal">&copy; 2026 5 Solas Marketing. Rob Reece. Results vary, and this service does not guarantee sales or income.<br>
<a href="/refunds/">Refund Policy</a> &middot; <a href="/terms/">Terms</a> &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/earnings-disclaimer/">Earnings Disclaimer</a> &middot; <a href="/contact/">Contact</a></p>
"""
    title = "The Excavation: Rob Reece Builds Your Whole Launch"
    desc = "A done-for-you launch for anyone with something good that isn't selling. Buyer research, the offer, the page, 30 days of posts, emails and message scripts. $897."
    extra = (".class-embed{margin:8px 0 34px;min-height:120px}"
             ".steps{display:grid;gap:12px;margin:6px 0 22px}"
             ".steps div{background:#fff;border-left:5px solid var(--blood);padding:14px 18px;font-size:18px;line-height:1.5}"
             ".steps span{display:block;font-family:'Oswald',Impact,sans-serif;font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--blood);margin-bottom:4px}"
             "body{background:#DCCFB6}.letter{box-shadow:0 0 40px rgba(60,40,20,.18)}"
             ".offer p.why{color:var(--text);font-size:18px;margin:14px auto 0;max-width:520px}")
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="{site['domain']}/{SLUG}/">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{site['domain']}/{SLUG}/"><meta property="og:image" content="{site['domain']}/assets/rob.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>{CSS}{extra}</style>
</head><body>{body}</body></html>"""


def build(dist, site):
    d = dist / SLUG
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(render(site))


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path
    root = Path(__file__).parent
    site = json.loads((root / "pages.json").read_text())["site"]
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "preview-excavation.html"
    out.write_text(render(site))
    print(out)
