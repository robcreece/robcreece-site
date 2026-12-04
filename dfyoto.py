"""Thank-you + one-time offer page shown right after the $7 PDF Profits checkout.

Test funnel (Dec 2026): $7 PDF Profits -> this page -> $197 "Your First PDF, Built For You".
Yes -> Dodo checkout for the $197 product, which returns the buyer to the 360Onboard
onboarding flow (intake + delivery date). No -> the PDF Profits delivery page.
Noindex, unguessable path, not linked anywhere public.
"""
import html
from urllib.parse import quote

import salespage

e = html.escape

TOKEN = "e37dfab22fe60477ad75"          # page lives at /next/<TOKEN>/
DFY_PRODUCT = "pdt_0NtLGGbGnuT1SYceR8GqP"  # $197 Your First PDF, Built For You
ONBOARD_URL = "https://app.360onboard.com/c/p_0ab82ad5cac34c57"
SPOTS_PER_WEEK = 50

EXTRA_CSS = """
.topbar{background:var(--ink2);color:#EEE4D1;text-align:center;font:17px/1.5 'EB Garamond',Georgia,serif;padding:14px 18px}
.topbar a{color:var(--hl);font-weight:600}
.skip{text-align:center;margin:-12px 0 30px;font-size:17px}
.skip a{color:var(--soft)}
"""


def path():
    return f"/next/{TOKEN}/"


def render(o, site):
    guide = f"/welcome/{o['welcome_token']}/"
    buy = e(f"https://checkout.dodopayments.com/buy/{DFY_PRODUCT}?quantity=1&redirect_url={quote(ONBOARD_URL, safe='')}")

    def button(label="Yes, build my PDF for $197", note="One-time payment. You pick the delivery date."):
        return f'<div class="buy"><a class="btn" href="{buy}">{e(label)}<small>{e(note)}</small></a></div>'

    skip = f'<p class="skip"><a href="{e(guide)}">No thanks, I\'ll build it myself. Take me to my guide.</a></p>'
    body = f"""
<div class="topbar">Your order went through. Your PDF Profits guide is ready: <a href="{e(guide)}">open it here</a>. Dodo emailed you the link too.</div>
<main class="letter">
<p class="pre">Wait. One thing before you go read it.</p>
<h1>You Just Bought the How-To. <em>Want Me to Just Build the Thing?</em></h1>
<p>Thanks for grabbing PDF Profits. It shows you how to turn what people already search for into a small PDF that sells. Read it tonight and you'll know the whole method.</p>
<p>Here's the honest part. Most people who buy a guide like this never finish the PDF.</p>
<p>Not because it's hard. Because evenings disappear. Kids, work, dinner, and the notes sit in a folder called "someday."</p>
<p>So here's a one-time offer you'll only see on this page:</p>
<p class="big" style="text-align:center"><span class="hl">I'll build your first PDF for you. $197.</span></p>
<p>You answer one form, about 20 minutes, no calls. You pick your delivery date. On that date you get:</p>
<ul class="ticks">
<li><strong>Your finished PDF</strong> with your name on it, written from what you know</li>
<li><strong>The do-it-now piece:</strong> a checklist, template, tracker or planner</li>
<li><strong>A cover plus 3 mockup images</strong> for your listing and posts</li>
<li><strong>Your sales page copy</strong> and an Etsy or Gumroad listing</li>
<li><strong>A price recommendation</strong></li>
<li><strong>3 Facebook posts and DM scripts</strong> to start selling it</li>
<li><strong>A click-by-click upload guide</strong></li>
<li><strong>One round of changes</strong></li>
</ul>
<p>You bring what you know. I do the sorting, the writing and the making it look worth paying for.</p>
{button()}
{skip}
<h2>What It's Not</h2>
<p>A promise of sales. I build the product and hand you the selling kit. Getting it in front of people is still your job, and the guide you just bought shows you how.</p>
<h2>Why It's Limited</h2>
<p>I build every one by hand, so I cap it at {SPOTS_PER_WEEK} a week. When a week fills up, the next open date is the following week.</p>
<div class="offer">
<div class="name">Your First PDF, Built For You</div>
<div class="price">$197</div>
<p>One-time payment. No subscription.</p>
<p>Answer one form. Pick your date. Get the finished product and the selling kit.</p>
{button("Yes, Build My PDF", "Secure checkout by Dodo Payments")}
</div>
<div class="guar"><div class="seal"><b>On</b><small>Time or<br>Refund</small></div><p>If I haven't delivered by your date, you get every dollar back. If I can't take your topic (for example medical, legal, or anything I'd have to make up), I'll tell you within 48 hours and refund you. Questions? Email robcreece@gmail.com.</p></div>
{skip}
<div class="sig"><img src="/assets/rob.jpg" alt="Rob Reece"><div><b>Rob Reece</b><span>Helping broke beginners get their first online sale</span></div></div>
</main>
<p class="legal">&copy; 2026 5 Solas Marketing. Rob Reece. Checkout is handled by Dodo Payments. No income or sales are guaranteed.<br>
<a href="/refunds/">Refund Policy</a> &middot; <a href="/terms/">Terms</a> &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/earnings-disclaimer/">Earnings Disclaimer</a> &middot; <a href="/contact/">Contact</a></p>
"""
    title = "Your order is in: one more thing | Rob Reece"
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="robots" content="noindex,nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>{salespage.CSS}{EXTRA_CSS}</style>
</head><body>{body}</body></html>"""


def build(dist, offers, site):
    o = next((x for x in offers if x["slug"] == "pdf-profits"), None)
    if not o:
        return
    d = dist / "next" / TOKEN
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(render(o, site))
