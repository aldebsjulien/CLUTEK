# French copy of the homepage: (English, French) pairs applied to head.html and body.html.
# assemble.py fails if an English string is missing, so the two versions stay in sync.
HEAD = [
    ('<html lang="en">', '<html lang="fr">'),
    ('<title>Clutek CRM | From website lead to closed deal, in one CRM</title>', '<title>Clutek CRM | Du prospect web à la vente conclue, dans un seul CRM</title>'),
    ('content="Clutek CRM brings website leads, follow-up emails, deals, quotes and invoices into one simple CRM. Built in Montreal, set up with you in English or French."',
     'content="Clutek CRM réunit les prospects de votre site web, les courriels de suivi, les occasions, les soumissions et les factures dans un seul CRM simple. Conçu à Montréal, configuré avec vous en français ou en anglais."'),
    ('<link rel="canonical" href="https://clutek.ca/">', '<link rel="canonical" href="https://clutek.ca/fr/">'),
    ('<meta property="og:url" content="https://clutek.ca/">', '<meta property="og:url" content="https://clutek.ca/fr/">'),
    ('<meta property="og:title" content="Clutek CRM: from website lead to closed deal">', '<meta property="og:title" content="Clutek CRM : du prospect web à la vente conclue">'),
    ('<meta property="og:description" content="Website leads, follow-up emails, deals, quotes and invoices in one simple CRM, built in Montreal.">',
     '<meta property="og:description" content="Prospects web, courriels de suivi, occasions, soumissions et factures dans un seul CRM simple, conçu à Montréal.">'),
    ('<meta property="og:locale" content="en_CA">\n<meta property="og:locale:alternate" content="fr_CA">', '<meta property="og:locale" content="fr_CA">\n<meta property="og:locale:alternate" content="en_CA">'),
    ('<meta name="twitter:title" content="Clutek CRM: from website lead to closed deal">', '<meta name="twitter:title" content="Clutek CRM : du prospect web à la vente conclue">'),
    ('<meta name="twitter:description" content="Website leads, follow-up emails, deals, quotes and invoices in one simple CRM, built in Montreal.">',
     '<meta name="twitter:description" content="Prospects web, courriels de suivi, occasions, soumissions et factures dans un seul CRM simple, conçu à Montréal.">'),
    ('"slogan": "Always a Clu ahead",', '"slogan": "Toujours un Clu d\'avance",'),
    ('"description": "A CRM for growing sales teams: web-to-lead forms, email sequences, leads, accounts, opportunities and a pipeline board, products and price books, quotes and invoices as PDFs, tasks and calendar.",',
     '"description": "Un CRM pour les équipes de vente en croissance : formulaires web vers prospects, séquences de courriels, prospects, comptes, occasions et tableau du pipeline, produits et listes de prix, soumissions et factures en PDF, tâches et calendrier.",'),
    ('"inLanguage": ["en-CA", "fr-CA"]', '"inLanguage": "fr-CA"'),
]

BODY = [
    ('<a class="skip" href="#main">Skip to content</a>', '<a class="skip" href="#main">Aller au contenu</a>'),
    ('<a class="nav-logo" href="/" aria-label="Clutek home">', '<a class="nav-logo" href="/fr/" aria-label="Accueil Clutek">'),
    ('''    <a href="#crm">The CRM</a>
    <a href="#features">Features</a>
    <a href="#why">Why Clutek</a>
    <a href="#faq">FAQ</a>
    <a href="/fr/" lang="fr" hreflang="fr-ca">FR</a>
    <a class="btn btn-sm" href="#contact">Book a demo</a>''',
     '''    <a href="#crm">Le CRM</a>
    <a href="#features">Fonctionnalités</a>
    <a href="#why">Pourquoi Clutek</a>
    <a href="#faq">FAQ</a>
    <a href="/" lang="en" hreflang="en-ca">EN</a>
    <a class="btn btn-sm" href="#contact">Réserver une démo</a>'''),
    ('aria-label="Open menu"', 'aria-label="Ouvrir le menu"'),
    ('<a href="#crm">The CRM</a><a href="#features">Features</a><a href="#why">Why Clutek</a><a href="#faq">FAQ</a><a href="/fr/" lang="fr">Français</a><a class="btn" href="#contact">Book a demo</a>',
     '<a href="#crm">Le CRM</a><a href="#features">Fonctionnalités</a><a href="#why">Pourquoi Clutek</a><a href="#faq">FAQ</a><a href="/" lang="en">English</a><a class="btn" href="#contact">Réserver une démo</a>'),
    ('Clutek CRM · Built in Montreal', 'Clutek CRM · Conçu à Montréal'),
    ('<h1>From first click<br>to <span class="grad">closed deal.</span></h1>', '<h1>Du premier clic<br>à la <span class="grad">vente conclue.</span></h1>'),
    ('Capture leads from your website, follow up with automatic emails, send quotes and invoices, and close deals, all in one simple CRM.',
     'Captez les prospects de votre site web, faites le suivi par courriels automatiques, envoyez soumissions et factures, et concluez vos ventes, dans un seul CRM simple.'),
    ('<a class="btn" href="#crm">See it in action</a>', '<a class="btn" href="#crm">Voir le CRM en action</a>'),
    ('<a class="btn btn-ghost" href="#contact">Book a demo</a>', '<a class="btn btn-ghost" href="#contact">Réserver une démo</a>'),
    ('aria-label="Clutek CRM, step by step"', 'aria-label="Clutek CRM, étape par étape"'),
    ("<strong>Start your day with a plan</strong><em>Your pipeline, today's to-dos and what needs attention, on one home page. Tick tasks off as you go.</em>",
     "<strong>Commencez la journée avec un plan</strong><em>Votre pipeline, vos tâches du jour et ce qui demande votre attention, sur une seule page d'accueil. Cochez vos tâches au fil de la journée.</em>"),
    ('<strong>Website visitors become leads</strong><em>Someone fills in the form on your website and a new lead appears in the CRM, ready to work.</em>',
     '<strong>Vos visiteurs deviennent des prospects</strong><em>Quelqu\'un remplit le formulaire de votre site et un nouveau prospect apparaît dans le CRM, prêt à être traité.</em>'),
    ('<strong>Follow-up emails, sent for you</strong><em>Add the lead to an email sequence. The CRM sends each email on schedule and logs it on the lead.</em>',
     '<strong>Des courriels de suivi envoyés pour vous</strong><em>Ajoutez le prospect à une séquence de courriels. Le CRM envoie chaque courriel au bon moment et le consigne sur le prospect.</em>'),
    ('<strong>Convert in one click</strong><em>When the lead is ready, convert it. The company, contact and opportunity are created for you.</em>',
     '<strong>Convertissez en un clic</strong><em>Quand le prospect est prêt, convertissez-le. Le compte, le contact et l\'occasion sont créés pour vous.</em>'),
    ('<strong>Quote with your own products</strong><em>Pick products from your price book, create the quote and email it as a branded PDF.</em>',
     '<strong>Une soumission avec vos produits</strong><em>Choisissez vos produits dans votre liste de prix, créez la soumission et envoyez-la en PDF à vos couleurs.</em>'),
    ('<strong>Send the invoice</strong><em>Once the quote is accepted, send the invoice PDF from the same deal.</em>',
     '<strong>Envoyez la facture</strong><em>Une fois la soumission acceptée, envoyez la facture en PDF depuis la même occasion.</em>'),
    ('<strong>Close it in your pipeline</strong><em>Move the deal to Closed Won and watch your pipeline update.</em>',
     '<strong>Concluez dans votre pipeline</strong><em>Passez l\'occasion à « Gagnée » et voyez votre pipeline se mettre à jour.</em>'),
    ('Real screen recordings of Clutek CRM, shown with a demo company and made-up data.',
     'Vraies captures vidéo de Clutek CRM (interface en anglais), avec une entreprise de démonstration et des données fictives.'),
    ('<p class="eyebrow">And a lot more</p>', '<p class="eyebrow">Et bien plus</p>'),
    ('<h2 id="caps-title">Everything your team needs.<br><span class="grad">Nothing it doesn\'t.</span></h2>',
     '<h2 id="caps-title">Tout ce dont votre équipe a besoin.<br><span class="grad">Rien de superflu.</span></h2>'),
    ('<h3>Pipeline board</h3><p>See every deal by stage, with totals that update as deals move.</p>', '<h3>Tableau du pipeline</h3><p>Chaque occasion par étape, avec des totaux qui se mettent à jour quand elles avancent.</p>'),
    ('<h3>Email built in</h3><p>Write, send and log emails from any record, with templates and your signature.</p>', '<h3>Courriel intégré</h3><p>Rédigez, envoyez et consignez vos courriels depuis n\'importe quelle fiche, avec modèles et signature.</p>'),
    ('<h3>Email sequences</h3><p>Automatic emails, calls and reminders on the schedule you set.</p>', '<h3>Séquences de courriels</h3><p>Courriels, appels et rappels automatiques, selon l\'horaire que vous choisissez.</p>'),
    ('<h3>Products and price books</h3><p>Your products and prices, ready to add to any deal or quote.</p>', '<h3>Produits et listes de prix</h3><p>Vos produits et vos prix, prêts à ajouter à une occasion ou une soumission.</p>'),
    ('<h3>Tasks and calendar</h3><p>To-dos, meetings and reminders, linked to the right lead or deal.</p>', '<h3>Tâches et calendrier</h3><p>Tâches, rencontres et rappels, liés au bon prospect ou à la bonne occasion.</p>'),
    ('<h3>Search everything</h3><p>One search box finds leads, contacts, companies and deals as you type.</p>', '<h3>Recherche globale</h3><p>Une seule barre de recherche trouve prospects, contacts, comptes et occasions pendant que vous tapez.</p>'),
    ('<h3>Reports and dashboards</h3><p>Know your numbers, and get reports by email on your schedule.</p>', '<h3>Rapports et tableaux de bord</h3><p>Suivez vos chiffres et recevez vos rapports par courriel, à l\'horaire voulu.</p>'),
    ('<h3>Undo and Recycle Bin</h3><p>Deleted something by mistake? Restore it in a click.</p>', '<h3>Annuler et corbeille</h3><p>Supprimé par erreur ? Restaurez-le en un clic.</p>'),
    ('<p class="eyebrow">Why Clutek</p>', '<p class="eyebrow">Pourquoi Clutek</p>'),
    ('<h2 id="why-title">A CRM that fits how you sell.</h2>', '<h2 id="why-title">Un CRM adapté à votre façon de vendre.</h2>'),
    ('<h3>Set up around your process</h3><p>We configure your stages, fields, email templates and quote templates with you, so the CRM matches how your team already works.</p>',
     '<h3>Configuré selon vos processus</h3><p>Nous configurons avec vous vos étapes, vos champs, vos modèles de courriels et de soumissions, pour que le CRM suive la façon de travailler de votre équipe.</p>'),
    ('<h3>Bring your data with you</h3><p>We import your contacts, companies and deals from spreadsheets or the CRM you use today.</p>',
     '<h3>Vos données vous suivent</h3><p>Nous importons vos contacts, comptes et occasions depuis vos tableurs ou votre CRM actuel.</p>'),
    ('<h3>Talk to the people who build it</h3><p>A local team in Montreal, in English or French, that knows the product inside out.</p>',
     '<h3>Parlez à ceux qui le conçoivent</h3><p>Une équipe locale à Montréal, en français ou en anglais, qui connaît le produit sur le bout des doigts.</p>'),
    ('<h3>Demo</h3><p>We show you the CRM with your own sales process.</p>', '<h3>Démo</h3><p>Nous vous présentons le CRM avec votre propre processus de vente.</p>'),
    ('<h3>Setup</h3><p>We configure it for your team and connect your website form.</p>', '<h3>Configuration</h3><p>Nous le configurons pour votre équipe et branchons le formulaire de votre site.</p>'),
    ('<h3>Import</h3><p>We move your data in and check it with you.</p>', '<h3>Importation</h3><p>Nous importons vos données et les validons avec vous.</p>'),
    ('<h3>Go live</h3><p>We train your team and stay with you after launch.</p>', '<h3>Mise en service</h3><p>Nous formons votre équipe et restons à vos côtés après le lancement.</p>'),
    ('<h2 id="faq-title">Common questions</h2>', '<h2 id="faq-title">Questions fréquentes</h2>'),
    ('<p class="eyebrow">Get in touch</p>', '<p class="eyebrow">Nous joindre</p>'),
    ('<h2 id="contact-title">See Clutek CRM<br><span class="grad">with your own data.</span></h2>', '<h2 id="contact-title">Découvrez Clutek CRM<br><span class="grad">avec vos propres données.</span></h2>'),
    ("<p>Book a demo and we'll walk you through the CRM using your own sales process. We reply within 24 hours. No pitch, no pressure.</p>",
     "<p>Réservez une démo : nous vous présentons le CRM avec votre propre processus de vente. Réponse en moins de 24 heures. Sans pression.</p>"),
    ('<li><span>Email</span>', '<li><span>Courriel</span>'),
    ('<li><span>Languages</span>English · Français</li>', '<li><span>Langues</span>Français · English</li>'),
    ('<label for="hp_website">Leave this field empty</label>', '<label for="hp_website">Laissez ce champ vide</label>'),
    ('<label>First name<input', '<label>Prénom<input'), ('placeholder="John"', 'placeholder="Jean"'),
    ('<label>Last name<input', '<label>Nom<input'), ('placeholder="Smith"', 'placeholder="Tremblay"'),
    ('<label>Work email<input', '<label>Courriel professionnel<input'), ('placeholder="john@company.com"', 'placeholder="jean@entreprise.com"'),
    ('<label>Company<input', '<label>Entreprise<input'), ('placeholder="Acme Corp"', 'placeholder="Acme inc."'),
    ('<label>Phone (optional)<input', '<label>Téléphone (facultatif)<input'),
    ('<label>Tell us about your team<textarea', '<label>Parlez-nous de votre équipe<textarea'),
    ('placeholder="How many people sell, and what you use today..."', 'placeholder="Combien de personnes vendent, et ce que vous utilisez aujourd\'hui..."'),
    ('Book my demo →', 'Réserver ma démo →'),
    ("Sorry, your message didn't go through. Please try again, or email us at", "Désolé, votre message n'a pas été envoyé. Réessayez, ou écrivez-nous à"),
    ('Your information is sent directly and securely to our CRM.', 'Vos informations sont envoyées directement et de façon sécurisée à notre CRM.'),
    ('<span>Always a Clu ahead.</span>', '<span>Toujours un Clu d\'avance.</span>'),
    ('''      <a href="#crm">The CRM</a>
      <a href="#features">Features</a>
      <a href="#faq">FAQ</a>
      <a href="#contact">Contact</a>
      <a href="/fr/" lang="fr">Français</a>''',
     '''      <a href="#crm">Le CRM</a>
      <a href="#features">Fonctionnalités</a>
      <a href="#faq">FAQ</a>
      <a href="#contact">Nous joindre</a>
      <a href="/" lang="en">English</a>'''),
    ('<h3>Thanks, we got it.</h3>', '<h3>Merci, c\'est bien reçu.</h3>'),
    ("<p>We'll reach out within 24 hours to book your demo.</p>", '<p>Nous vous contacterons dans les 24 heures pour planifier votre démo.</p>'),
    ('<button class="btn" id="thanksClose">Back to the site</button>', '<button class="btn" id="thanksClose">Retour au site</button>'),
]

FAQ = [
    ("Qu'est-ce que Clutek CRM ?",
     "Clutek CRM est un CRM conçu par Clutek à Montréal pour les équipes de vente en croissance. Prospects, contacts, comptes, occasions, "
     "courriels, soumissions, tâches et calendrier sont réunis au même endroit, pour que votre équipe sache toujours quoi faire ensuite."),
    ("Les prospects de mon site web peuvent-ils arriver directement dans le CRM ?",
     "Oui. Clutek CRM vous fournit un formulaire web vers prospect pour votre site. Chaque envoi crée un prospect dans le CRM, "
     "prêt à être assigné, appelé ou ajouté à une séquence de courriels."),
    ("Peut-il envoyer des courriels de suivi automatiquement ?",
     "Oui. Les séquences envoient une série de courriels et de rappels selon l'horaire que vous choisissez, depuis votre propre domaine. "
     "Chaque courriel est consigné sur le prospect, et vous pouvez mettre une séquence en pause ou l'arrêter à tout moment."),
    ("Puis-je envoyer des soumissions et des factures depuis le CRM ?",
     "Oui. Ajoutez des produits de votre liste de prix à une occasion, créez la soumission et envoyez-la en PDF à vos couleurs. "
     "Quand le client l'accepte, envoyez la facture de la même façon, depuis la même occasion."),
    ("Pouvez-vous importer nos données d'un autre CRM ou de tableurs ?",
     "Oui. Nous importons vos contacts, comptes et occasions, et validons le résultat avec vous avant la mise en service."),
    ("Comment commencer ?",
     "Réservez une démo avec le formulaire ci-dessous ou écrivez à hello@clutek.ca. Nous répondons en moins de 24 heures et vous "
     "présentons le CRM avec votre propre processus de vente."),
]

CLIP_LABELS = {
    "dashboard": "Page d'accueil : les tâches du jour cochées une à une",
    "web-lead": "Un formulaire web crée un nouveau prospect",
    "nurture": "Le prospect est ajouté à une séquence et les courriels sont envoyés",
    "convert": "Conversion du prospect en occasion",
    "quote": "Ajout de produits et envoi d'une soumission par courriel",
    "invoice": "Envoi de la facture par courriel",
    "won": "L'occasion passe à « Gagnée » dans le pipeline",
}
