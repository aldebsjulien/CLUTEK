# Builds index.html and fr/index.html from src3d/head.html, src3d/body.html and the French copy in src3d/fr.py.
# Fills in the FAQ (visible items + FAQPage JSON-LD) and the CRM screen recordings. Run from the repository root: python3 src3d/assemble.py
import hashlib, html, json, re

FAQ = [
    ("What is Clutek CRM?",
     "Clutek CRM is a CRM built by Clutek for growing sales teams. Leads, contacts, companies, deals, emails, "
     "quotes, tasks and your calendar live in one place, so your team always knows what to do next."),
    ("Can Clutek CRM be customized for our business?",
     "Yes, that's the point of it. We set up the data you track, your sales stages, your screens, your rules and automation, "
     "and your quote and email templates. When your business changes, the CRM changes with it."),
    ("Do we really own our CRM?",
     "Yes. Your copy of the CRM runs on website, database and email accounts in your name, and you can export all your data "
     "at any time. There are no licence fees."),
    ("What will we pay each month?",
     "Only the hosting, which you pay directly to the providers: usually under $100 USD a month for your whole team, "
     "however many users you have. If you turn on the AI assistant, you also pay for what you use of it, up to the monthly limit you set. "
     "A care plan for updates, support, changes and your website is optional."),
    ("Can leads from my website go straight into the CRM?",
     "Yes. Clutek CRM gives you a contact form to put on your website. Every submission creates a lead in the CRM, "
     "ready to assign, call or add to a drip campaign."),
    ("Can it run drip email campaigns automatically?",
     "Yes. Drip campaigns send a series of emails and reminders on the schedule you choose, from your own email domain. "
     "Every email is saved on the lead, and you can pause or stop a campaign at any time."),
    ("Can I send quotes and invoices from the CRM?",
     "Yes. Add products from your price list to a deal, create a quote, then email it as a private link your customer can sign, "
     "or as a branded PDF. Invoices go out the same way, from the same deal."),
    ("How do customers sign a quote in the Deal Room?",
     "You send them a private link. They open the quote on a phone or a computer, without creating an account, then type or draw their "
     "signature and enter a 6-digit code sent to their email. You both get the signed PDF, which shows who signed and when, and the deal "
     "moves to won by itself. Some documents, like notarized ones, need more than this kind of signature: ask your lawyer if you're not sure."),
    ("What can the AI assistant do?",
     "Ask it in your own words, out loud or in writing, in English or French. It plans your day, sums up a deal before a call, and prepares a lead, a deal, "
     "a quote with its products or a task for you. You check it first, and nothing is saved until you approve it. It can write an email for you, "
     "but it doesn't send it. Like any AI, it can be wrong, so read before you approve."),
    ("Where does our data go when we use the AI assistant?",
     "The assistant uses Claude, an AI made by the company Anthropic. Your question, and the records needed to answer it, are sent to Anthropic in the United States, "
     "through an account in your name. Under its commercial terms, Anthropic can't use them to train its models. The assistant only sees what the person asking is allowed to see. "
     "You can also hide some information from it, and it stays off until you turn it on."),
    ("Can you move our data from another CRM or from spreadsheets?",
     "Yes. We can import any set of data, not just contacts, companies and deals: products, projects, orders, assets, history or anything else you track. We check the result with you before you go live."),
    ("Can Clutek build us a new website, or modernize the one we have?",
     "Yes. We can build you a new website, or rebrand and modernize your current one: faster, mobile-friendly, in English and French. "
     "It can be part of your care plan. "
     "We can also connect its contact form to your CRM, so every request becomes a lead right away."),
    ("How do I get started?",
     "Book a demo with the form below or write to hello@clutek.ca. We reply within 24 hours and show you the CRM "
     "with your own sales process."),
]

CLIPS = [  # file name, accessible label
    ("dashboard", "The AI assistant plans the day: what to do first, and why. A task it prepared is approved and joins today's list"),
    ("web-lead", "A visitor fills in the form on a website. The lead appears in the CRM, with a notification and everything they wrote"),
    ("nurture", "The lead is added to a drip campaign: three emails go out by themselves on their days, the customer replies and the campaign stops"),
    ("convert", "One click turns the lead into a company, a contact and a deal, and its emails come along"),
    ("quote", "The AI assistant is asked for a quote out loud. It finds three products in the price list, the quote is approved, then opened with its total"),
    ("deal-room", "The quote goes out as a private link. The customer opens it, signs it and confirms with a code received by email"),
    ("won", "A notification says the quote is signed, the deal moves to won in the pipeline, and both sides get the signed PDF"),
]
# Deal Room section: what the phone video and the signed page show. ROOM_MARKS holds the moments of the video (in seconds)
# that light up the steps and the cards around the phone, so it changes with every new recording.
ROOM_LABELS = ("A customer reads a quote on a phone, signs it with a finger and enters the code from their email",
               "Last page of the signed PDF: the signature, who signed, when, and what happened")
ROOM_MARKS = json.load(open('src3d/room.json', encoding='utf-8'))
# The same for the steps of the story whose text is ticked off as the video plays: each line's data-from is one of these moments.
STORY_MARKS = json.load(open('src3d/story.json', encoding='utf-8'))

PAUSE = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path class="i-pause" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/><path class="i-play" d="M8 5v14l11-7z"/></svg>'

def screens(labels, folder, body):
    """One screen per step of the story, under the step's title. The titles come from the list of steps."""
    titles = dict(re.findall(r'<li data-clip="([\w-]+)">.*?<strong>(.*?)</strong>', body))
    out = []
    for i, (name, _) in enumerate(CLIPS):
        marks = STORY_MARKS['fr' if folder else 'en'].get(name)
        marks = f' data-marks="{html.escape(json.dumps(marks, separators=(",", ":")))}"' if marks else ''
        out.append(f'''      <div class="sc-step" data-clip="{name}">
        <p class="sc-tag" aria-hidden="true"><span class="num">{i + 1:02}</span>{titles[name]}</p>
        <div class="display-wrap"><div class="display"><div class="bezel"><div class="screen">
          <video class="clip" muted playsinline preload="{'auto' if i == 0 else 'none'}" width="1920" height="1200" poster="/assets/crm/{folder}{name}.webp" aria-label="{html.escape(labels[name])}"{marks}><source src="/assets/crm/{folder}{name}.mp4" type="video/mp4"></video>
          <div class="glare" aria-hidden="true"></div>
        </div></div></div></div>
        <button type="button" class="sc-pause" aria-label="{'Mettre la vidéo en pause' if folder else 'Pause the video'}" aria-pressed="false">{PAUSE}</button>
      </div>''')
    return '    <div class="sc-screens">\n' + '\n'.join(out) + '\n    </div>'

def room(labels, folder):
    video, paper = map(html.escape, labels)
    marks = html.escape(json.dumps(ROOM_MARKS['fr' if folder else 'en'], separators=(',', ':')))
    return (f'            <video id="roomVideo" width="780" height="1480" muted playsinline preload="none" poster="/assets/crm/{folder}phone.webp" '
            f'data-marks="{marks}" aria-label="{video}"><source src="/assets/crm/{folder}phone.mp4" type="video/mp4"></video>',
            f'<img src="/assets/crm/{folder}signed.webp" width="600" height="776" loading="lazy" alt="{paper}">')

# Our CSS, JS, recordings and pictures get ?v=<content hash> in the page, so browsers that kept an older copy fetch the new one after each change.
VERSIONED = ['assets/3d/site3d.css', 'assets/3d/crm-ui.css', 'assets/3d/form.js', 'assets/3d/app.js']

def versioned(page):
    for path in VERSIONED:
        if f'"/{path}"' not in page:
            raise SystemExit(f'{path} is not linked from the page')
    digest = lambda path: hashlib.sha1(open(path, 'rb').read()).hexdigest()[:10]
    return re.sub(r'"/(assets/(?:3d|crm)/[\w./-]+)"', lambda m: f'"/{m[1]}?v={digest(m[1])}"', page)

def build(head, body, faq, clip_labels, room_labels, folder, out):
    faq_json = json.dumps([{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
                          ensure_ascii=False, indent=2).replace('\n', '\n      ')
    head = head.replace('<!--FAQ_JSON-->', faq_json)
    items = '\n'.join(f'    <details class="faq-item">\n      <summary>{html.escape(q)}</summary>\n      <p>{html.escape(a)}</p>\n    </details>' for q, a in faq)
    phone, paper = room(room_labels, folder)
    body = body.replace('<!--FAQ_ITEMS-->', items).replace('<!--SCREENS-->', screens(clip_labels, folder, body)).replace('<!--ROOM_VIDEO-->', phone).replace('<!--ROOM_PAPER-->', paper)
    page = versioned(head + body)
    open(out, 'w', encoding='utf-8').write(page)
    print(out, len(page))

def translate(text, pairs, what):
    for en, fr in pairs:
        if en not in text:
            raise SystemExit(f'French copy is out of date: not found in {what}: {en[:70]!r}')
        text = text.replace(en, fr)
    return text

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fr
head = open('src3d/head.html', encoding='utf-8').read()
body = open('src3d/body.html', encoding='utf-8').read()
build(head, body, FAQ, dict(CLIPS), ROOM_LABELS, '', 'index.html')
os.makedirs('fr', exist_ok=True)
build(translate(head, fr.HEAD, 'head.html'), translate(body, fr.BODY, 'body.html'), fr.FAQ, fr.CLIP_LABELS, fr.ROOM_LABELS, 'fr/', 'fr/index.html')  # French clips: the CRM in French
