"""PDF Profits: one source for the welcome page (HTML) and the PDF."""
import html
from pathlib import Path

e = html.escape

TITLE = "PDF Profits"
SUB = "Turn what people already search for into small paid PDFs. Your first one listed in 24 hours. Three of them in 30 days."

P1 = """You are an expert teacher and editor. Turn my notes below into a short, premium PDF guide that solves ONE problem for a beginner.

Who it's for: [WHO]
The one problem it solves: [PROBLEM]
The outcome they get: [OUTCOME]

Rules:
- 3 to 6 pages. Plain words. Short paragraphs.
- Open with who this is for and what they'll have when they finish.
- Steps in order, numbered, each with one example.
- Add the common mistakes and how to avoid them.
- End with a one-page checklist they can tick off.
- Use my own experience below where it fits. Don't invent stories, numbers or results.
- Write it in your own words. Don't copy sentences from the notes.

My experience and opinions: [YOUR 3 TO 5 BULLETS]

My notes:
[PASTE YOUR NOTES OR SUMMARIES HERE]"""

P2 = """Read the guide below. Then write the "do it now" piece that goes with it: a [TEMPLATE / CHECKLIST / FILL-IN SCRIPT / PLANNER].

It must:
- Be usable in the next 10 minutes without rereading the guide
- Have blanks or boxes the buyer fills in
- Fit on one or two pages

Guide:
[PASTE YOUR GUIDE]"""

P3 = """Read the PDF guide below and write a one-page sales page for it.

Include:
- A headline that names the problem and the outcome
- One short paragraph that calls out where the buyer is stuck
- 3 to 5 bullets: what they get, each with why it matters
- Who it's for and who it's not for
- The price ($7, one time) and a button line
- A short, honest guarantee line

Rules: plain, punchy, conversational. No income claims. No fake countdowns. No fake scarcity. No testimonials I didn't give you.

Guide:
[PASTE YOUR GUIDE]"""

P4 = """Give me 15 ideas for small PDF guides in the niche [NICHE].
For each one: the one problem it solves, who has it, the "do it now" piece (template, checklist or script), and a title in this format:
[Number] [Thing they get] for [Who] who [Pain].
Only include problems people already ask about online."""

P5 = """My PDF helps [WHO] with [PROBLEM]. My comment keyword is [KEYWORD].
Here are questions my buyers asked, in their exact words: [PASTE 5 QUESTIONS FROM YOUR BANK]

For each question, write:
1. Three Facebook post openers: one from the problem (what hurts now), one from the identity (who they are while they're stuck), one from the becoming (who they want to be once it's fixed).
2. A Reel and YouTube Short script, 20 to 45 seconds: the question as the hook, three quick answers, then "The free first page is linked on my profile."
3. A Facebook thread: the question as the main post, three answer comments, and a last comment inviting people to comment [KEYWORD].
4. One long YouTube video title written as a question people search.

Rules: plain words. Use their words in the hooks. No income claims. No made-up stories, numbers or results."""

P6 = """Here's a news story from this week: [PASTE THE HEADLINE, LINK AND A SHORT SUMMARY]
My PDF helps [WHO] with [PROBLEM]. My comment keyword is [KEYWORD].

Write:
1. A Facebook news thread: a main post (the news in one line, plus the question people are asking) and four comments: what happened with the link, what it means for [WHO], one thing to do this week, and a soft offer to comment [KEYWORD] for the free first page.
2. A Reel and YouTube Short script under 45 seconds that opens with the question and gives three answers.
3. Three title ideas for a long YouTube video, each written as a question people search.

Rules: use only facts in the summary I gave you. Plain words, calm tone, no fear. No income claims. No made-up stories, numbers or results."""

SECTIONS = [
    ("Read this first", [
        ("b", "No income promises.", "I don't know your niche, your effort or your market. This is a method for making and listing small PDFs. What sells is up to the market."),
        ("b", "How to use it:", "Read it once tonight. Then do section 8, the 30-day plan, one day at a time. Don't wait to feel ready."),
    ]),
    ("1. The rule that makes PDFs sell", [
        ("q", "People pay for organization, not information."),
        ("p", "Almost everything is free online somewhere. People still pay $7 to skip the searching, the sorting and the guessing."),
        ("ul", ["A checklist beats a 100-page book.", "A step-by-step guide beats watching ten videos.", "A template beats starting from a blank page."]),
        ("p", "Your job isn't to be the world's top expert. It's to be the person who put the useful parts in order, added what you know, and made it easy to use tonight."),
    ]),
    ("2. Pick a topic that sells", [
        ("p", "A good PDF topic passes all four of these:"),
        ("ol", ["It solves a real problem people already complain or ask about.",
                "It's in a market where people spend: health, money, relationships, productivity or a hobby people love.",
                "Someone can use it in 30 minutes or less.",
                "It can grow into a bundle or a second PDF later."]),
        ("h", "Ideas that fit"),
        ("table", [["Niche", "Example PDF"],
                   ["Health", "7-Day Meal Prep Plan for Busy Parents"],
                   ["Money", "30-Day Budget Reset With a Fill-In Tracker"],
                   ["Business", "15 Cold Email Templates for Freelancers"],
                   ["Hobbies", "DSLR Basics in 7 Days"],
                   ["Home", "Declutter One Room a Week: 6-Week Checklist"],
                   ["Templates", "Social Media Content Calendar for Coaches"]]),
        ("h", "Check demand in five minutes"),
        ("ol", ["Search your topic plus \"PDF\" or \"printable\" on Etsy and Gumroad.",
                "If several sellers have similar PDFs with reviews, people buy this. That isn't competition. It's proof.",
                "Read the 3-star reviews. What do buyers say is missing? Put that in yours."]),
        ("p", "Stuck for ideas? Use Prompt 4 in section 9."),
    ]),
    ("3. Gather your raw material (without copying anyone)", [
        ("p", "You don't need to write from a blank page. You do need to make something new."),
        ("ol", ["Find 3 to 5 good videos or articles on your topic. Clear explainers with real comments under them.",
                "Get the transcript. On YouTube, open the description and click \"Show transcript.\" Paste it into a Google Doc.",
                "Write your own notes from them: the steps, the mistakes, the tips. In your words, not theirs.",
                "Add 3 to 5 bullets of your own experience or opinion. This is what makes it yours."]),
        ("b", "The line not to cross:", "learning from free content is fine. Copying someone's words, examples, images or brand into a product you sell is not. Combine several sources, rewrite in your own words, and add your own take. If one creator's work is the whole product, pick another topic."),
    ]),
    ("4. Turn it into a PDF with AI", [
        ("p", "Paste your notes into ChatGPT, Claude or Gemini with Prompt 1. The free versions work."),
        ("prompt", P1),
        ("p", "Then make the piece that turns reading into doing. This is what people actually pay for:"),
        ("prompt", P2),
        ("b", "Read every line before you sell it.", "AI gets facts wrong. Fix anything that isn't true, and cut anything that sounds like a robot wrote it."),
    ]),
    ("5. Make it look worth paying for", [
        ("p", "People judge a PDF by its cover. Ten minutes of design changes how it sells."),
        ("ul", ["A clean cover with a clear title, a subtitle and your name. Canva's free templates are enough.",
                "Big headings, short paragraphs and bullet points. Nobody wants a wall of text.",
                "Boxes, icons and dividers to break up the page.",
                "Page numbers, plus a table of contents if it runs past 10 pages.",
                "A last page that points to your next product or your list."]),
        ("p", "Build it in Canva, Gamma or Google Docs, then export as PDF."),
        ("b", "Tip:", "a challenge format, like \"7 days\" or \"30 days\", makes a PDF feel like a plan instead of a pamphlet."),
    ]),
    ("6. Price it and list it", [
        ("table", [["Price", "What it is", "Why"],
                   ["$7", "Your single PDF", "Easy yes. It turns a browser into a buyer."],
                   ["$27", "A bundle of 3 PDFs", "Your next offer to people who already bought."],
                   ["$97", "A video walkthrough or course", "Later, once buyers ask for more."]]),
        ("h", "Where to sell"),
        ("ul", ["Etsy: built-in shoppers. Good for printables and planners.",
                "Gumroad: simple setup, good for selling to your own followers.",
                "Your own checkout page: you keep the buyer's email."]),
        ("h", "Write the listing like a result, not a file"),
        ("p", "Not this: Dog Training PDF"),
        ("p", "This: Train Your Puppy to Stop Biting in 14 Days (No Yelling) - PDF Guide + Daily Tracker"),
        ("p", "In the description, say what problem goes away and what they'll do first. Show a mockup of the PDF on a phone or tablet so they can picture it."),
        ("b", "Sell first if you're unsure:", "list it with the cover, the description and a clear delivery date, then finish it. If nobody bites in a week, you saved yourself the work."),
        ("p", "Need the sales page itself? Use Prompt 3 in section 9."),
    ]),
    ("7. Get followers, leads and sales without ads", [
        ("p", "You don't need an audience before you start. You need to answer the questions your market already asks, in their words, more often and more clearly than anyone else. Do that every day, and people follow you because you're useful, not because you're famous. Your free page turns followers into leads, and your $7 PDF turns leads into buyers."),
        ("h", "The four free ways to get seen"),
        ("ul", ["Short videos: problem, one tip from the PDF, then \"the full guide is in my bio.\" Post on Facebook, Instagram, TikTok and YouTube Shorts.",
                "Groups: answer real questions in groups where your buyers hang out. Mention the guide only where the group allows it.",
                "Your profile: one story post about the problem, then \"it's $7, link in comments.\"",
                "A free sampler: give away one page of it to build a list, then offer the full PDF."]),
        ("p", "The steps below turn those four into a daily system. Facebook and YouTube are home base. Anything you film there, post to Instagram and TikTok too."),
        ("p", "Every example below runs on one sample PDF, \"The $75 Week: Dinner Plan for Busy Parents,\" so you can see each step in use. Swap in your own topic."),
        ("h", "Step 1: The one-hour setup (do it once)"),
        ("ol", ["Facebook: post from your personal profile, with posts set to Public. Turn on Professional mode so strangers can follow you without a friend request. Fix your intro so a stranger gets it in three seconds. Not this: \"Mom of 3. Coffee lover. Dreamer.\" This: \"I help busy parents get dinner on the table for $75 a week. Free 1-week plan below.\"",
                "YouTube: make a channel with the same name, photo and one-line description. Add your free sampler as a link on your channel page.",
                "Make your free sampler. Take one useful page from your PDF, usually the checklist or the do-it-now piece, and put it behind an email signup. A free Gumroad product or a free MailerLite form both work.",
                "Pick a comment keyword. One word, like PLAN. When someone comments it, you DM them the sampler link."]),
        ("h", "Step 2: Find the real problems (30 minutes, then 10 a day)"),
        ("p", "Don't guess what people want. Read what they already say, and copy their exact words. Their words make your best hooks."),
        ("ol", ["Facebook groups: read the posts and comments in groups where your buyers hang out. Look for questions, complaints and \"does anyone else...\" posts.",
                "YouTube comments: search your topic, open the five most-watched videos, and read the comments. Every question there is a video you can make.",
                "Google: type your topic and read the autocomplete suggestions and the \"People also ask\" box.",
                "YouTube search: type \"how to\" plus your topic and read the suggestions. Those are your long-video titles."]),
        ("p", "Keep a question bank: a notes file or sheet, one question per line, with where you found it. Get 30 questions before you post anything. Here's what it looks like:"),
        ("table", [["Their exact words", "Where you found them"],
                   ["\"How do you guys feed 5 kids without spending $300 a week??\"", "Facebook moms group"],
                   ["\"I meal prep on Sunday and by Wednesday we're ordering pizza anyway\"", "YouTube comment"],
                   ["\"cheap dinners for picky kids\"", "Google autocomplete"],
                   ["\"how to meal plan when you hate cooking\"", "YouTube search"]]),
        ("h", "Step 3: Write every post from three angles: problem, identity, becoming"),
        ("ul", ["The problem: what hurts right now.",
                "The identity: who they are, or how they see themselves, while they're stuck.",
                "The becoming: who they want to be once it's fixed."]),
        ("p", "A post that names all three makes the reader think \"that's me.\" Here's one question from the bank, worked three ways:"),
        ("table", [["Angle", "Post opener for \"by Wednesday we're ordering pizza anyway\""],
                   ["Problem", "\"If your Sunday meal prep is dead by Wednesday, the plan isn't the problem. The plan is too big.\""],
                   ["Identity", "\"You're not lazy. You're the parent who tries every Sunday, and it's exhausting to start over every week.\""],
                   ["Becoming", "\"Picture this: it's 5 p.m., you already know what's for dinner, and it costs less than the pizza did.\""]]),
        ("p", "Each angle is its own post. One question gives you three posts, so 30 questions give you 90."),
        ("h", "Step 4: Ride the news with a thread"),
        ("p", "When something in your niche hits the news, people have fresh questions, and nobody answers them in plain words. Check Google News and YouTube (filtered to This week) for your niche words each morning. Use a story when it's this week's news, people in the comments are confused or worried, and your PDF solves part of it."),
        ("p", "A thread is one Facebook post plus your own replies under it, one answer per comment. People read down the comments, and every reply keeps the post alive."),
        ("table", [["Part", "Example"],
                   ["Main post: the news plus the question", "\"Grocery prices went up again this month. The question in every comment: how do you feed a family without blowing the budget? Answers below.\""],
                   ["Comment 1: what happened, with the link", "\"What happened: [one-sentence summary of the article]. Here's the story: [link].\""],
                   ["Comment 2: what it means for them", "\"What it means for you: the same cart costs more, so winging dinner every night costs the most of all.\""],
                   ["Comment 3: one thing to do this week", "\"Do this today: plan 3 dinners that share one protein. Chicken thighs become tacos Monday, fried rice Wednesday, soup Friday.\""],
                   ["Comment 4: the soft offer", "\"I put the whole week, with the shopping list, into a $7 plan. Want the first page free? Comment PLAN.\""]]),
        ("b", "Three rules for news posts:", "link the real source and don't add facts it doesn't say. Stay calm, not scary: you're the one with the answer. Your take and your tip are the post, so never copy the article."),
        ("p", "No news today? Run the same thread shape on a question from your bank."),
        ("h", "Step 5: Post 5 times a day"),
        ("p", "Five a day sounds like a lot. It isn't, because every idea gets used more than once. Write the two text posts and film both videos in one sitting, about 45 minutes. Every video you post as a Facebook Reel, you also post as a YouTube Short."),
        ("table", [["When", "What", "Where"],
                   ["Morning", "Text post: problem, identity or becoming angle", "Facebook"],
                   ["Late morning", "Reel 1: answer one question from your bank", "Facebook Reel + YouTube Short"],
                   ["Midday", "Thread: today's news, or a bank question", "Facebook"],
                   ["Afternoon", "Reel 2: a mistake or a quick demo", "Facebook Reel + YouTube Short"],
                   ["Evening", "Question post most days. Offer post twice a week (the \"it's $7, link in comments\" story post).", "Facebook"]]),
        ("p", "At most one of the five asks for anything, and most days it's only the free page. Can't do 5 yet? Do 3: the thread, one Reel and one text post. Showing up every day matters more than the number."),
        ("h", "Step 6: Reels and Shorts that get watched"),
        ("ol", ["Hook, first 2 seconds: say the question in their words, and put the same words on screen.",
                "Answer: three quick points, or one point shown in action.",
                "Call to action: \"The free first page is linked on my profile.\""]),
        ("p", "Keep them 20 to 45 seconds. Three formats that never run dry: answer a real comment (screenshot it with the name hidden), the mistake (\"Stop doing X. Do this instead.\"), and the demo (show one page of your PDF being used). Film on your phone, add free auto captions in CapCut, and use window light. Example script:"),
        ("q", "\"How do you feed five kids without spending three hundred dollars a week? Three things. One protein, three meals: chicken thighs become tacos, fried rice and soup. Shop once, with a list, after you eat. And repeat your best three dinners every week. Boring saves money. The free first page of my plan is linked on my profile.\""),
        ("h", "Step 7: One long YouTube video a week"),
        ("p", "Shorts get you found. Long videos get you trusted, and they keep pulling search traffic for months."),
        ("ol", ["Title: a question people already type into YouTube, from the suggestions you saved in Step 2. Example: \"How to meal plan when you hate cooking.\"",
                "First 30 seconds: say who it's for and answer the question right away.",
                "Middle: your 3 to 5 best answers to that week's questions. Your top three Reels, explained in more depth, make an 8-minute video.",
                "Mention the free page twice, in the middle and at the end. Put the link on the first line of the description and in a pinned comment."]),
        ("h", "Step 8: The 30-minute daily routine (how strangers find you)"),
        ("ol", ["10 minutes in Facebook groups and on news posts: answer 3 real questions in full. No link unless the rules allow it or someone asks. People who like the answer click your name, and your intro does the rest.",
                "10 minutes on YouTube: leave a real answer under the most-watched videos on your topic.",
                "10 minutes on your own posts: reply to every comment and DM. Replies keep the conversation going and get your posts shown to more people."]),
        ("p", "Every question you see goes in your question bank."),
        ("h", "Step 9: Turn followers into leads, and leads into buyers"),
        ("ol", ["Someone comments PLAN.",
                "You DM them: \"Here's your free first page: [link]. Quick question, what made you grab it?\"",
                "Their answer goes in your question bank. It's tomorrow's post.",
                "The next day, if they haven't bought: \"Did the first page help? The full week, with the shopping list, is $7 here: [link].\"",
                "Then stop. One follow-up, no chasing."]),
        ("h", "Step 10: What to count"),
        ("p", "Expect fewer takers than a freebie gets. Count purchases, not likes. Every Sunday, write down four numbers: posts made, comments, free pages sent, and sales. Then post more from whichever questions and angles sent the most free pages. When someone buys, ask what made them buy, and use their words in your next post."),
        ("p", "The first two weeks feel quiet. That's normal, and most people quit in week two. Don't judge this until you've done it for 30 days. Need the prompts that write all this for you? Prompts 5 and 6 in section 9."),
    ]),
    ("8. The 30-day plan: three PDFs", [
        ("table", [["Days", "Do this"],
                   ["Day 1", "Pick topic 1 with section 2. Gather notes with section 3."],
                   ["Day 2", "Build PDF 1 and its do-it-now piece with section 4. Design it with section 5."],
                   ["Day 3", "List it at $7 and write the sales page. Do the one-hour setup in section 7 and fill your question bank with 30 questions. Post about it once."],
                   ["Days 4 to 10", "Post daily about the problem it solves: 5 a day with section 7, or 3 a day to start, plus the 30-minute routine. Note every question people ask in your question bank."],
                   ["Days 11 to 13", "Build PDF 2. Pick it from the questions you got in week 1."],
                   ["Days 14 to 20", "Post daily. Point PDF 1 buyers to PDF 2."],
                   ["Days 21 to 23", "Build PDF 3, the next step after PDF 2."],
                   ["Days 24 to 27", "Post daily. Ask every buyer one question by email or DM."],
                   ["Days 28 to 30", "Bundle all three at $27. Offer it to everyone who bought one."]]),
        ("p", "Behind schedule? Fine. Keep the order and keep going. Three finished PDFs in 45 days beats one perfect PDF that never ships."),
    ]),
    ("9. Prompt vault", [
        ("h", "Prompt 1: Turn notes into a PDF"), ("p", "In section 4."),
        ("h", "Prompt 2: The do-it-now piece"), ("p", "In section 4."),
        ("h", "Prompt 3: The sales page"),
        ("prompt", P3),
        ("h", "Prompt 4: 15 PDF ideas in your niche"),
        ("prompt", P4),
        ("h", "Prompt 5: A day of posts from your question bank"),
        ("prompt", P5),
        ("h", "Prompt 6: News story to posts"),
        ("prompt", P6),
    ]),
    ("Start today", [
        ("check", ["Pick one topic that passes the four tests", "Check it on Etsy or Gumroad", "Gather 3 to 5 sources and write your own notes",
                   "Run Prompt 1 and Prompt 2", "Design the cover and export the PDF", "List it at $7", "Set up Facebook and YouTube, make your free sampler, pick your comment keyword and start your question bank", "Post about it once today"]),
    ]),
]

def web_html(pdf_url):
    out = [f'<p class="lead">{e(SUB)}</p>', f'<p><a class="btn" href="{e(pdf_url)}">Download the PDF</a></p>']
    for head, blocks in SECTIONS:
        out.append(f"<h2>{e(head)}</h2>")
        for b in blocks:
            k = b[0]
            if k == "p": out.append(f"<p>{e(b[1])}</p>")
            elif k == "h": out.append(f"<h3>{e(b[1])}</h3>")
            elif k == "b": out.append(f"<p><strong>{e(b[1])}</strong> {e(b[2])}</p>")
            elif k == "q": out.append(f'<blockquote class="quote">{e(b[1])}</blockquote>')
            elif k in ("ol", "ul"): out.append(f'<{k} class="steps">' + "".join(f"<li>{e(x)}</li>" for x in b[1]) + f"</{k}>")
            elif k == "check": out.append('<ul class="steps">' + "".join(f"<li>&#9744; {e(x)}</li>" for x in b[1]) + "</ul>")
            elif k == "table":
                rows = b[1]
                out.append("<table>" + "<tr>" + "".join(f"<th>{e(c)}</th>" for c in rows[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</table>")
            elif k == "prompt":
                pid = f"pr{len(out)}"
                out.append(f'<pre class="promptbox" id="{pid}">{e(b[1])}</pre><p><button class="btn" onclick="navigator.clipboard.writeText(document.getElementById(\'{pid}\').innerText);this.textContent=\'Copied\'">Copy the prompt</button></p>')
    return "\n".join(out)


def build_pdf(path):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib import colors
    from reportlab.lib.units import inch
    from reportlab.platypus import KeepTogether, Preformatted, SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem

    ink, gold, mute = colors.HexColor("#0B0C0E"), colors.HexColor("#9A7A2E"), colors.HexColor("#555555")
    base = ParagraphStyle("base", fontName="Helvetica", fontSize=11, leading=16, textColor=ink, spaceAfter=8)
    h1 = ParagraphStyle("h1", parent=base, fontName="Helvetica-Bold", fontSize=26, leading=30, spaceAfter=10)
    sub = ParagraphStyle("sub", parent=base, fontSize=12.5, leading=18, textColor=gold, spaceAfter=18)
    h2 = ParagraphStyle("h2", parent=base, keepWithNext=1, fontName="Helvetica-Bold", fontSize=16, leading=20, spaceBefore=14, spaceAfter=8)
    h3 = ParagraphStyle("h3", parent=base, keepWithNext=1, fontName="Helvetica-Bold", fontSize=12, spaceBefore=6, spaceAfter=4)
    quote = ParagraphStyle("q", parent=base, leftIndent=14, borderPadding=(6, 8, 6, 8), backColor=colors.HexColor("#F3EFE4"), spaceBefore=4, spaceAfter=12)
    foot = ParagraphStyle("f", parent=base, fontSize=9, textColor=mute)
    mono = ParagraphStyle("m", parent=base, fontName="Courier", fontSize=9, leading=12.5, backColor=colors.HexColor("#F3EFE4"), borderPadding=8, spaceBefore=6, spaceAfter=14)

    def lst(items, kind):
        bt = "bullet" if kind != "ol" else "1"
        if kind == "check":
            rows = []
            for x in items:
                box = Table([[""]], colWidths=[9], rowHeights=[9]); box.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.9, ink)]))
                rows.append([box, Paragraph(e(x), base)])
            t = Table(rows, colWidths=[18, None], hAlign="LEFT"); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (0, -1), 4)]))
            return t
        return ListFlowable([ListItem(Paragraph(e(x), base), leftIndent=14) for x in items], bulletType=bt, start=("1" if kind == "ol" else "•"), leftIndent=16)

    story = [Paragraph(TITLE, h1), Paragraph(e(SUB), sub)]
    for head, blocks in SECTIONS:
        story.append(Paragraph(e(head), h2))
        for b in blocks:
            k = b[0]
            if k == "p": story.append(Paragraph(e(b[1]), base))
            elif k == "h": story.append(Paragraph(e(b[1]), h3))
            elif k == "b": story.append(Paragraph(f"<b>{e(b[1])}</b> {e(b[2])}", base))
            elif k == "q": story.append(Paragraph(e(b[1]), quote))
            elif k in ("ol", "ul", "check"): story.append(lst(b[1], k)); story.append(Spacer(1, 6))
            elif k == "prompt":
                import textwrap
                wrapped = "\n".join(textwrap.fill(l, 88, subsequent_indent="  ") if l.strip() else "" for l in b[1].split("\n"))
                story.append(Preformatted(wrapped, mono))
            elif k == "table":
                rows = b[1]; ncol = len(rows[0]); avail = letter[0] - 1.8 * inch
                wts = [min(max(max(len(str(r[i])) for r in rows), 16), 70) for i in range(ncol)]
                cw = [avail * w / sum(wts) for w in wts]
                cell = ParagraphStyle("c", parent=base, fontSize=10, leading=13.5, spaceAfter=0)
                cellh = ParagraphStyle("ch", parent=cell, fontName="Helvetica-Bold")
                data = [[Paragraph(e(str(c)), cellh if ri == 0 else cell) for c in r] for ri, r in enumerate(rows)]
                t = Table(data, hAlign="LEFT", repeatRows=1, colWidths=cw)
                t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                       ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECE6D6")), ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
                                       ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
                story += [KeepTogether([t]), Spacer(1, 10)]
    story += [Spacer(1, 18), Paragraph("By Rob Reece &middot; robcreece.com &middot; 5 Solas Marketing. No income or sales are guaranteed.", foot)]

    def pg(c, d):
        c.setFont("Helvetica", 8.5); c.setFillColor(mute)
        c.drawString(0.9 * inch, 0.55 * inch, "PDF Profits  |  robcreece.com")
        c.drawRightString(letter[0] - 0.9 * inch, 0.55 * inch, f"Page {d.page}")

    doc = SimpleDocTemplate(str(path), pagesize=letter, leftMargin=0.9 * inch, rightMargin=0.9 * inch, topMargin=0.85 * inch, bottomMargin=0.85 * inch, title=TITLE, author="Rob Reece")
    doc.build(story, onFirstPage=pg, onLaterPages=pg)


if __name__ == "__main__":
    build_pdf(Path(__file__).parent / "assets/product/pdf-profits.pdf")
    print("pdf ok")
