# French copy of the homepage: (English, French) pairs applied to head.html and body.html.
# assemble.py fails if an English string is missing, so the two versions stay in sync.
HEAD = [
    ('<html lang="en">', '<html lang="fr">'),
    ('<title>Clutek CRM | From website lead to closed deal, in one CRM</title>', '<title>Clutek CRM | Du premier contact à la vente conclue, dans un seul CRM</title>'),
    ('content="Clutek CRM: website leads, drip campaigns, deals and quotes your customers sign online, in one simple CRM. Shaped around your business, in English or French."',
     'content="Clutek CRM : les prospects de votre site web, des courriels de suivi automatiques, vos ventes et des soumissions que vos clients signent en ligne. Un seul CRM simple, adapté à votre entreprise."'),
    ('<link rel="canonical" href="https://clutek.ca/">', '<link rel="canonical" href="https://clutek.ca/fr/">'),
    ('<meta property="og:url" content="https://clutek.ca/">', '<meta property="og:url" content="https://clutek.ca/fr/">'),
    ('<meta property="og:title" content="Clutek CRM: from website lead to closed deal">', '<meta property="og:title" content="Clutek CRM : du premier contact à la vente conclue">'),
    ('<meta property="og:description" content="Website leads, drip campaigns, deals and quotes your customers sign online, in one simple CRM shaped around your business.">',
     '<meta property="og:description" content="Les prospects de votre site web, des courriels de suivi automatiques, vos ventes et des soumissions signées en ligne. Un seul CRM simple, adapté à votre entreprise.">'),
    ('<meta property="og:locale" content="en_CA">\n<meta property="og:locale:alternate" content="fr_CA">', '<meta property="og:locale" content="fr_CA">\n<meta property="og:locale:alternate" content="en_CA">'),
    ('<meta name="twitter:title" content="Clutek CRM: from website lead to closed deal">', '<meta name="twitter:title" content="Clutek CRM : du premier contact à la vente conclue">'),
    ('<meta name="twitter:description" content="Website leads, drip campaigns, deals and quotes your customers sign online, in one simple CRM shaped around your business.">',
     '<meta name="twitter:description" content="Les prospects de votre site web, des courriels de suivi automatiques, vos ventes et des soumissions signées en ligne. Un seul CRM simple, adapté à votre entreprise.">'),
    ('"slogan": "Always a Clu ahead",', '"slogan": "Toujours un Clu d\'avance",'),
    ('"description": "A CRM for growing sales teams: website forms, drip email campaigns, leads, companies, deals and a pipeline board, products and prices, quotes signed online, invoices, tasks and calendar.",',
     '"description": "Un CRM pour les équipes de vente en croissance : formulaires de site web, campagnes de courriels automatisés, prospects, entreprises, affaires et tableau du pipeline, produits et prix, soumissions signées en ligne, factures, tâches et calendrier.",'),
    ('"inLanguage": ["en-CA", "fr-CA"]', '"inLanguage": "fr-CA"'),
]

BODY = [  # whole sections are translated first, as blocks, before shorter pairs touch them
    ('<!-- ═════════ TRY IT ═════════ -->\n<section class="try" id="try" aria-labelledby="try-title">\n  <div class="wrap">\n    <p class="eyebrow">Try it</p>\n    <h2 id="try-title">Try it with <span class="grad">your business.</span></h2>\n    <p class="lead">Pick your industry and the pipeline changes to fit. Drag a deal to the last stage, or click it to move it forward. You can even rename the stages.</p>\n    <div class="try-app" id="tryApp">\n      <div class="try-bar">\n        <div class="try-inds" role="radiogroup" aria-label="Industry"></div>\n        <div class="try-kpi"><span>Won this month</span><strong id="tryWon">$0</strong></div>\n      </div>\n      <div class="try-board" id="tryBoard" role="group" aria-label="Sales pipeline"></div>\n      <div class="try-foot"><p class="try-note">Made-up data. Your own CRM gets your stages, fields and rules.</p><button type="button" class="try-reset" id="tryReset">Start over</button></div>\n      <p class="try-toast" id="tryToast" role="status" aria-live="polite"></p>\n    </div>\n  </div>\n</section>\n',
     '<!-- ═════════ TRY IT ═════════ -->\n<section class="try" id="try" aria-labelledby="try-title">\n  <div class="wrap">\n    <p class="eyebrow">À vous de jouer</p>\n    <h2 id="try-title">Essayez-le avec <span class="grad">votre secteur.</span></h2>\n    <p class="lead">Choisissez votre secteur et le pipeline change. Glissez une vente jusqu\'à la dernière étape, ou cliquez dessus pour la faire avancer. Vous pouvez même renommer les étapes.</p>\n    <div class="try-app" id="tryApp">\n      <div class="try-bar">\n        <div class="try-inds" role="radiogroup" aria-label="Secteur"></div>\n        <div class="try-kpi"><span>Gagné ce mois-ci</span><strong id="tryWon">0 $</strong></div>\n      </div>\n      <div class="try-board" id="tryBoard" role="group" aria-label="Pipeline de ventes"></div>\n      <div class="try-foot"><p class="try-note">Données fictives. Votre vrai CRM aura vos propres étapes, champs et règles.</p><button type="button" class="try-reset" id="tryReset">Recommencer</button></div>\n      <p class="try-toast" id="tryToast" role="status" aria-live="polite"></p>\n    </div>\n  </div>\n</section>\n'),
    ('    <p class="thanks-kicker"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>You just became a lead in Clutek CRM</p>\n    <div class="lead-card" aria-label="Your new lead">\n      <div class="lead-top"><span class="lead-obj">Lead</span><span class="lead-badge">New</span></div>\n      <p class="lead-name" id="leadName"></p>\n      <p class="lead-co" id="leadCo"></p>\n      <dl class="lead-fields">\n        <div><dt>Email</dt><dd id="leadEmail"></dd></div>\n        <div id="leadPhoneRow"><dt>Phone</dt><dd id="leadPhone"></dd></div>\n        <div><dt>Lead source</dt><dd>Website form</dd></div>\n        <div><dt>Created</dt><dd>Just now</dd></div>\n      </dl>\n      <ol class="lead-path"><li class="on">New</li><li>Contacted</li><li>Demo booked</li><li>Customer</li></ol>\n    </div>\n',
     '    <p class="thanks-kicker"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>Vous êtes maintenant un prospect dans Clutek CRM</p>\n    <div class="lead-card" aria-label="Votre nouveau prospect">\n      <div class="lead-top"><span class="lead-obj">Prospect</span><span class="lead-badge">Nouveau</span></div>\n      <p class="lead-name" id="leadName"></p>\n      <p class="lead-co" id="leadCo"></p>\n      <dl class="lead-fields">\n        <div><dt>Courriel</dt><dd id="leadEmail"></dd></div>\n        <div id="leadPhoneRow"><dt>Téléphone</dt><dd id="leadPhone"></dd></div>\n        <div><dt>Provenance</dt><dd>Formulaire du site web</dd></div>\n        <div><dt>Créé</dt><dd>À l\'instant</dd></div>\n      </dl>\n      <ol class="lead-path"><li class="on">Nouveau</li><li>Contacté</li><li>Démo planifiée</li><li>Client</li></ol>\n    </div>\n'),
    ('<p class="hero-note">No licence fees · No per-user pricing · Yours to keep</p>',
     '<p class="hero-note">Aucuns frais de licence · Aucuns frais par utilisateur · Le CRM vous appartient</p>'),
    ('<!-- ═════════ PRICING ═════════ -->\n<section class="own" id="pricing" aria-labelledby="own-title">\n  <div class="wrap">\n    <p class="eyebrow">Pricing</p>\n    <h2 id="own-title">Your CRM. <span class="grad">Yours to keep.</span></h2>\n    <p class="lead">No licences and no per-user fees. You pay once to set it up, and your CRM runs on accounts in your name.</p>\n    <div class="own-grid">\n      <div class="own-card tilt">\n        <p class="own-tag">Paid once</p>\n        <h3>Setup</h3>\n        <p class="own-price">Quoted for your business</p>\n        <p>We shape the CRM around how you sell, import your data and train your team.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Paid to the providers</p>\n        <h3>Hosting</h3>\n        <p class="own-price">Under $100 USD a month</p>\n        <p>In most cases, for your whole team. Your website, database and email accounts are in your name, and you pay those companies directly.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Optional</p>\n        <h3>Care plan</h3>\n        <p class="own-price">Only if you want it</p>\n        <p>Updates, support in French and English, and hours for changes. Or pay only for the changes you ask for.</p>\n      </div>\n    </div>\n    <ul class="own-list">\n      <li>Add your whole team at no extra cost</li>\n      <li>Export all your data anytime</li>\n    </ul>\n    <div class="calc" id="calc">\n      <div class="calc-copy">\n        <h3>What would per-user licences cost you?</h3>\n        <p>Most CRMs charge for every person on your team, every month. Try your own numbers.</p>\n      </div>\n      <div class="calc-fields">\n        <div class="calc-field"><label for="calcUsers">Users</label><input id="calcUsers" type="number" min="1" max="1000" step="1" value="10" inputmode="numeric"></div>\n        <div class="calc-field"><label for="calcPrice">Price per user, per month ($)</label><input id="calcPrice" type="number" min="0" max="1000" step="1" value="65" inputmode="decimal"></div>\n      </div>\n      <p class="calc-out" aria-live="polite"><span><span class="calc-total" id="calcTotal">$23,400</span> in licences over 3 years.</span><strong>With Clutek CRM: $0 in licences.</strong></p>\n    </div>\n    <div class="own-cta"><a class="btn" href="#contact">Get your setup quote</a></div>\n  </div>\n</section>\n',
     '<!-- ═════════ PRICING ═════════ -->\n<section class="own" id="pricing" aria-labelledby="own-title">\n  <div class="wrap">\n    <p class="eyebrow">Tarifs</p>\n    <h2 id="own-title">Votre CRM. <span class="grad">Il vous appartient.</span></h2>\n    <p class="lead">Pas de licence, pas de frais par utilisateur. Vous payez l\'installation une seule fois, et votre CRM fonctionne sur des comptes à votre nom.</p>\n    <div class="own-grid">\n      <div class="own-card tilt">\n        <p class="own-tag">Payée une seule fois</p>\n        <h3>Installation</h3>\n        <p class="own-price">Prix selon votre projet</p>\n        <p>Nous adaptons le CRM à votre façon de vendre, nous importons vos données et nous formons votre équipe.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Payé aux fournisseurs</p>\n        <h3>Hébergement</h3>\n        <p class="own-price">Moins de 100 $ US par mois</p>\n        <p>Pour toute votre équipe, dans la plupart des cas. Les comptes d\'hébergement, de base de données et de courriel sont à votre nom, et vous payez ces fournisseurs directement.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Facultatif</p>\n        <h3>Forfait de soutien</h3>\n        <p class="own-price">Seulement si vous en voulez un</p>\n        <p>Mises à jour, soutien en français et en anglais, et des heures réservées à vos modifications. Sinon, vous payez seulement les changements que vous demandez.</p>\n      </div>\n    </div>\n    <ul class="own-list">\n      <li>Ajoutez toute votre équipe sans frais supplémentaires</li>\n      <li>Exportez toutes vos données en tout temps</li>\n    </ul>\n    <div class="calc" id="calc">\n      <div class="calc-copy">\n        <h3>Combien vous coûteraient des licences par utilisateur ?</h3>\n        <p>La plupart des CRM vous font payer pour chaque utilisateur, chaque mois. Faites le calcul avec vos chiffres.</p>\n      </div>\n      <div class="calc-fields">\n        <div class="calc-field"><label for="calcUsers">Utilisateurs</label><input id="calcUsers" type="number" min="1" max="1000" step="1" value="10" inputmode="numeric"></div>\n        <div class="calc-field"><label for="calcPrice">Prix par utilisateur, par mois ($)</label><input id="calcPrice" type="number" min="0" max="1000" step="1" value="65" inputmode="decimal"></div>\n      </div>\n      <p class="calc-out" aria-live="polite"><span><span class="calc-total" id="calcTotal">23 400 $</span> en licences sur 3 ans.</span><strong>Avec Clutek CRM : 0 $ en licences.</strong></p>\n    </div>\n    <div class="own-cta"><a class="btn" href="#contact">Obtenir mon prix</a></div>\n  </div>\n</section>\n'),
    ('<a class="skip" href="#main">Skip to content</a>', '<a class="skip" href="#main">Aller au contenu</a>'),
    ('<a class="nav-logo" href="/" aria-label="Clutek home">', '<a class="nav-logo" href="/fr/" aria-label="Accueil Clutek">'),
    ('''    <a href="#crm">The CRM</a>
    <a href="#deal-room">Deal Room</a>
    <a href="#custom">Customization</a>
    <a href="#pricing">Pricing</a>
    <a href="#faq">FAQ</a>
    <a href="/fr/" lang="fr" hreflang="fr-ca">FR</a>
    <a class="btn btn-sm" href="#contact">Book a demo</a>''',
     '''    <a href="#crm">Le CRM</a>
    <a href="#deal-room">Signature en ligne</a>
    <a href="#custom">Personnalisation</a>
    <a href="#pricing">Tarifs</a>
    <a href="#faq">FAQ</a>
    <a href="/" lang="en" hreflang="en-ca">EN</a>
    <a class="btn btn-sm" href="#contact">Réserver une démo</a>'''),
    ('aria-label="Open menu"', 'aria-label="Ouvrir le menu"'),
    ('<a href="#crm">The CRM</a><a href="#deal-room">Deal Room</a><a href="#custom">Customization</a><a href="#pricing">Pricing</a><a href="#faq">FAQ</a><a href="/fr/" lang="fr">Français</a><a class="btn" href="#contact">Book a demo</a>',
     '<a href="#crm">Le CRM</a><a href="#deal-room">Signature en ligne</a><a href="#custom">Personnalisation</a><a href="#pricing">Tarifs</a><a href="#faq">FAQ</a><a href="/" lang="en">English</a><a class="btn" href="#contact">Réserver une démo</a>'),
    ('<span class="tag-new">New</span>Get your quotes signed online', '<span class="tag-new">Nouveau</span>Faites signer vos soumissions en ligne'),
    ('<h1>From first click<br>to <span class="grad">closed deal.</span></h1>', '<h1>Du premier clic<br>à la <span class="grad">vente conclue.</span></h1>'),
    ('Capture leads from your website, nurture them with drip campaigns, send quotes your customers sign online, and close deals, in one CRM shaped around your business.',
     'Recevez les demandes de votre site web, relancez vos prospects par courriel automatiquement, faites signer vos soumissions en ligne et concluez vos ventes. Tout ça dans un seul CRM, adapté à votre entreprise.'),
    ('<a class="btn" href="#crm">See it in action</a>', '<a class="btn" href="#crm">Voir le CRM en action</a>'),
    ('<a class="btn btn-ghost" href="#contact">Book a demo</a>', '<a class="btn btn-ghost" href="#contact">Réserver une démo</a>'),
    ('aria-label="Clutek CRM, step by step"', 'aria-label="Clutek CRM, étape par étape"'),
    ("<strong>Start your day with a plan</strong><em>Your pipeline, today's to-dos and what needs attention, on one home page. Tick tasks off as you go.</em>",
     "<strong>Votre journée, déjà organisée</strong><em>Votre pipeline, vos tâches du jour et ce qui demande votre attention, sur une seule page. Cochez vos tâches au fur et à mesure.</em>"),
    ('<strong>Website visitors become leads</strong><em>Someone fills in the form on your website and a new lead appears in the CRM, ready to work.</em>',
     '<strong>Vos visiteurs deviennent des prospects</strong><em>Quelqu\'un remplit le formulaire de votre site, et un nouveau prospect apparaît dans le CRM, prêt à être contacté.</em>'),
    ('<strong>Drip campaigns, sent for you</strong><em>Add the lead to a drip campaign. The CRM sends each email on schedule and logs it on the lead.</em>',
     '<strong>Des relances par courriel, automatiques</strong><em>Ajoutez le prospect à une campagne de courriels. Le CRM envoie chaque message au bon moment et le garde dans la fiche du prospect.</em>'),
    ('<strong>Turn the lead into a deal</strong><em>When the lead is ready, one click creates the company, the contact and the deal.</em>',
     '<strong>Le prospect devient une vente</strong><em>Quand le prospect est prêt, un seul clic crée l\'entreprise, le contact et l\'affaire.</em>'),
    ('<strong>Quote with your own products</strong><em>Pick products from your price list, create the quote and email your customer a private link.</em>',
     '<strong>Une soumission avec vos produits</strong><em>Choisissez vos produits dans votre liste de prix, créez la soumission et envoyez à votre client un lien privé par courriel.</em>'),
    ('<strong>They sign it online</strong><em>In the Deal Room, your customer opens the link, reads the quote and signs it. No account needed.</em>',
     '<strong>Votre client signe en ligne</strong><em>Votre client ouvre le lien, lit la soumission et la signe. Pas besoin de créer un compte.</em>'),
    ('<strong>The deal closes itself</strong><em>You get a notification, you both get the signed PDF, and the deal moves to won in your pipeline.</em>',
     '<strong>La vente se conclut d\'elle-même</strong><em>Vous êtes avisé, vous recevez tous les deux le PDF signé, et l\'affaire passe à « gagnée » dans votre pipeline.</em>'),
    ('<p class="also wrap"><strong>Also included:</strong> reports sent to your inbox, one search for everything, and a way to restore what gets deleted by mistake.</p>',
     '<p class="also wrap"><strong>Aussi inclus :</strong> des rapports reçus par courriel, une seule recherche pour tout trouver, et la récupération de ce qui a été supprimé par erreur.</p>'),
    ('Real screen recordings of Clutek CRM, shown with a demo company and made-up data.',
     'Vidéos réelles de l\'écran de Clutek CRM, avec une entreprise et des données fictives.'),
    ('<p class="eyebrow"><span class="tag-new">New</span>The Deal Room</p>', '<p class="eyebrow"><span class="tag-new">Nouveau</span>L\'Espace client</p>'),
    ('Send a link.<br><span class="signed">Get it signed.<svg', 'Envoyez un lien.<br><span class="signed">C\'est signé.<svg'),
    ('Your customer opens the quote on a private page, reads it and signs it on the spot. No account, no printing, no scanning.',
     'Votre client ouvre la soumission sur une page privée, la lit et la signe tout de suite. Pas de compte, pas d\'impression, pas de numérisation.'),
    ('<small>In your CRM</small><strong>Your quote was opened</strong>', '<small>Dans votre CRM</small><strong>Votre soumission a été ouverte</strong>'),
    ('<small>In your CRM</small><strong>Claire Bergeron signed the quote</strong>', '<small>Dans votre CRM</small><strong>Camille Tremblay a signé la soumission</strong>'),
    ('<span>Harbourline – Fleet tracking 2027</span>', '<span>Transports Boréal – Suivi de flotte 2027</span>'),
    ('<small>In your pipeline</small><strong>$109,500 won</strong><span>Harbourline Freight – Fleet tracking</span>', '<small>Dans votre pipeline</small><strong>79 500 $ gagnés</strong><span>Transports Boréal – Suivi de flotte</span>'),
    ('<p class="room-cap">Your customer\'s phone<button type="button" id="roomPause" aria-label="Pause the video"', '<p class="room-cap">Le téléphone de votre client<button type="button" id="roomPause" aria-label="Mettre la vidéo en pause"'),
    ('<strong>They open your link</strong><em>Your quote, your logo and a note from you, on a phone or a computer.</em>',
     '<strong>Votre client ouvre le lien</strong><em>Votre soumission, votre logo et un mot de votre part, sur téléphone ou ordinateur.</em>'),
    ('<strong>They sign with a finger</strong><em>Or they type their name, if they prefer. What they sign is exactly the quote they read.</em>',
     '<strong>Il signe avec le doigt</strong><em>Ou il tape son nom, s\'il préfère. Il signe exactement la soumission qu\'il vient de lire.</em>'),
    ('<strong>A code confirms it\'s them</strong><em>The 6-digit code goes only to the email address you chose, and it works for 10 minutes.</em>',
     '<strong>Un code confirme son identité</strong><em>Il reçoit un code à 6 chiffres, seulement à l\'adresse courriel que vous avez choisie. Le code est valide 10 minutes.</em>'),
    ('<strong>The deal moves to won</strong><em>By itself. You both get the signed PDF, which shows who signed it and when.</em>',
     '<strong>L\'affaire passe à « gagnée »</strong><em>Automatiquement. Vous recevez tous les deux le PDF signé, qui indique qui a signé et à quel moment.</em>'),
    ('>See it with your own quote</a>', '>Essayez-le avec votre soumission</a>'),
    ('<strong>You know when they open it</strong>A notification in your CRM, the moment they look at your quote.', '<strong>Vous savez quand il l\'ouvre</strong>Une notification dans votre CRM, dès que votre client consulte la soumission.'),
    ('<strong>English or French</strong>You choose the language of the page and the emails for each customer.', '<strong>En français ou en anglais</strong>Vous choisissez la langue de la page et des courriels pour chaque client.'),
    ('<strong>You stay in control</strong>Set the last day to sign, send a new version or turn the link off.', '<strong>Vous gardez le contrôle</strong>Choisissez la date limite de signature, envoyez une nouvelle version ou désactivez le lien.'),
    ('<strong>Part of your CRM</strong>No separate e-signature subscription to pay for.', '<strong>Inclus dans votre CRM</strong>Pas d\'abonnement de signature électronique à payer en plus.'),
    ('Real screen recording of the Deal Room, shown with a demo company and made-up data.', 'Vidéo réelle de l\'Espace client, avec une entreprise et des données fictives.'),
    ('<p class="eyebrow">Made for your business</p>', '<p class="eyebrow">Fait pour votre entreprise</p>'),
    ('<h2 id="custom-title">Shaped around your business.<br><span class="grad">Not set in stone.</span></h2>',
     '<h2 id="custom-title">Adapté à votre entreprise.<br><span class="grad">Et facile à changer.</span></h2>'),
    ("<p class=\"lead\">Every business sells differently. Clutek CRM is customized for each client, so it fits the way you work instead of forcing you into someone else's process.</p>",
     "<p class=\"lead\">Chaque entreprise vend à sa façon. Nous adaptons Clutek CRM à chaque client. C'est le CRM qui suit votre façon de travailler, et non l'inverse.</p>"),
    ('<li><strong>Your own data</strong>Track what your business runs on: projects, shipments, properties, contracts, with the details you need.</li>',
     '<li><strong>Vos propres données</strong>Gérez ce qui compte pour votre entreprise : projets, expéditions, immeubles, contrats, avec tous les détails utiles.</li>'),
    ('<li><strong>Your sales stages</strong>Stages and step-by-step guidance that match how you really sell.</li>',
     '<li><strong>Vos étapes de vente</strong>Les étapes de votre vrai processus de vente, avec des consignes claires à chacune.</li>'),
    ('<li><strong>Your screens</strong>Each team sees the information and buttons it needs, and nothing else.</li>',
     '<li><strong>Vos écrans</strong>Chaque équipe voit l\'information et les boutons dont elle a besoin, rien de plus.</li>'),
    ('<li><strong>Your rules and automation</strong>Checks that keep your data clean, new leads sent to the right person, and automation that runs your process for you.</li>',
     '<li><strong>Vos règles et automatisations</strong>Des vérifications pour garder vos données propres, chaque nouveau prospect envoyé à la bonne personne, et les tâches répétitives faites pour vous.</li>'),
    ('<li><strong>Your documents</strong>Quote, invoice and email templates in your brand.</li>',
     '<li><strong>Vos documents</strong>Modèles de soumission, de facture et de courriel avec votre logo et votre image.</li>'),
    ('<li><strong>Your access</strong>Roles and permissions decide who sees and edits what.</li>',
     '<li><strong>Vos accès</strong>Vous décidez qui peut voir et modifier quoi, selon le rôle de chacun.</li>'),
    ('<p class="custom-end">And when your business changes, the CRM changes with it.</p>',
     '<p class="custom-end">Et quand votre entreprise évolue, le CRM évolue avec elle.</p>'),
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
    ("<b>Routing</b>New audit requests go straight to the audit team.", "<b>Répartition</b>Les nouvelles demandes d'audit vont directement à l'équipe d'audit."),
    ('Examples with made-up data. Same CRM, set up three different ways.', 'Exemples avec des données fictives. Un même CRM, configuré de trois façons.'),
    ('<h2 id="faq-title">Common questions</h2>', '<h2 id="faq-title">Questions fréquentes</h2>'),
    ('<p class="eyebrow">Get in touch</p>', '<p class="eyebrow">Nous joindre</p>'),
    ('<h2 id="contact-title">See Clutek CRM<br><span class="grad">with your own data.</span></h2>', '<h2 id="contact-title">Découvrez Clutek CRM<br><span class="grad">avec vos propres données.</span></h2>'),
    ("<p>Book a demo and we'll walk you through the CRM using your own sales process. We reply within 24 hours. No pitch, no pressure.</p>",
     "<p>Réservez une démo et nous vous montrerons le CRM avec votre façon de vendre. Nous répondons en moins de 24 heures, sans engagement.</p>"),
    ('<li><span>Email</span>', '<li><span>Courriel</span>'),
    ('<li><span>Location</span>', '<li><span>Adresse</span>'),
    ('<li><span>Languages</span>English · Français</li>', '<li><span>Langues</span>Français · English</li>'),
    ('<label for="hp_website">Leave this field empty</label>', '<label for="hp_website">Laissez ce champ vide</label>'),
    ('<label>First name<input', '<label>Prénom<input'), ('placeholder="John"', 'placeholder="Jean"'),
    ('<label>Last name<input', '<label>Nom<input'), ('placeholder="Smith"', 'placeholder="Tremblay"'),
    ('<label>Work email<input', '<label>Courriel professionnel<input'), ('placeholder="john@company.com"', 'placeholder="jean@entreprise.com"'),
    ('<label>Company<input', '<label>Entreprise<input'), ('placeholder="Acme Corp"', 'placeholder="Acme inc."'),
    ('<label>Phone (optional)<input', '<label>Téléphone (facultatif)<input'),
    ('<label>Tell us about your team<textarea', '<label>Parlez-nous de votre équipe<textarea'),
    ('placeholder="How many people sell, and what you use today..."', 'placeholder="Nombre de vendeurs, outil utilisé en ce moment..."'),
    ('Book my demo →', 'Réserver ma démo →'),
    ("Sorry, your message didn't go through. Please try again, or email us at", "Désolé, votre message n'a pas été envoyé. Réessayez, ou écrivez-nous à"),
    ('Your information is sent directly and securely to our CRM.', 'Vos informations sont envoyées de façon sécurisée, directement dans notre CRM.'),
    ('<span>Always a Clu ahead.</span>', '<span>Toujours un Clu d\'avance.</span>'),
    ('''      <a href="#crm">The CRM</a>
      <a href="#deal-room">Deal Room</a>
      <a href="#pricing">Pricing</a>
      <a href="#faq">FAQ</a>
      <a href="#contact">Contact</a>
      <a href="/fr/" lang="fr">Français</a>''',
     '''      <a href="#crm">Le CRM</a>
      <a href="#deal-room">Signature en ligne</a>
      <a href="#pricing">Tarifs</a>
      <a href="#faq">FAQ</a>
      <a href="#contact">Nous joindre</a>
      <a href="/" lang="en">English</a>'''),
    ('<h3>Thanks, we got it.</h3>', '<h3>Merci, c\'est bien reçu.</h3>'),
    ("<p>We'll reach out within 24 hours to book your demo.</p>", '<p>Nous vous écrirons d\'ici 24 heures pour fixer votre démo.</p>'),
    ('<button class="btn" id="thanksClose">Back to the site</button>', '<button class="btn" id="thanksClose">Retour au site</button>'),
]

FAQ = [
    ("Qu'est-ce que Clutek CRM ?",
     "Clutek CRM est un CRM conçu par Clutek pour les équipes de vente en croissance. Prospects, contacts, entreprises, affaires, "
     "courriels, soumissions, tâches et calendrier sont réunis au même endroit, pour que votre équipe sache toujours quelle est la prochaine étape."),
    ("Clutek CRM peut-il être personnalisé pour notre entreprise ?",
     "Oui, c'est justement le but. Nous adaptons les informations que vous voulez suivre, vos étapes de vente, vos écrans, vos règles, "
     "vos automatisations et vos modèles de soumission et de courriel. Quand votre entreprise évolue, le CRM évolue avec elle."),
    ("Le CRM nous appartient-il vraiment ?",
     "Oui. Votre copie du CRM fonctionne sur des comptes d'hébergement, de base de données et de courriel à votre nom, et vous pouvez "
     "exporter toutes vos données en tout temps. Aucuns frais de licence."),
    ("Combien coûte le CRM chaque mois ?",
     "Seulement l'hébergement, que vous payez directement aux fournisseurs : généralement moins de 100 $ US par mois pour toute votre équipe, "
     "peu importe le nombre d'utilisateurs. Un forfait de soutien pour les mises à jour, l'aide et les modifications est facultatif."),
    ("Les demandes de mon site web arrivent-elles directement dans le CRM ?",
     "Oui. Clutek CRM vous fournit un formulaire de contact à placer sur votre site. Chaque envoi crée un prospect dans le CRM, "
     "prêt à être assigné, appelé ou ajouté à une campagne de courriels automatisés."),
    ("Peut-on envoyer des courriels de suivi automatiques ?",
     "Oui. Les campagnes envoient une série de courriels et de rappels selon l'horaire que vous choisissez, à partir de l'adresse courriel de votre entreprise. "
     "Chaque courriel est gardé dans la fiche du prospect, et vous pouvez mettre une campagne en pause ou l'arrêter à tout moment."),
    ("Puis-je envoyer des soumissions et des factures depuis le CRM ?",
     "Oui. Ajoutez des produits de votre liste de prix à une affaire, créez la soumission, puis envoyez-la par courriel : un lien privé "
     "que votre client peut signer, ou un PDF avec votre logo. Les factures partent de la même façon, depuis la même affaire."),
    ("Comment mon client signe-t-il une soumission en ligne ?",
     "Vous lui envoyez un lien privé. Il ouvre la soumission sur son téléphone ou son ordinateur, sans créer de compte, puis tape ou dessine "
     "sa signature et entre un code à 6 chiffres reçu par courriel. Vous recevez tous les deux le PDF signé, qui indique qui a signé et quand, et l'affaire "
     "passe à « gagnée » automatiquement. Certains documents, comme les actes notariés, exigent plus que ce type de signature : en cas de doute, "
     "demandez à votre avocat."),
    ("Pouvez-vous importer nos données d'un autre CRM ou de fichiers Excel ?",
     "Oui. Nous pouvons importer n'importe quel ensemble de données, pas seulement les contacts, entreprises et affaires : produits, projets, commandes, équipements, historique ou tout ce que vous suivez. Nous vérifions le tout avec vous avant le lancement."),
    ("Clutek peut-elle créer notre site web ou moderniser celui que nous avons ?",
     "Oui. Nous pouvons créer votre nouveau site web ou moderniser votre site actuel : plus rapide, adapté aux cellulaires, en français et en anglais. "
     "Nous pouvons aussi relier son formulaire de contact à votre CRM, pour que chaque demande devienne un prospect tout de suite."),
    ("Comment commencer ?",
     "Réservez une démo avec le formulaire ci-dessous ou écrivez à hello@clutek.ca. Nous répondons en moins de 24 heures et vous "
     "montrons le CRM avec votre façon de vendre."),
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
