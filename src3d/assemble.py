# Builds index.html and fr/index.html from src3d/head.html, src3d/body.html and the French copy in src3d/fr.py.
# Fills in the FAQ (visible items + FAQPage JSON-LD), the laptop keyboard and
# the CRM screen recordings. Run from the repository root: python3 src3d/assemble.py
import html, json

FAQ = [
    ("What is Clutek CRM?",
     "Clutek CRM is a CRM built by Clutek in Montreal for growing sales teams. Leads, contacts, companies, deals, emails, "
     "quotes, tasks and your calendar live in one place, so your team always knows what to do next."),
    ("Can leads from my website go straight into the CRM?",
     "Yes. Clutek CRM gives you a web-to-lead form for your website. Every submission creates a lead in the CRM, "
     "ready to assign, call or add to an email sequence."),
    ("Can it send follow-up emails automatically?",
     "Yes. Email sequences send a series of emails and reminders on the schedule you choose, from your own email domain. "
     "Every email is logged on the lead, and you can pause or stop a sequence at any time."),
    ("Can I send quotes and invoices from the CRM?",
     "Yes. Add products from your price book to a deal, create a quote and email it as a branded PDF. "
     "When the client accepts, send the invoice the same way from the same deal."),
    ("Can you move our data from another CRM or from spreadsheets?",
     "Yes. We import your contacts, companies and deals, and check the result with you before you go live."),
    ("How do I get started?",
     "Book a demo with the form below or write to hello@clutek.ca. We reply within 24 hours and show you the CRM "
     "with your own sales process."),
]

CLIPS = [  # file name, accessible label
    ("dashboard", "Home page: ticking off today's tasks"),
    ("web-lead", "A website form creates a new lead"),
    ("nurture", "The lead is added to an email sequence and the emails are sent"),
    ("convert", "Converting the lead into an opportunity"),
    ("quote", "Adding products and emailing a quote"),
    ("invoice", "Emailing the invoice"),
    ("won", "Moving the deal to Closed Won in the pipeline"),
]

def keyboard():
    # A compact laptop layout: function row, 4 letter rows, then the bottom row with arrows.
    # Each key is "label:width" in key units (1u = a letter key).
    rows = [
        "esc:1.5 F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 ⏻:1",
        "` 1 2 3 4 5 6 7 8 9 0 - = ⌫:1.5",
        "⇥:1.5 Q W E R T Y U I O P [ ] \\",
        "⇪:1.8 A S D F G H J K L ; ' ⏎:1.7",
        "⇧:2.3 Z X C V B N M , . / ⇧:2.2",
        "fn ⌃ ⌥ ⌘:1.25 :5.4 ⌘:1.25 ⌥ ◂ ▴▾ ▸",
    ]
    out = []
    for i, row in enumerate(rows):
        keys = []
        for k in row.split(' '):
            label, _, w = k.rpartition(':') if ':' in k and k != ':' else (k, '', '1')
            w = w or '1'
            cls = ' class="fr"' if i == 0 else ''
            keys.append(f'<i style="flex:{w}"{cls}>{html.escape(label)}</i>')
        out.append('                <div class="kr">' + ''.join(keys) + '</div>')
    return '              <div class="keys">\n' + '\n'.join(out) + '\n              </div>'

def videos(labels):
    out = []
    for i, (name, _) in enumerate(CLIPS):
        label = labels[name]
        pre = 'auto' if i == 0 else 'none'
        out.append(f'                <video class="clip{" on" if i == 0 else ""}" data-clip="{name}" muted loop playsinline preload="{pre}" '
                   f'poster="/assets/crm/{name}.webp" aria-label="{html.escape(label)}"><source src="/assets/crm/{name}.mp4" type="video/mp4"></video>')
    return '\n'.join(out)

def build(head, body, faq, clip_labels, out):
    faq_json = json.dumps([{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
                          ensure_ascii=False, indent=2).replace('\n', '\n      ')
    head = head.replace('<!--FAQ_JSON-->', faq_json)
    items = '\n'.join(f'    <details class="faq-item">\n      <summary>{html.escape(q)}</summary>\n      <p>{html.escape(a)}</p>\n    </details>' for q, a in faq)
    body = body.replace('<!--FAQ_ITEMS-->', items).replace('<!--KEYBOARD-->', keyboard()).replace('<!--VIDEOS-->', videos(clip_labels))
    open(out, 'w', encoding='utf-8').write(head + body)
    print(out, len(head + body))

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
build(head, body, FAQ, dict(CLIPS), 'index.html')
os.makedirs('fr', exist_ok=True)
build(translate(head, fr.HEAD, 'head.html'), translate(body, fr.BODY, 'body.html'), fr.FAQ, fr.CLIP_LABELS, 'fr/index.html')
