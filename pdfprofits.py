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
    ("7. Get your first sales without ads", [
        ("ul", ["Short videos: problem, one tip from the PDF, then \"the full guide is in my bio.\" Post on Facebook, Instagram, TikTok and YouTube Shorts.",
                "Groups: answer real questions in groups where your buyers hang out. Mention the guide only where the group allows it.",
                "Your profile: one story post about the problem, then \"it's $7, link in comments.\"",
                "A free sampler: give away one page of it to build a list, then offer the full PDF."]),
        ("p", "Expect fewer takers than a freebie gets. Count purchases, not likes. When someone buys, ask what made them buy, and use their words in your next post."),
    ]),
    ("8. The 30-day plan: three PDFs", [
        ("table", [["Days", "Do this"],
                   ["Day 1", "Pick topic 1 with section 2. Gather notes with section 3."],
                   ["Day 2", "Build PDF 1 and its do-it-now piece with section 4. Design it with section 5."],
                   ["Day 3", "List it at $7 and write the sales page. Post about it once."],
                   ["Days 4 to 10", "One post a day about the problem it solves. Note every question people ask."],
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
    ]),
    ("Start today", [
        ("check", ["Pick one topic that passes the four tests", "Check it on Etsy or Gumroad", "Gather 3 to 5 sources and write your own notes",
                   "Run Prompt 1 and Prompt 2", "Design the cover and export the PDF", "List it at $7", "Post about it once today"]),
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
                t = Table(b[1], hAlign="LEFT", repeatRows=1)
                t.setStyle(TableStyle([("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 10.5), ("FONT", (0, 1), (-1, -1), "Helvetica", 10.5),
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
