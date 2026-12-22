# French copy of the homepage: (English, French) pairs applied to head.html and body.html.
# assemble.py fails if an English string is missing, so the two versions stay in sync.
HEAD = [
    ('<html lang="en">', '<html lang="fr">'),
    ('<title>Clutek CRM | From website lead to closed deal, in one CRM</title>', '<title>Clutek CRM | Du prospect web à la vente conclue, dans un seul CRM</title>'),
    ('content="Clutek CRM: website leads, drip campaigns, deals and quotes your customers sign online, in one simple CRM. Shaped around your business, in English or French."',
     'content="Clutek CRM : prospects web, campagnes de courriels automatisés, affaires et soumissions que vos clients signent en ligne, dans un seul CRM simple, adapté à votre entreprise."'),
    ('<link rel="canonical" href="https://clutek.ca/">', '<link rel="canonical" href="https://clutek.ca/fr/">'),
    ('<meta property="og:url" content="https://clutek.ca/">', '<meta property="og:url" content="https://clutek.ca/fr/">'),
    ('<meta property="og:title" content="Clutek CRM: from website lead to closed deal">', '<meta property="og:title" content="Clutek CRM : du prospect web à la vente conclue">'),
    ('<meta property="og:description" content="Website leads, drip campaigns, deals and quotes your customers sign online, in one simple CRM shaped around your business.">',
     '<meta property="og:description" content="Prospects web, campagnes de courriels automatisés, affaires et soumissions que vos clients signent en ligne, dans un seul CRM simple, adapté à votre entreprise.">'),
    ('<meta property="og:locale" content="en_CA">\n<meta property="og:locale:alternate" content="fr_CA">', '<meta property="og:locale" content="fr_CA">\n<meta property="og:locale:alternate" content="en_CA">'),
    ('<meta name="twitter:title" content="Clutek CRM: from website lead to closed deal">', '<meta name="twitter:title" content="Clutek CRM : du prospect web à la vente conclue">'),
    ('<meta name="twitter:description" content="Website leads, drip campaigns, deals and quotes your customers sign online, in one simple CRM shaped around your business.">',
     '<meta name="twitter:description" content="Prospects web, campagnes de courriels automatisés, affaires et soumissions que vos clients signent en ligne, dans un seul CRM simple, adapté à votre entreprise.">'),
    ('"slogan": "Always a Clu ahead",', '"slogan": "Toujours un Clu d\'avance",'),
    ('"description": "A CRM for growing sales teams: website forms, drip email campaigns, leads, companies, deals and a pipeline board, products and prices, quotes signed online, invoices, tasks and calendar.",',
     '"description": "Un CRM pour les équipes de vente en croissance : formulaires de site web, campagnes de courriels automatisés, prospects, entreprises, affaires et tableau du pipeline, produits et prix, soumissions signées en ligne, factures, tâches et calendrier.",'),
    ('"inLanguage": ["en-CA", "fr-CA"]', '"inLanguage": "fr-CA"'),
]

BODY = [  # whole sections are translated first, as blocks, before shorter pairs touch them
    ('<!-- ═════════ TRY IT ═════════ -->\n<section class="try" id="try" aria-labelledby="try-title">\n  <div class="wrap">\n    <p class="eyebrow">Try it</p>\n    <h2 id="try-title">Try it with <span class="grad">your business.</span></h2>\n    <p class="lead">Pick your industry and the pipeline changes to fit. Drag a deal to the last stage, or click it to move it forward. You can even rename the stages.</p>\n    <div class="try-app" id="tryApp">\n      <div class="try-bar">\n        <div class="try-inds" role="radiogroup" aria-label="Industry"></div>\n        <div class="try-kpi"><span>Won this month</span><strong id="tryWon">$0</strong></div>\n      </div>\n      <div class="try-board" id="tryBoard" role="group" aria-label="Sales pipeline"></div>\n      <div class="try-foot"><p class="try-note">Made-up data. Your own CRM gets your stages, fields and rules.</p><button type="button" class="try-reset" id="tryReset">Start over</button></div>\n      <p class="try-toast" id="tryToast" role="status" aria-live="polite"></p>\n    </div>\n  </div>\n</section>\n',
     '<!-- ═════════ TRY IT ═════════ -->\n<section class="try" id="try" aria-labelledby="try-title">\n  <div class="wrap">\n    <p class="eyebrow">Essayez-le</p>\n    <h2 id="try-title">Essayez-le avec <span class="grad">votre entreprise.</span></h2>\n    <p class="lead">Choisissez votre secteur et le pipeline s\'adapte. Glissez une affaire jusqu\'à la dernière étape, ou cliquez dessus pour la faire avancer. Vous pouvez même renommer les étapes.</p>\n    <div class="try-app" id="tryApp">\n      <div class="try-bar">\n        <div class="try-inds" role="radiogroup" aria-label="Secteur"></div>\n        <div class="try-kpi"><span>Gagné ce mois-ci</span><strong id="tryWon">0 $</strong></div>\n      </div>\n      <div class="try-board" id="tryBoard" role="group" aria-label="Pipeline de ventes"></div>\n      <div class="try-foot"><p class="try-note">Données fictives. Votre CRM reçoit vos propres étapes, champs et règles.</p><button type="button" class="try-reset" id="tryReset">Recommencer</button></div>\n      <p class="try-toast" id="tryToast" role="status" aria-live="polite"></p>\n    </div>\n  </div>\n</section>\n'),
    ('    <p class="thanks-kicker"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>You just became a lead in Clutek CRM</p>\n    <div class="lead-card" aria-label="Your new lead">\n      <div class="lead-top"><span class="lead-obj">Lead</span><span class="lead-badge">New</span></div>\n      <p class="lead-name" id="leadName"></p>\n      <p class="lead-co" id="leadCo"></p>\n      <dl class="lead-fields">\n        <div><dt>Email</dt><dd id="leadEmail"></dd></div>\n        <div id="leadPhoneRow"><dt>Phone</dt><dd id="leadPhone"></dd></div>\n        <div><dt>Lead source</dt><dd>Website form</dd></div>\n        <div><dt>Created</dt><dd>Just now</dd></div>\n      </dl>\n      <ol class="lead-path"><li class="on">New</li><li>Contacted</li><li>Demo booked</li><li>Customer</li></ol>\n    </div>\n',
     '    <p class="thanks-kicker"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>Vous venez de devenir un prospect dans Clutek CRM</p>\n    <div class="lead-card" aria-label="Votre nouveau prospect">\n      <div class="lead-top"><span class="lead-obj">Prospect</span><span class="lead-badge">Nouveau</span></div>\n      <p class="lead-name" id="leadName"></p>\n      <p class="lead-co" id="leadCo"></p>\n      <dl class="lead-fields">\n        <div><dt>Courriel</dt><dd id="leadEmail"></dd></div>\n        <div id="leadPhoneRow"><dt>Téléphone</dt><dd id="leadPhone"></dd></div>\n        <div><dt>Source</dt><dd>Formulaire du site web</dd></div>\n        <div><dt>Créé</dt><dd>À l\'instant</dd></div>\n      </dl>\n      <ol class="lead-path"><li class="on">Nouveau</li><li>Contacté</li><li>Démo planifiée</li><li>Client</li></ol>\n    </div>\n'),
    ('<p class="hero-note">No licence fees · No per-user pricing · Yours to keep</p>',
     '<p class="hero-note">Aucuns frais de licence · Aucun prix par utilisateur · Votre CRM, à vous</p>'),
    ('<!-- ═════════ PRICING ═════════ -->\n<section class="own" id="pricing" aria-labelledby="own-title">\n  <div class="wrap">\n    <p class="eyebrow">Pricing</p>\n    <h2 id="own-title">Your CRM. <span class="grad">Yours to keep.</span></h2>\n    <p class="lead">No licences and no per-user fees. You pay once to set it up, and your CRM runs on accounts in your name.</p>\n    <div class="own-grid">\n      <div class="own-card tilt">\n        <p class="own-tag">Paid once</p>\n        <h3>Setup</h3>\n        <p class="own-price">Quoted for your business</p>\n        <p>We shape the CRM around how you sell, import your data and train your team.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Paid to the providers</p>\n        <h3>Hosting</h3>\n        <p class="own-price">Under $100 USD a month</p>\n        <p>In most cases, for your whole team. Your website, database and email accounts are in your name, and you pay those companies directly.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Optional</p>\n        <h3>Care plan</h3>\n        <p class="own-price">Only if you want it</p>\n        <p>Updates, support in French and English, and hours for changes. Or pay only for the changes you ask for.</p>\n      </div>\n    </div>\n    <ul class="own-list">\n      <li>Add your whole team at no extra cost</li>\n      <li>Export all your data anytime</li>\n    </ul>\n    <div class="calc" id="calc">\n      <div class="calc-copy">\n        <h3>What would per-user licences cost you?</h3>\n        <p>Most CRMs charge for every person on your team, every month. Try your own numbers.</p>\n      </div>\n      <div class="calc-fields">\n        <div class="calc-field"><label for="calcUsers">Users</label><input id="calcUsers" type="number" min="1" max="1000" step="1" value="10" inputmode="numeric"></div>\n        <div class="calc-field"><label for="calcPrice">Price per user, per month ($)</label><input id="calcPrice" type="number" min="0" max="1000" step="1" value="65" inputmode="decimal"></div>\n      </div>\n      <p class="calc-out" aria-live="polite"><span><span class="calc-total" id="calcTotal">$23,400</span> in licences over 3 years.</span><strong>With Clutek CRM: $0 in licences.</strong></p>\n    </div>\n    <div class="own-cta"><a class="btn" href="#contact">Get your setup quote</a></div>\n  </div>\n</section>\n',
     '<!-- ═════════ PRICING ═════════ -->\n<section class="own" id="pricing" aria-labelledby="own-title">\n  <div class="wrap">\n    <p class="eyebrow">Tarifs</p>\n    <h2 id="own-title">Votre CRM. <span class="grad">À vous, pour de bon.</span></h2>\n    <p class="lead">Aucune licence et aucuns frais par utilisateur. Vous payez la mise en place une seule fois, et votre CRM fonctionne sur des comptes à votre nom.</p>\n    <div class="own-grid">\n      <div class="own-card tilt">\n        <p class="own-tag">Payée une fois</p>\n        <h3>Mise en place</h3>\n        <p class="own-price">Sur soumission, selon votre entreprise</p>\n        <p>Nous adaptons le CRM à votre façon de vendre, importons vos données et formons votre équipe.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Payé aux fournisseurs</p>\n        <h3>Hébergement</h3>\n        <p class="own-price">Moins de 100 $ US par mois</p>\n        <p>Dans la plupart des cas, pour toute votre équipe. Vos comptes d\'hébergement, de base de données et de courriel sont à votre nom, et vous payez ces entreprises directement.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Optionnel</p>\n        <h3>Plan d\'entretien</h3>\n        <p class="own-price">Seulement si vous le voulez</p>\n        <p>Mises à jour, soutien en français et en anglais, et des heures pour vos modifications. Ou payez seulement les modifications que vous demandez.</p>\n      </div>\n    </div>\n    <ul class="own-list">\n      <li>Ajoutez toute votre équipe sans frais supplémentaires</li>\n      <li>Exportez toutes vos données en tout temps</li>\n    </ul>\n    <div class="calc" id="calc">\n      <div class="calc-copy">\n        <h3>Combien vous coûteraient des licences par utilisateur ?</h3>\n        <p>La plupart des CRM facturent chaque personne de votre équipe, chaque mois. Essayez vos propres chiffres.</p>\n      </div>\n      <div class="calc-fields">\n        <div class="calc-field"><label for="calcUsers">Utilisateurs</label><input id="calcUsers" type="number" min="1" max="1000" step="1" value="10" inputmode="numeric"></div>\n        <div class="calc-field"><label for="calcPrice">Prix par utilisateur, par mois ($)</label><input id="calcPrice" type="number" min="0" max="1000" step="1" value="65" inputmode="decimal"></div>\n      </div>\n      <p class="calc-out" aria-live="polite"><span><span class="calc-total" id="calcTotal">23 400 $</span> en licences sur 3 ans.</span><strong>Avec Clutek CRM : 0 $ en licences.</strong></p>\n    </div>\n    <div class="own-cta"><a class="btn" href="#contact">Demander une soumission</a></div>\n  </div>\n</section>\n'),
    ('<a class="skip" href="#main">Skip to content</a>', '<a class="skip" href="#main">Aller au contenu</a>'),
    ('<a class="nav-logo" href="/" aria-label="Clutek home">', '<a class="nav-logo" href="/fr/" aria-label="Accueil Clutek">'),
    ('''    <a href="#crm">The CRM</a>
    <a href="#deal-room">Deal Room</a>
    <a href="#custom">Customization</a>
    <a href="#pricing">Pricing</a>
    <a href="#features">Features</a>
    <a href="#faq">FAQ</a>
    <a href="/fr/" lang="fr" hreflang="fr-ca">FR</a>
    <a class="btn btn-sm" href="#contact">Book a demo</a>''',
     '''    <a href="#crm">Le CRM</a>
    <a href="#deal-room">Signature en ligne</a>
    <a href="#custom">Personnalisation</a>
    <a href="#pricing">Tarifs</a>
    <a href="#features">Fonctionnalités</a>
    <a href="#faq">FAQ</a>
    <a href="/" lang="en" hreflang="en-ca">EN</a>
    <a class="btn btn-sm" href="#contact">Réserver une démo</a>'''),
    ('aria-label="Open menu"', 'aria-label="Ouvrir le menu"'),
    ('<a href="#crm">The CRM</a><a href="#deal-room">Deal Room</a><a href="#custom">Customization</a><a href="#pricing">Pricing</a><a href="#features">Features</a><a href="#faq">FAQ</a><a href="/fr/" lang="fr">Français</a><a class="btn" href="#contact">Book a demo</a>',
     '<a href="#crm">Le CRM</a><a href="#deal-room">Signature en ligne</a><a href="#custom">Personnalisation</a><a href="#pricing">Tarifs</a><a href="#features">Fonctionnalités</a><a href="#faq">FAQ</a><a href="/" lang="en">English</a><a class="btn" href="#contact">Réserver une démo</a>'),
    ('<span class="tag-new">New</span>Get your quotes signed online', '<span class="tag-new">Nouveau</span>Vos soumissions signées en ligne'),
    ('<h1>From first click<br>to <span class="grad">closed deal.</span></h1>', '<h1>Du premier clic<br>à la <span class="grad">vente conclue.</span></h1>'),
    ('Capture leads from your website, nurture them with drip campaigns, send quotes your customers sign online, and close deals, in one CRM shaped around your business.',
     'Captez les prospects de votre site web, nourrissez-les avec des campagnes de courriels automatisés, envoyez des soumissions que vos clients signent en ligne et concluez vos ventes, dans un CRM taillé pour votre entreprise.'),
    ('<a class="btn" href="#crm">See it in action</a>', '<a class="btn" href="#crm">Voir le CRM en action</a>'),
    ('<a class="btn btn-ghost" href="#contact">Book a demo</a>', '<a class="btn btn-ghost" href="#contact">Réserver une démo</a>'),
    ('aria-label="Clutek CRM, step by step"', 'aria-label="Clutek CRM, étape par étape"'),
    ("<strong>Start your day with a plan</strong><em>Your pipeline, today's to-dos and what needs attention, on one home page. Tick tasks off as you go.</em>",
     "<strong>Commencez la journée avec un plan</strong><em>Votre pipeline, vos tâches du jour et ce qui demande votre attention, sur une seule page d'accueil. Cochez vos tâches au fil de la journée.</em>"),
    ('<strong>Website visitors become leads</strong><em>Someone fills in the form on your website and a new lead appears in the CRM, ready to work.</em>',
     '<strong>Vos visiteurs deviennent des prospects</strong><em>Quelqu\'un remplit le formulaire de votre site et un nouveau prospect apparaît dans le CRM, prêt à être traité.</em>'),
    ('<strong>Drip campaigns, sent for you</strong><em>Add the lead to a drip campaign. The CRM sends each email on schedule and logs it on the lead.</em>',
     '<strong>Des campagnes de courriels envoyées pour vous</strong><em>Ajoutez le prospect à une campagne de courriels automatisés. Le CRM envoie chaque courriel au bon moment et le consigne sur le prospect.</em>'),
    ('<strong>Turn the lead into a deal</strong><em>When the lead is ready, one click creates the company, the contact and the deal.</em>',
     '<strong>Du prospect à l\'affaire</strong><em>Quand le prospect est prêt, un clic crée l\'entreprise, le contact et l\'affaire.</em>'),
    ('<strong>Quote with your own products</strong><em>Pick products from your price list, create the quote and email your customer a private link.</em>',
     '<strong>Une soumission avec vos produits</strong><em>Choisissez vos produits dans votre liste de prix, créez la soumission et envoyez un lien privé à votre client par courriel.</em>'),
    ('<strong>They sign it online</strong><em>In the Deal Room, your customer opens the link, reads the quote and signs it. No account needed.</em>',
     '<strong>Votre client signe en ligne</strong><em>Dans son Espace client, il ouvre le lien, lit la soumission et la signe. Aucun compte à créer.</em>'),
    ('<strong>The deal closes itself</strong><em>You get a notification, you both get the signed PDF, and the deal moves to won in your pipeline.</em>',
     '<strong>L\'affaire se conclut toute seule</strong><em>Vous recevez une notification, chacun reçoit le PDF signé, et l\'affaire passe à « gagnée » dans votre pipeline.</em>'),
    ('Real screen recordings of Clutek CRM, shown with a demo company and made-up data.',
     'Vraies captures vidéo de Clutek CRM, avec une entreprise de démonstration et des données fictives.'),
    ('<p class="eyebrow"><span class="tag-new">New</span>The Deal Room</p>', '<p class="eyebrow"><span class="tag-new">Nouveau</span>L\'Espace client</p>'),
    ('Send a link.<br><span class="signed">Get it signed.<svg', 'Envoyez un lien.<br><span class="signed">C\'est signé.<svg'),
    ('Your customer opens the quote on a private page, reads it and signs it on the spot. No account, no printing, no scanning.',
     'Votre client ouvre la soumission sur une page privée, la lit et la signe sur-le-champ. Aucun compte à créer, rien à imprimer, rien à numériser.'),
    ('<small>In your CRM</small><strong>Your quote was opened</strong>', '<small>Dans votre CRM</small><strong>Votre soumission a été ouverte</strong>'),
    ('<small>In your CRM</small><strong>Claire Bergeron signed the quote</strong>', '<small>Dans votre CRM</small><strong>Camille Tremblay a signé la soumission</strong>'),
    ('<span>Harbourline – Fleet tracking 2027</span>', '<span>Transports Boréal – Suivi de flotte 2027</span>'),
    ('<small>In your pipeline</small><strong>$109,500 won</strong><span>Harbourline Freight – Fleet tracking</span>', '<small>Dans votre pipeline</small><strong>79 500 $ gagnés</strong><span>Transports Boréal – Suivi de flotte</span>'),
    ('<p class="room-cap">Your customer\'s phone<button type="button" id="roomPause" aria-label="Pause the video"', '<p class="room-cap">Le téléphone de votre client<button type="button" id="roomPause" aria-label="Mettre la vidéo en pause"'),
    ('<strong>They open your link</strong><em>Your quote, your logo and a note from you, on a phone or a computer.</em>',
     '<strong>Votre client ouvre le lien</strong><em>Votre soumission, votre logo et un mot de votre part, sur téléphone ou ordinateur.</em>'),
    ('<strong>They sign with a finger</strong><em>Or they type their name, if they prefer. What they sign is exactly the quote they read.</em>',
     '<strong>Il signe avec le doigt</strong><em>Ou il tape son nom, s\'il préfère. Il signe exactement la soumission qu\'il a lue.</em>'),
    ('<strong>A code confirms it\'s them</strong><em>The 6-digit code goes only to the email address you chose, and it works for 10 minutes.</em>',
     '<strong>Un code confirme son identité</strong><em>Le code à 6 chiffres est envoyé seulement à l\'adresse que vous avez choisie. Il expire après 10 minutes.</em>'),
    ('<strong>The deal moves to won</strong><em>By itself. You both get the signed PDF, which shows who signed it and when.</em>',
     '<strong>L\'affaire passe à « gagnée »</strong><em>Toute seule. Chacun reçoit le PDF signé, qui indique qui a signé et quand.</em>'),
    ('>See it with your own quote</a>', '>Voyez-le avec votre soumission</a>'),
    ('<strong>You know when they open it</strong>A notification in your CRM, the moment they look at your quote.', '<strong>Vous savez quand elle est ouverte</strong>Une notification dans votre CRM, dès que votre client regarde la soumission.'),
    ('<strong>English or French</strong>You choose the language of the page and the emails for each customer.', '<strong>En français ou en anglais</strong>Vous choisissez la langue de la page et des courriels pour chaque client.'),
    ('<strong>You stay in control</strong>Set the last day to sign, send a new version or turn the link off.', '<strong>Vous gardez le contrôle</strong>Fixez la date limite pour signer, envoyez une nouvelle version ou désactivez le lien.'),
    ('<strong>Part of your CRM</strong>No separate e-signature subscription to pay for.', '<strong>Inclus dans votre CRM</strong>Aucun abonnement de signature électronique à payer en plus.'),
    ('Real screen recording of the Deal Room, shown with a demo company and made-up data.', 'Vraie capture vidéo de l\'Espace client, avec une entreprise de démonstration et des données fictives.'),
    ('<p class="eyebrow">Made for your business</p>', '<p class="eyebrow">Fait pour votre entreprise</p>'),
    ('<h2 id="custom-title">Shaped around your business.<br><span class="grad">Not set in stone.</span></h2>',
     '<h2 id="custom-title">Taillé pour votre entreprise.<br><span class="grad">Rien n\'est figé.</span></h2>'),
    ("<p class=\"lead\">Every business sells differently. Clutek CRM is customized for each client, so it fits the way you work instead of forcing you into someone else's process.</p>",
     "<p class=\"lead\">Chaque entreprise vend à sa façon. Clutek CRM est personnalisé pour chaque client : il s'adapte à votre façon de travailler, au lieu de vous imposer le processus de quelqu'un d'autre.</p>"),
    ('<li><strong>Your own data</strong>Track what your business runs on: projects, shipments, properties, contracts, with the details you need.</li>',
     '<li><strong>Vos propres données</strong>Suivez ce qui fait tourner votre entreprise : projets, expéditions, immeubles, contrats, avec les détails dont vous avez besoin.</li>'),
    ('<li><strong>Your sales stages</strong>Stages and step-by-step guidance that match how you really sell.</li>',
     '<li><strong>Vos étapes de vente</strong>Des étapes et des repères pas à pas qui suivent votre vraie façon de vendre.</li>'),
    ('<li><strong>Your screens</strong>Each team sees the information and buttons it needs, and nothing else.</li>',
     '<li><strong>Vos écrans</strong>Chaque équipe voit l\'information et les boutons dont elle a besoin, rien de plus.</li>'),
    ('<li><strong>Your rules and automation</strong>Checks that keep your data clean, new leads sent to the right person, and automation that runs your process for you.</li>',
     '<li><strong>Vos règles et automatisations</strong>Des contrôles qui gardent vos données propres, des nouveaux prospects envoyés à la bonne personne et des automatisations qui font rouler votre processus pour vous.</li>'),
    ('<li><strong>Your documents</strong>Quote, invoice and email templates in your brand.</li>',
     '<li><strong>Vos documents</strong>Modèles de soumission, de facture et de courriel à vos couleurs.</li>'),
    ('<li><strong>Your access</strong>Roles and permissions decide who sees and edits what.</li>',
     '<li><strong>Vos accès</strong>Les rôles et les autorisations décident qui voit et modifie quoi.</li>'),
    ('<p class="custom-end">And when your business changes, the CRM changes with it.</p>',
     '<p class="custom-end">Et quand votre entreprise change, le CRM change avec elle.</p>'),
    ('aria-label="Example businesses"', 'aria-label="Exemples d\'entreprises"'),
    ('data-biz="0">Logistics</button>', 'data-biz="0">Logistique</button>'),
    ('data-biz="2">Professional services</button>', 'data-biz="2">Services professionnels</button>'),
    ('<span class="obj">Shipment</span>', '<span class="obj">Expédition</span>'),
    ('<li>Quote</li><li>Booked</li><li>In transit</li><li>Delivered</li><li>Invoiced</li>', '<li>Soumission</li><li>Réservée</li><li>En route</li><li>Livrée</li><li>Facturée</li>'),
    ('<dt>Trucks</dt>', '<dt>Camions</dt>'), ('<dt>Pickup window</dt><dd>Jan 12, 8 to 10 AM</dd>', '<dt>Plage de collecte</dt><dd>12 janv., 8 h à 10 h</dd>'),
    ('<dt>Hazardous goods</dt><dd>No</dd>', '<dt>Matières dangereuses</dt><dd>Non</dd>'), ('<dt>Driver</dt>', '<dt>Chauffeur</dt>'),
    ('<b>Automation</b>When a shipment is delivered, an invoicing task goes to accounting.', '<b>Automatisation</b>Quand une expédition est livrée, une tâche de facturation est envoyée à la comptabilité.'),
    ('<span class="obj">Project</span><h3>Rosemont triplex renovation</h3>', '<span class="obj">Projet</span><h3>Rénovation d\'un triplex à Rosemont</h3>'),
    ('<li>Site visit</li><li>Estimate</li><li>Permit</li><li>Build</li><li>Handover</li>', '<li>Visite</li><li>Estimation</li><li>Permis</li><li>Travaux</li><li>Livraison</li>'),
    ('<dt>Site address</dt>', '<dt>Adresse du chantier</dt>'), ('<dt>Area</dt><dd>2,400 sq ft</dd>', '<dt>Superficie</dt><dd>2 400 pi²</dd>'),
    ('<dt>Permit number</dt>', '<dt>Numéro de permis</dt>'), ('<dt>Site lead</dt>', '<dt>Chargé de chantier</dt>'),
    ("<b>Rule</b>A project can't move to Build without a permit number.", "<b>Règle</b>Un projet ne peut pas passer à « Travaux » sans numéro de permis."),
    ('<span class="obj">Engagement</span><h3>Annual audit 2027</h3>', '<span class="obj">Mandat</span><h3>Audit annuel 2027</h3>'),
    ('<li>Discovery</li><li>Proposal</li><li>Signed</li><li>Delivery</li><li>Renewal</li>', '<li>Découverte</li><li>Proposition</li><li>Signé</li><li>Réalisation</li><li>Renouvellement</li>'),
    ('<dt>Retainer hours</dt>', '<dt>Heures prévues</dt>'), ('<dt>Hours used</dt>', '<dt>Heures utilisées</dt>'),
    ('<dt>Partner in charge</dt>', '<dt>Associé responsable</dt>'), ('<dt>Renewal date</dt><dd>Dec 1, 2027</dd>', '<dt>Renouvellement</dt><dd>1er déc. 2027</dd>'),
    ("<b>Routing</b>New audit requests go straight to the audit team.", "<b>Acheminement</b>Les nouvelles demandes d'audit vont directement à l'équipe d'audit."),
    ('Examples with made-up data. Same CRM, set up three different ways.', 'Exemples avec des données fictives. Le même CRM, configuré de trois façons.'),
    ('<p class="eyebrow">And a lot more</p>', '<p class="eyebrow">Et bien plus</p>'),
    ('<h2 id="caps-title">Everything your team needs.<br><span class="grad">Nothing it doesn\'t.</span></h2>',
     '<h2 id="caps-title">Tout ce dont votre équipe a besoin.<br><span class="grad">Rien de superflu.</span></h2>'),
    ('<h3>Pipeline board</h3><p>See every deal by stage, with totals that update as deals move.</p>', '<h3>Tableau du pipeline</h3><p>Chaque affaire par étape, avec des totaux qui se mettent à jour quand elles avancent.</p>'),
    ('<h3>Email built in</h3><p>Write, send and save emails from any lead, contact or deal, with templates and your signature.</p>', '<h3>Courriel intégré</h3><p>Rédigez, envoyez et enregistrez vos courriels depuis un prospect, un contact ou une affaire, avec modèles et signature.</p>'),
    ('<h3>Drip campaigns</h3><p>Automatic emails, calls and reminders on the schedule you set.</p>', '<h3>Campagnes de courriels automatisés</h3><p>Courriels, appels et rappels automatiques, selon l\'horaire que vous choisissez.</p>'),
    ('<h3>Products and prices</h3><p>Your products and prices, ready to add to any deal or quote.</p>', '<h3>Produits et prix</h3><p>Vos produits et vos prix, prêts à ajouter à une affaire ou une soumission.</p>'),
    ('<h3>Tasks and calendar</h3><p>To-dos, meetings and reminders, linked to the right lead or deal.</p>', '<h3>Tâches et calendrier</h3><p>Tâches, rencontres et rappels, liés au bon prospect ou à la bonne affaire.</p>'),
    ('<h3>Search everything</h3><p>One search box finds leads, contacts, companies and deals as you type.</p>', '<h3>Recherche globale</h3><p>Une seule barre de recherche trouve prospects, contacts, entreprises et affaires pendant que vous tapez.</p>'),
    ('<h3>Reports and dashboards</h3><p>Know your numbers, and get reports by email on your schedule.</p>', '<h3>Rapports et tableaux de bord</h3><p>Suivez vos chiffres et recevez vos rapports par courriel, à l\'horaire voulu.</p>'),
    ('<h3>Undo and restore</h3><p>Deleted something by mistake? Restore it in a click.</p>', '<h3>Annuler et restaurer</h3><p>Supprimé par erreur ? Restaurez-le en un clic.</p>'),
    ('<p class="eyebrow">Why Clutek</p>', '<p class="eyebrow">Pourquoi Clutek</p>'),
    ('<h2 id="why-title">A CRM that fits how you sell.</h2>', '<h2 id="why-title">Un CRM adapté à votre façon de vendre.</h2>'),
    ('<h3>Set up around your process</h3><p>We configure your stages, fields, email templates and quote templates with you, so the CRM matches how your team already works.</p>',
     '<h3>Configuré selon vos processus</h3><p>Nous configurons avec vous vos étapes, vos champs, vos modèles de courriels et de soumissions, pour que le CRM suive la façon de travailler de votre équipe.</p>'),
    ('<h3>Bring your data with you</h3><p>We import any data you have, not just contacts, companies and deals: products, projects, orders, assets or anything else you track, from spreadsheets or the CRM you use today.</p>',
     '<h3>Vos données vous suivent</h3><p>Nous importons toutes vos données, pas seulement les contacts, entreprises et affaires : produits, projets, commandes, équipements ou tout ce que vous suivez, depuis vos tableurs ou votre CRM actuel.</p>'),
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
      <a href="#deal-room">Deal Room</a>
      <a href="#pricing">Pricing</a>
      <a href="#features">Features</a>
      <a href="#faq">FAQ</a>
      <a href="#contact">Contact</a>
      <a href="/fr/" lang="fr">Français</a>''',
     '''      <a href="#crm">Le CRM</a>
      <a href="#deal-room">Signature en ligne</a>
      <a href="#pricing">Tarifs</a>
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
     "Clutek CRM est un CRM conçu par Clutek pour les équipes de vente en croissance. Prospects, contacts, entreprises, affaires, "
     "courriels, soumissions, tâches et calendrier sont réunis au même endroit, pour que votre équipe sache toujours quoi faire ensuite."),
    ("Clutek CRM peut-il être personnalisé pour notre entreprise ?",
     "Oui, c'est tout l'intérêt. Nous configurons les données que vous suivez, vos étapes de vente, vos écrans, vos règles, "
     "automatisations, ainsi que vos modèles de soumission et de courriel. Quand votre entreprise change, le CRM change avec elle."),
    ("Sommes-nous vraiment propriétaires de notre CRM ?",
     "Oui. Votre copie du CRM fonctionne sur des comptes d'hébergement, de base de données et de courriel à votre nom, et vous pouvez "
     "exporter toutes vos données en tout temps. Il n'y a aucuns frais de licence."),
    ("Combien paierons-nous chaque mois ?",
     "Seulement l'hébergement, que vous payez directement aux fournisseurs : généralement moins de 100 $ US par mois pour toute votre équipe, "
     "peu importe le nombre d'utilisateurs. Un plan d'entretien pour les mises à jour, le soutien et les modifications est optionnel."),
    ("Les prospects de mon site web peuvent-ils arriver directement dans le CRM ?",
     "Oui. Clutek CRM vous fournit un formulaire de contact à placer sur votre site. Chaque envoi crée un prospect dans le CRM, "
     "prêt à être assigné, appelé ou ajouté à une campagne de courriels automatisés."),
    ("Peut-il gérer des campagnes de courriels automatisés ?",
     "Oui. Les campagnes envoient une série de courriels et de rappels selon l'horaire que vous choisissez, depuis votre propre domaine. "
     "Chaque courriel est consigné sur le prospect, et vous pouvez mettre une campagne en pause ou l'arrêter à tout moment."),
    ("Puis-je envoyer des soumissions et des factures depuis le CRM ?",
     "Oui. Ajoutez des produits de votre liste de prix à une affaire, créez la soumission, puis envoyez-la par courriel : un lien privé "
     "que votre client peut signer, ou un PDF à vos couleurs. Les factures partent de la même façon, depuis la même affaire."),
    ("Comment un client signe-t-il une soumission dans l'Espace client ?",
     "Vous lui envoyez un lien privé. Il ouvre la soumission sur son téléphone ou son ordinateur, sans créer de compte, puis tape ou dessine "
     "sa signature et entre un code à 6 chiffres reçu par courriel. Chacun reçoit le PDF signé, qui indique qui a signé et quand, et l'affaire "
     "passe à « gagnée » toute seule. Certains documents, comme les actes notariés, exigent plus que ce type de signature : en cas de doute, "
     "demandez à votre avocat."),
    ("Pouvez-vous importer nos données d'un autre CRM ou de tableurs ?",
     "Oui. Nous pouvons importer n'importe quel ensemble de données, pas seulement les contacts, entreprises et affaires : produits, projets, commandes, équipements, historique ou tout ce que vous suivez. Nous validons le résultat avec vous avant la mise en service."),
    ("Comment commencer ?",
     "Réservez une démo avec le formulaire ci-dessous ou écrivez à hello@clutek.ca. Nous répondons en moins de 24 heures et vous "
     "présentons le CRM avec votre propre processus de vente."),
]

CLIP_LABELS = {
    "dashboard": "Page d'accueil : les tâches du jour cochées une à une",
    "web-lead": "Un formulaire web crée un nouveau prospect",
    "nurture": "Le prospect est ajouté à une campagne automatisée et les courriels sont envoyés",
    "convert": "Le prospect devient une affaire",
    "quote": "Ajout de produits, puis envoi de la soumission par un lien privé",
    "deal-room": "Le client ouvre la soumission, la signe et confirme avec un code",
    "won": "La soumission signée fait passer l'affaire à « gagnée » dans le pipeline",
}

ROOM_LABELS = ("Un client lit une soumission sur son téléphone, la signe avec le doigt et entre le code reçu par courriel",
               "Dernière page du PDF signé : la signature, qui a signé, quand, et ce qui s'est passé")
