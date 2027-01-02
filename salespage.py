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

<p>On March 19th my phone would not shut up.</p>
<p>Buzz. "Sale notification." Buzz. Another one. Seven by the end of the day.</p>
<figure class="proof"><img src="/assets/proof-sales.jpg" alt="Four ThriveCart sale notifications dated March 19, each for a $7.00 payment" width="900" height="776" loading="lazy"><figcaption>March 19th. Four of that day's seven.</figcaption></figure>
<p>Seven orders. Most of them seven bucks.</p>
<p>Go ahead and laugh. Seven-dollar sales won't buy a Lambo. At my house they barely cover pizza night. I've got six kids still at home.</p>
<p>But look at what didn't happen that day.</p>
<p>I didn't run a webinar. I didn't get on one sales call. I didn't spend a dime on ads. I've never gotten a paid ad to work in my life. I sold a small PDF with free posts, and strangers paid for it. That was it.</p>
<p>Meanwhile...</p>
<p>You've watched the videos. You've grabbed the freebies. You've got a folder of screenshots called "business ideas."</p>
<p>And you still haven't sold a single thing online.</p>
<p>Not because you're lazy. Because every guru says you need a funnel, a course, a membership and a "personal brand" before you're allowed to sell a $7 anything.</p>
<p>Here's the backwards part nobody says out loud:</p>
<p class="big">People don't pay for information. <span class="hl">They pay for organization.</span></p>
<p>Almost everything is free somewhere. Meal plans. Budget tips. Puppy training. Cold email templates. It's all on YouTube, buried in a 47-minute video with a nine-minute sponsor read.</p>
<p>And people still hand over $7 for a clean PDF that puts the useful parts in order and tells them what to do tonight.</p>
<p>Which leaves two questions.</p>
<p>Which PDF? Pick wrong and you burn a weekend building something nobody wants.</p>
<p>And how does anybody find it when you've got no followers?</p>
<p>The guide answers both.</p>

<h2>No Followers? Good.</h2>
<p>"I don't have an audience" is the number one reason people never start. You don't need one to start. You need a PDF worth posting about.</p>
<p>Facebook now shows posts to people who have never heard of you. Write the right kind of post and strangers find it. One I wrote this way pulled 198 comments and 64,000 views in its first two days.</p>
<figure class="proof"><img src="/assets/proof-post.jpg" alt="A Facebook post by Rob Reece with the text blurred, showing 77 likes, 198 comments, 25 shares and 64K views after two days" width="900" height="508" loading="lazy"><figcaption>Topic blurred. The numbers aren't.</figcaption></figure>
<p>The guide shows you what kind of post that is. It shows you where to get the words for it (you don't write them, your buyers already did). And it shows you what to say when a stranger comments.</p>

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
<li><strong>Four tests a topic must pass before you build anything.</strong> Fail one and you've made a PDF for nobody. <span class="pg">(Page 1)</span></li>
<li><strong>The one place buyers tell you, in writing, exactly what to put in your PDF.</strong> It's not the 5-star reviews, and almost nobody reads it. <span class="pg">(Page 2)</span></li>
<li><strong>The line you can't cross when you use other people's material.</strong> Cross it and the product isn't yours to sell. <span class="pg">(Page 2)</span></li>
<li><strong>The ten-minute design pass</strong> that makes a PDF look worth paying for, using free tools. <span class="pg">(Page 3)</span></li>
<li><strong>Why "Dog Training PDF" dies on the shelf</strong> while the same file with a different name sells, and how to name yours. <span class="pg">(Page 4)</span></li>
<li><strong>Where to find the exact words your buyers use,</strong> for free, so your posts sound like the inside of their head. <span class="pg">(Page 5)</span></li>
<li><strong>The three angles to write any post from.</strong> Most people only use the first one, which is why their posts sound like everybody else's. <span class="pg">(Page 6)</span></li>
<li><strong>How to turn this week's news into a post people read all the way down,</strong> without becoming a news guy. <span class="pg">(Page 6)</span></li>
<li><strong>How to post 5 times a day without writing 5 things.</strong> Most people quit posting because they do this part backwards. <span class="pg">(Page 7)</span></li>
<li><strong>What to say when a stranger comments,</strong> word for word, and the one follow-up to send before you leave them alone. <span class="pg">(Page 8)</span></li>
<li><strong>The 30-day plan for three PDFs and a bundle,</strong> one day at a time, so you always know what to do tomorrow. <span class="pg">(Page 9)</span></li>
<li><strong>Six copy-and-paste AI prompts</strong> for free ChatGPT, Claude or Gemini. They turn your notes into the PDF, the sales page and a full day of posts. <span class="pg">(Pages 9 to 11)</span></li>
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

<h2>Three Days From Now</h2>
<p>Picture the third night. The house is finally quiet.</p>
<p>Your first PDF is live. It has a name that sells the result, not the file. You know people pay for that topic, because you checked before you built a thing.</p>
<p>You posted about it once today. And when someone comments, you won't freeze. What to say is written out for you on page 8.</p>
<p class="big">You're not the person with the screenshot folder anymore. <span class="hl">You're the person with something for sale.</span></p>
<p>Now the honest part.</p>
<p>It's {price}.</p>
<p>It won't make you rich. It's a $7 guide about making $7 PDFs. March 19th was my day, not a promise about yours. What you sell depends on your topic, your effort and your market.</p>
<p>Here's what I will say. Follow the plan, and your first PDF is listed for sale by Day 3. If it isn't, you'll know exactly which step stopped you, and the guarantee has you covered.</p>
<p>Most people who've been "researching" for a year can't say either one.</p>

<div class="offer">
<div class="name">PDF Profits</div>
<div class="price">{price}</div>
<p>One-time payment. No subscription.</p>
<p>The full guide, the six prompts, the Facebook and YouTube posting system and the 30-day plan, on your own page and as a PDF.</p>
<p class="why"><strong>Why only $7?</strong> Because it's the same price you'll charge for yours. If a $7 PDF can't sell you, I've got no business telling you yours will sell.</p>
{button("Get Instant Access for $7", "Secure checkout by Dodo Payments")}
</div>

<div class="guar"><div class="seal"><b>30</b><small>Day<br>Guarantee</small></div><p>{guarantee}</p></div>

<h2>Quick Answers</h2>
<div class="faq">{faq}</div>

{button()}

<div class="sig"><img src="/assets/rob.jpg" alt="Rob Reece"><div><b>Rob Reece</b><span>Helping broke beginners get their first online sale</span></div></div>

<div class="ps">
<p><strong>P.S.</strong> Remember the one place buyers tell you, in writing, exactly what to put in your PDF? It's free. It takes five minutes to check. Most sellers never look there. It's on page 2.</p>
<p><strong>P.P.S.</strong> You can keep researching. A year from now the screenshot folder will be bigger, and you'll still be at zero sales. Or you can have your first PDF listed by Day 3. Your call.</p>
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
<style>{CSS}body{{background:#DCCFB6}}.letter{{box-shadow:0 0 40px rgba(60,40,20,.18)}}.proof{{margin:30px auto;max-width:460px}}.proof img{{display:block;width:100%;height:auto;border-radius:10px;border:1px solid #d8cdb8;box-shadow:0 6px 22px rgba(60,40,20,.18)}}.proof figcaption{{text-align:center;font-style:italic;font-size:16px;color:#7a6e5e;margin-top:10px}}.pg{{color:#7a6e5e;font-style:italic;white-space:nowrap}}.offer p.why{{color:var(--text);font-size:18px;margin:14px auto 0;max-width:520px}}</style>
</head><body>{body}<script>
(function(){{var q=new URLSearchParams(location.search),s=q.get("src")||q.get("utm_source")||"";
if(!s&&document.referrer){{try{{var h=new URL(document.referrer).hostname;if(h&&h!==location.hostname)s="ref-"+h}}catch(x){{}}}}
s=s.toLowerCase().replace(/[^a-z0-9._-]/g,"").slice(0,60);if(!s)return;
document.querySelectorAll("a.btn").forEach(function(a){{a.href+="&metadata_source="+encodeURIComponent(s)}})}})();
</script></body></html>"""


def build(dist, offers, site):
    o = next((x for x in offers if x["slug"] == "pdf-profits"), None)
    if not o:
        return
    page = render(o, site)
    for slug in (SLUG_OUT, "pdf"):
        d = dist / slug
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page)
