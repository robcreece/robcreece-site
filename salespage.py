"""Standalone, distraction-free sales letter for PDF Profits.

No site menu, no marquee, no footer navigation. One offer, one checkout.
Replaces the /pdf-profits/ sales page (approved by Rob Dec 3); /pdf/ serves the same page.
"""
import html
from urllib.parse import quote

e = html.escape
SLUG_OUT = "pdf-profits"  # canonical address; /pdf/ is a short alias


def checkout_url(o, site):
    r = f"{site.get('checkout_return_base', site['domain'])}" + (o.get("return_path") or f"/welcome/{o['welcome_token']}/")
    return f"https://checkout.dodopayments.com/buy/{o['product_id']}?quantity=1&redirect_url={quote(r, safe='')}"


CSS = """
:root{--ink:#0B0908;--ink2:#17120E;--paper:#F6F0E3;--paper2:#EDE3CD;--text:#1C1713;--soft:#5B5046;--blood:#7A1E14;--ember:#A8281A;--rope:#B8864A;--hl:#F3DC8A}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--ink);color:var(--text);font:20px/1.65 'EB Garamond',Georgia,serif;-webkit-font-smoothing:antialiased}
.letter{max-width:760px;margin:0 auto;background:var(--paper);padding:56px 56px 40px;box-shadow:0 0 60px rgba(0,0,0,.5)}
@media(max-width:700px){body{font-size:19px}.letter{padding:34px 22px 28px}}
.pre{font-family:'Oswald',Impact,sans-serif;font-weight:600;text-transform:uppercase;letter-spacing:.18em;font-size:13px;color:var(--blood);text-align:center;margin-bottom:18px}
h1{font-family:'Oswald',Impact,sans-serif;font-weight:700;font-size:clamp(32px,5.4vw,50px);line-height:1.08;text-align:center;color:var(--ink);letter-spacing:.005em;margin-bottom:20px}
h1 em{font-style:normal;color:var(--blood)}
.sub{font-size:clamp(20px,2.6vw,24px);line-height:1.45;text-align:center;color:var(--soft);font-style:italic;max-width:620px;margin:0 auto 30px}
h2{font-family:'Oswald',Impact,sans-serif;font-weight:700;font-size:clamp(25px,3.6vw,32px);line-height:1.15;color:var(--blood);text-align:center;margin:46px 0 18px}
p{margin:0 0 18px}
strong{color:var(--ink)}
.hl{background:linear-gradient(transparent 55%,var(--hl) 55%);padding:0 2px}
.big{font-size:1.12em;font-weight:600;color:var(--ink)}
ul.ticks{list-style:none;margin:6px 0 22px}
ul.ticks li{position:relative;padding-left:34px;margin-bottom:14px}
ul.ticks li:before{content:"\\2714";position:absolute;left:4px;top:0;color:var(--blood);font-weight:700}
ul.nos{list-style:none;margin:6px 0 22px}
ul.nos li{position:relative;padding-left:34px;margin-bottom:12px}
ul.nos li:before{content:"\\2716";position:absolute;left:5px;top:0;color:var(--soft)}
.cover{width:190px;height:250px;margin:0 auto 30px;background:var(--ink);color:#EEE4D1;border-left:10px solid var(--blood);box-shadow:8px 10px 0 rgba(0,0,0,.18);display:flex;flex-direction:column;justify-content:space-between;padding:22px 18px;text-align:left}
.cover b{font-family:'Oswald',Impact,sans-serif;font-size:34px;line-height:1;text-transform:uppercase;letter-spacing:.02em}
.cover small{font-size:13px;line-height:1.35;color:#C8B896}
.cover i{font-family:'Oswald',Impact,sans-serif;font-style:normal;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--rope)}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:8px 0 24px}
@media(max-width:600px){.compare{grid-template-columns:1fr}}
.compare div{border:2px solid var(--paper2);background:#fff;padding:16px 18px;font-size:18px;line-height:1.45}
.compare div.good{border-color:var(--blood)}
.compare span{display:block;font-family:'Oswald',Impact,sans-serif;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
.compare .good span{color:var(--blood)}
.buy{text-align:center;margin:30px 0 34px}
.btn{display:inline-block;width:100%;max-width:520px;background:var(--blood);color:#fff;font-family:'Oswald',Impact,sans-serif;font-weight:700;font-size:clamp(20px,3vw,25px);text-transform:uppercase;letter-spacing:.06em;text-decoration:none;padding:20px 24px;border-radius:6px;border-bottom:5px solid #4A110A;box-shadow:0 6px 18px rgba(122,30,20,.28);transition:background .2s,transform .1s}
.btn:hover{background:var(--ember)}
.btn:active{transform:translateY(2px);border-bottom-width:3px}
.btn small{display:block;font-family:'EB Garamond',Georgia,serif;font-weight:400;font-size:15px;letter-spacing:0;text-transform:none;opacity:.9;margin-top:4px}
.under{display:block;font-size:15px;color:var(--soft);margin-top:10px}
.offer{border:3px dashed var(--blood);background:#fff;padding:30px 26px;margin:40px 0 30px;text-align:center}
.offer .name{font-family:'Oswald',Impact,sans-serif;font-weight:700;text-transform:uppercase;font-size:24px;color:var(--ink)}
.offer .price{font-family:'Oswald',Impact,sans-serif;font-weight:700;font-size:64px;line-height:1;color:var(--blood);margin:10px 0 6px}
.offer p{font-size:18px;color:var(--soft);margin-bottom:6px}
.offer .buy{margin:22px 0 0}
.guar{display:flex;gap:20px;align-items:center;background:var(--paper2);padding:24px;margin:0 0 30px}
.seal{flex:0 0 96px;height:96px;border-radius:50%;background:var(--blood);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'Oswald',Impact,sans-serif;text-transform:uppercase;text-align:center;line-height:1;box-shadow:0 0 0 4px var(--paper2),0 0 0 6px var(--blood)}
.seal b{font-size:30px}.seal small{font-size:11px;letter-spacing:.12em;margin-top:3px}
.guar p{margin:0;font-size:18px}
@media(max-width:560px){.guar{flex-direction:column;text-align:center}}
.faq h3{font-family:'Oswald',Impact,sans-serif;font-weight:600;font-size:21px;color:var(--ink);margin:22px 0 6px}
.faq p{font-size:19px}
.sig{display:flex;gap:16px;align-items:center;margin:34px 0 24px}
.sig img{width:68px;height:68px;border-radius:50%;object-fit:cover;filter:grayscale(.2)}
.sig b{font-family:'Oswald',Impact,sans-serif;font-size:22px;text-transform:uppercase;letter-spacing:.04em;color:var(--ink);display:block;line-height:1.1}
.sig span{font-size:16px;color:var(--soft)}
.ps{border-top:1px solid var(--paper2);padding-top:22px}
.legal{max-width:760px;margin:0 auto;padding:22px 20px 40px;text-align:center;font:13px/1.6 Georgia,serif;color:#8a7d6c}
.legal a{color:#8a7d6c}
"""


def render(o, site):
    buy = e(checkout_url(o, site))
    price = e(o["price"])

    def button(label="Yes, I Want PDF Profits for $7", note="One-time payment. Instant access."):
        return f'<div class="buy"><a class="btn" href="{buy}">{e(label)}<small>{e(note)}</small></a></div>'

    guarantee = e(o["guarantee"])
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in o.get("faq", [])) + (
        "<h3>How do I get it?</h3><p>Right after checkout you land on your own page with the full guide, "
        "the copy-and-paste prompts and a PDF download. Dodo also emails you the link so you can come back to it.</p>")

    body = f"""
<main class="letter">
<p class="pre">For the beginner who still hasn't made a first sale online</p>
<h1>People Pay $7 for Stuff They Could Google for Free. <em>Here's How to Be the One Selling It.</em></h1>
<p class="sub">{e(o['sub'])}</p>
<div class="cover" aria-hidden="true"><i>Rob Reece</i><b>PDF<br>Profits</b><small>Pick it. Build it with AI. List it for $7.</small></div>
{button()}

<p>You've watched the videos. You've grabbed the freebies. You've got a folder of screenshots called "business ideas."</p>
<p>And you still haven't sold a single thing online.</p>
<p>Not because you're lazy. Because every guru says you need a funnel, a course, a membership and a "personal brand" before you're allowed to sell a $7 anything.</p>
<p>Here's the backwards part nobody says out loud:</p>
<p class="big">People don't pay for information. <span class="hl">They pay for organization.</span></p>
<p>Almost everything is free somewhere. Meal plans. Budget tips. Puppy training. Cold email templates. It's all on YouTube, buried in a 47-minute video with a nine-minute sponsor read.</p>
<p>And people still hand over $7 for a clean PDF that puts the useful parts in order and tells them what to do tonight.</p>
<p>That's the whole business. Find what people already search for. Organize it better than the free stuff does. Sell it small.</p>
<h2>No Followers? Start There.</h2>
<p>"I don't have an audience" is the number one reason people never start. Here's the backwards part: the product is what gets you the audience.</p>
<p>Your buyers are already asking questions every day, in Facebook groups, under YouTube videos and in the comments on this week's news. Answer them in plain words, five times a day. Give one free page of your PDF to anyone who comments a keyword. That's how followers turn into leads, and leads turn into $7 sales.</p>
<p>PDF Profits shows you how to make the PDF <em>and</em> how to get it seen, with no ads.</p>

<h2>You Don't Have to Be the Top Expert</h2>
<p>You have to be the person who did the sorting. Who put the steps in order, added what they know, and made it usable in 30 minutes.</p>
<p>A checklist beats a 100-page book. A step-by-step guide beats ten videos. A fill-in template beats a blank page. That's what buyers pay for, and that's what PDF Profits shows you how to make.</p>

<h2>Here's What That Looks Like</h2>
<p>Most beginners make a decent PDF, then list it like this:</p>
<div class="compare">
<div><span>What most people list</span>Dog Training PDF</div>
<div class="good"><span>What the guide shows you to list</span>Train Your Puppy to Stop Biting in 14 Days (No Yelling): PDF Guide + Daily Tracker</div>
</div>
<p>Same information. The first one sells a file. The second one sells the biting stopping.</p>
<p>That's one page of the guide. Here's the rest.</p>
{button()}

<h2>What's Inside PDF Profits</h2>
<ul class="ticks">
<li><strong>The four-test topic check.</strong> Pick a PDF people already buy, so you don't spend a weekend on something nobody wants.</li>
<li><strong>The five-minute demand check</strong> on Etsy and Gumroad, plus the one place buyers tell you what to put in yours (hint: the 3-star reviews).</li>
<li><strong>How to gather raw material without copying anyone,</strong> and the exact line not to cross, so the product is yours to sell.</li>
<li><strong>Six copy-and-paste AI prompts</strong> that work in free ChatGPT, Claude or Gemini: notes into a PDF, the do-it-now template, your sales page, 15 topic ideas in your niche, a full day of posts from your buyers' own questions, and this week's news turned into posts.</li>
<li><strong>The ten-minute design pass</strong> that makes a PDF look worth paying for, with free Canva, Gamma or Google Docs.</li>
<li><strong>How to price and list it</strong> like a result, not a file, and where to sell it.</li>
<li><strong>Four ways to get your first sales without ads:</strong> short videos, groups, your own profile and a free sampler.</li>
<li><strong>The Facebook and YouTube system for getting followers and leads from zero.</strong> Find the questions your market already asks, in their exact words. Write every post from three angles: the problem, who they are, and who they want to become. Turn this week's news into threads people actually read.</li>
<li><strong>The 5-posts-a-day schedule</strong> that takes about 45 minutes, because every idea gets used more than once: text posts, threads, Reels, YouTube Shorts and one long YouTube video a week.</li>
<li><strong>The comment-to-DM steps</strong> that turn a follower into a lead and a lead into a buyer, plus the 30-minute daily routine that gets strangers to find you.</li>
<li><strong>The 30-day plan for three PDFs and a $27 bundle,</strong> one day at a time, so you always know what to do tomorrow.</li>
</ul>

<h2>All You Need</h2>
<ul class="ticks">
{''.join(f'<li>{e(x)}</li>' for x in o['needs'])}
</ul>
<p>No funnel software. No ad budget. No webinar. No list of 10,000 people.</p>

<h2>Who This Is Not For</h2>
<ul class="nos">
{''.join(f'<li>{e(x)}</li>' for x in o['not_for'])}
</ul>

<h2>My Honest Pitch</h2>
<p>I'm not going to tell you this makes you rich. I don't know your niche, your effort or your market, and anybody who says they do is selling you something bigger than a $7 PDF.</p>
<p>Here's what I can tell you. For {price} you get the method, the prompts and a plan, and by Day 3 of that plan you'll have a product listed for sale or know exactly which step you're stuck on.</p>
<p>That's less than the lunch you'll eat while you read it.</p>

<div class="offer">
<div class="name">PDF Profits</div>
<div class="price">{price}</div>
<p>One-time payment. No subscription.</p>
<p>The full guide, the six prompts, the Facebook and YouTube posting system and the 30-day plan, on your own page and as a PDF.</p>
{button("Get Instant Access for $7", "Secure checkout by Dodo Payments")}
</div>

<div class="guar"><div class="seal"><b>30</b><small>Day<br>Guarantee</small></div><p>{guarantee}</p></div>

<h2>Quick Answers</h2>
<div class="faq">{faq}</div>

{button()}

<div class="sig"><img src="/assets/rob.jpg" alt="Rob Reece"><div><b>Rob Reece</b><span>Helping broke beginners get their first online sale</span></div></div>

<div class="ps">
<p><strong>P.S.</strong> If you skimmed to the bottom, here's the whole thing in three lines. People pay for organized help. The tools to make it are free. The guide is {price}, and if it isn't useful you get your money back.</p>
</div>
{button("Yes, I Want PDF Profits for $7", "30-day money-back guarantee")}
</main>
<p class="legal">&copy; 2026 5 Solas Marketing. Rob Reece. Checkout is handled by Dodo Payments. {e(o.get('foot', ''))}<br>
<a href="/refunds/">Refund Policy</a> &middot; <a href="/terms/">Terms</a> &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/earnings-disclaimer/">Earnings Disclaimer</a> &middot; <a href="/contact/">Contact</a></p>
"""
    title = "PDF Profits: Turn What People Already Search For Into $7 PDFs"
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(o['sub'])}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="{site['domain']}/{SLUG_OUT}/">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(o['sub'])}"><meta property="og:type" content="website"><meta property="og:url" content="{site['domain']}/{SLUG_OUT}/"><meta property="og:image" content="{site['domain']}/assets/rob.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>{CSS}body{{background:#DCCFB6}}.letter{{box-shadow:0 0 40px rgba(60,40,20,.18)}}</style>
</head><body>{body}</body></html>"""


def build(dist, offers, site):
    o = next((x for x in offers if x["slug"] == "pdf-profits"), None)
    if not o:
        return
    page = render(o, site)
    for slug in (SLUG_OUT, "pdf"):
        d = dist / slug
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page)
