# French copy of the homepage: (English, French) pairs applied to head.html and body.html.
# assemble.py fails if an English string is missing, so the two versions stay in sync.
import re

NBSP = '\u00a0'

HEAD = [
    ('<html lang="en">', '<html lang="fr">'),
    ('<title>Clutek CRM | From website lead to closed deal, in one CRM</title>', '<title>Clutek CRM | Du premier contact à la vente conclue, dans un seul CRM</title>'),
    ('content="Clutek CRM: website leads, drip campaigns, quotes prepared by an AI assistant and signed online, in one simple CRM. In English or French."',
     'content="Clutek CRM : recevez les demandes de votre site web, relancez vos prospects, préparez vos soumissions avec un assistant IA et faites-les signer en ligne."'),
    ('<link rel="canonical" href="https://clutek.ca/">', '<link rel="canonical" href="https://clutek.ca/fr/">'),
    ('<meta property="og:url" content="https://clutek.ca/">', '<meta property="og:url" content="https://clutek.ca/fr/">'),
    ('<meta property="og:title" content="Clutek CRM: from website lead to closed deal">', '<meta property="og:title" content="Clutek CRM : du premier contact à la vente conclue">'),
    ('<meta property="og:description" content="Website leads, drip campaigns, quotes prepared by an AI assistant and signed online, in one simple CRM shaped around your business.">',
     '<meta property="og:description" content="Recevez les demandes de votre site web, relancez vos prospects, préparez vos soumissions avec un assistant IA et faites-les signer en ligne.">'),
    ('<meta property="og:locale" content="en_CA">\n<meta property="og:locale:alternate" content="fr_CA">', '<meta property="og:locale" content="fr_CA">\n<meta property="og:locale:alternate" content="en_CA">'),
    ('<meta name="twitter:title" content="Clutek CRM: from website lead to closed deal">', '<meta name="twitter:title" content="Clutek CRM : du premier contact à la vente conclue">'),
    ('<meta name="twitter:description" content="Website leads, drip campaigns, quotes prepared by an AI assistant and signed online, in one simple CRM shaped around your business.">',
     '<meta name="twitter:description" content="Recevez les demandes de votre site web, relancez vos prospects, préparez vos soumissions avec un assistant IA et faites-les signer en ligne.">'),
    ('"slogan": "Always a Clu ahead",', '"slogan": "Toujours un Clu d\'avance",'),
    ('"description": "A CRM for growing sales teams: website forms, drip email campaigns, leads, companies, deals and a pipeline board, an AI assistant, products and prices, quotes signed online, invoices, tasks and calendar.",',
     '"description": "Un CRM pour les équipes de vente qui grandissent : formulaires web, courriels automatiques, prospects, entreprises, affaires, pipeline de ventes, assistant IA, produits et prix, soumissions signées en ligne, factures, tâches et calendrier.",'),
    ('"inLanguage": ["en-CA", "fr-CA"]', '"inLanguage": "fr-CA"'),
]

BODY = [  # whole sections are translated first, as blocks, before shorter pairs touch them
    ('<!-- ═════════ TRY IT ═════════ -->\n<section class="try" id="try" aria-labelledby="try-title">\n  <div class="wrap">\n    <p class="eyebrow">Try it</p>\n    <h2 id="try-title">Try it with <span class="grad">your business.</span></h2>\n    <p class="lead">Pick your industry and the pipeline changes to fit. Drag a deal to the last stage, or click it to move it forward. You can even rename the stages.</p>\n    <div class="try-app" id="tryApp">\n      <div class="try-bar">\n        <div class="try-inds" role="radiogroup" aria-label="Industry"></div>\n        <div class="try-kpi"><span>Won this month</span><strong id="tryWon">$0</strong></div>\n      </div>\n      <div class="try-board" id="tryBoard" role="group" aria-label="Sales pipeline"></div>\n      <div class="try-foot"><p class="try-note">Made-up data. Your own CRM gets your stages, fields and rules.</p><button type="button" class="try-reset" id="tryReset">Start over</button></div>\n      <p class="try-toast" id="tryToast" role="status" aria-live="polite"></p>\n    </div>\n  </div>\n</section>\n',
     '<!-- ═════════ TRY IT ═════════ -->\n<section class="try" id="try" aria-labelledby="try-title">\n  <div class="wrap">\n    <p class="eyebrow">À vous de jouer</p>\n    <h2 id="try-title">Essayez-le dans <span class="grad">votre secteur.</span></h2>\n    <p class="lead">Choisissez votre secteur d\'activité et le pipeline s\'adapte. Glissez une affaire jusqu\'à la dernière étape, ou cliquez dessus pour la faire avancer. Vous pouvez même renommer les étapes.</p>\n    <div class="try-app" id="tryApp">\n      <div class="try-bar">\n        <div class="try-inds" role="radiogroup" aria-label="Secteur"></div>\n        <div class="try-kpi"><span>Gagné ce mois-ci</span><strong id="tryWon">0 $</strong></div>\n      </div>\n      <div class="try-board" id="tryBoard" role="group" aria-label="Pipeline de ventes"></div>\n      <div class="try-foot"><p class="try-note">Les données sont fictives. Votre CRM aura vos étapes, vos champs et vos règles.</p><button type="button" class="try-reset" id="tryReset">Recommencer</button></div>\n      <p class="try-toast" id="tryToast" role="status" aria-live="polite"></p>\n    </div>\n  </div>\n</section>\n'),
    ('    <p class="thanks-kicker"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>You just became a lead in Clutek CRM</p>\n    <div class="lead-card" aria-label="Your new lead">\n      <div class="lead-top"><span class="lead-obj">Lead</span><span class="lead-badge">New</span></div>\n      <p class="lead-name" id="leadName"></p>\n      <p class="lead-co" id="leadCo"></p>\n      <dl class="lead-fields">\n        <div><dt>Email</dt><dd id="leadEmail"></dd></div>\n        <div id="leadPhoneRow"><dt>Phone</dt><dd id="leadPhone"></dd></div>\n        <div><dt>Lead source</dt><dd>Website form</dd></div>\n        <div><dt>Created</dt><dd>Just now</dd></div>\n      </dl>\n      <ol class="lead-path"><li class="on">New</li><li>Contacted</li><li>Demo booked</li><li>Customer</li></ol>\n    </div>\n',
     '    <p class="thanks-kicker"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>Vous êtes maintenant un prospect dans Clutek CRM</p>\n    <div class="lead-card" aria-label="Votre nouveau prospect">\n      <div class="lead-top"><span class="lead-obj">Prospect</span><span class="lead-badge">Nouveau</span></div>\n      <p class="lead-name" id="leadName"></p>\n      <p class="lead-co" id="leadCo"></p>\n      <dl class="lead-fields">\n        <div><dt>Courriel</dt><dd id="leadEmail"></dd></div>\n        <div id="leadPhoneRow"><dt>Téléphone</dt><dd id="leadPhone"></dd></div>\n        <div><dt>Provenance</dt><dd>Formulaire du site web</dd></div>\n        <div><dt>Créé</dt><dd>À l\'instant</dd></div>\n      </dl>\n      <ol class="lead-path"><li class="on">Nouveau</li><li>Contacté</li><li>Démo planifiée</li><li>Client</li></ol>\n    </div>\n'),
    ('<p class="hero-note">No licence fees · No per-user pricing · Yours to keep</p>',
     '<p class="hero-note">Aucuns frais de licence · Aucuns frais par utilisateur · Le CRM vous appartient</p>'),
    ('<!-- ═════════ PRICING ═════════ -->\n<section class="own" id="pricing" aria-labelledby="own-title">\n  <div class="wrap">\n    <p class="eyebrow">Pricing</p>\n    <h2 id="own-title">Your CRM. <span class="grad">Yours to keep.</span></h2>\n    <p class="lead">No licences and no per-user fees. You pay once to set it up, and your CRM runs on accounts in your name.</p>\n    <div class="own-grid">\n      <div class="own-card tilt">\n        <p class="own-tag">Paid once</p>\n        <h3>Setup</h3>\n        <p class="own-price">From $4,900 CAD</p>\n        <p>We shape the CRM around how you sell, import your data and train your team.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Paid to the providers</p>\n        <h3>Hosting</h3>\n        <p class="own-price">Under $100 USD a month</p>\n        <p>In most cases, for your whole team. Your website, database and email accounts are in your name, and you pay those companies directly.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Optional</p>\n        <h3>Care plan</h3>\n        <p class="own-price">Only if you want it</p>\n        <p>Updates, support in French and English, and hours for changes. It can also include your website: a new one, a rebrand or a modern look. Or pay only for the changes you ask for.</p>\n      </div>\n    </div>\n    <ul class="own-list">\n      <li>Add your whole team at no extra cost</li>\n      <li>Export all your data anytime</li>\n      <li>AI assistant with no per-user fee: pay only for what you use</li>\n    </ul>\n    <div class="calc" id="calc">\n      <div class="calc-copy">\n        <h3>What would per-user licences cost you?</h3>\n        <p>Most CRMs charge for every person on your team, every month. Try your own numbers.</p>\n      </div>\n      <div class="calc-fields">\n        <div class="calc-field"><label for="calcUsers">Users</label><input id="calcUsers" type="number" min="1" max="1000" step="1" value="10" inputmode="numeric"></div>\n        <div class="calc-field"><label for="calcPrice">Price per user, per month ($)</label><input id="calcPrice" type="number" min="0" max="1000" step="1" value="65" inputmode="decimal"></div>\n      </div>\n      <p class="calc-out" aria-live="polite"><span><span class="calc-total" id="calcTotal">$23,400</span> in licences over 3 years.</span><strong>With Clutek CRM: $0 in licences.</strong></p>\n    </div>\n    <div class="own-cta"><a class="btn" href="#contact">Get your setup quote</a></div>\n  </div>\n</section>\n',
     '<!-- ═════════ PRICING ═════════ -->\n<section class="own" id="pricing" aria-labelledby="own-title">\n  <div class="wrap">\n    <p class="eyebrow">Tarifs</p>\n    <h2 id="own-title">Votre CRM <span class="grad">vous appartient.</span></h2>\n    <p class="lead">Pas de licence, pas de frais par utilisateur. Vous payez l\'installation une seule fois, et votre CRM est hébergé dans des comptes à votre nom.</p>\n    <div class="own-grid">\n      <div class="own-card tilt">\n        <p class="own-tag">Payée une seule fois</p>\n        <h3>Installation</h3>\n        <p class="own-price">À partir de 4 900 $ CA</p>\n        <p>Nous adaptons le CRM à votre façon de vendre, nous importons vos données et nous formons votre équipe.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Payé directement aux fournisseurs</p>\n        <h3>Hébergement</h3>\n        <p class="own-price">Moins de 100 $ US par mois</p>\n        <p>Pour toute votre équipe, dans la plupart des cas. Les comptes d\'hébergement, de base de données et de courriel sont à votre nom, et vous payez ces fournisseurs directement.</p>\n      </div>\n      <div class="own-card tilt">\n        <p class="own-tag">Facultatif</p>\n        <h3>Forfait de soutien</h3>\n        <p class="own-price">Si vous le souhaitez</p>\n        <p>Mises à jour, soutien en français et en anglais, et une banque d\'heures pour vos modifications. Le forfait peut aussi inclure votre site web : création, modernisation ou nouvelle image de marque. Sans forfait, vous payez seulement les modifications que vous demandez.</p>\n      </div>\n    </div>\n    <ul class="own-list">\n      <li>Ajoutez toute votre équipe sans frais supplémentaires</li>\n      <li>Exportez toutes vos données quand vous voulez</li>\n      <li>Assistant IA sans frais par utilisateur : vous payez seulement ce que vous utilisez</li>\n    </ul>\n    <div class="calc" id="calc">\n      <div class="calc-copy">\n        <h3>Combien vous coûteraient les licences d\'un autre CRM ?</h3>\n        <p>La plupart des CRM facturent chaque utilisateur, chaque mois. Faites le calcul avec vos chiffres.</p>\n      </div>\n      <div class="calc-fields">\n        <div class="calc-field"><label for="calcUsers">Utilisateurs</label><input id="calcUsers" type="number" min="1" max="1000" step="1" value="10" inputmode="numeric"></div>\n        <div class="calc-field"><label for="calcPrice">Prix par utilisateur, par mois ($)</label><input id="calcPrice" type="number" min="0" max="1000" step="1" value="65" inputmode="decimal"></div>\n      </div>\n      <p class="calc-out" aria-live="polite"><span><span class="calc-total" id="calcTotal">23 400 $</span> de licences sur 3 ans.</span><strong>Avec Clutek CRM : 0 $ de licences.</strong></p>\n    </div>\n    <div class="own-cta"><a class="btn" href="#contact">Demander ma soumission</a></div>\n  </div>\n</section>\n'),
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
    ('<nav class="nav-links" aria-label="Main">', '<nav class="nav-links" aria-label="Menu principal">'),
    ('<nav aria-label="Footer">', '<nav aria-label="Pied de page">'),
    ('<a href="#crm">The CRM</a><a href="#deal-room">Deal Room</a><a href="#custom">Customization</a><a href="#pricing">Pricing</a><a href="#faq">FAQ</a><a href="/fr/" lang="fr">Français</a><a class="btn" href="#contact">Book a demo</a>',
     '<a href="#crm">Le CRM</a><a href="#deal-room">Signature en ligne</a><a href="#custom">Personnalisation</a><a href="#pricing">Tarifs</a><a href="#faq">FAQ</a><a href="/" lang="en">English</a><a class="btn" href="#contact">Réserver une démo</a>'),
    ('<span class="tag-new">New</span>AI that prepares your quotes', '<span class="tag-new">Nouveau</span>L\'IA prépare vos soumissions'),
    ('<h1>From first click<br>to <span class="grad">closed deal.</span></h1>', '<h1>Du premier clic<br>à la <span class="grad">vente conclue.</span></h1>'),
    ('Capture leads from your website, nurture them with drip campaigns, send quotes your customers sign online, and close deals, in one CRM shaped around your business.',
     'Recevez les demandes de votre site web, relancez vos prospects avec des courriels automatiques, faites signer vos soumissions en ligne et concluez vos ventes. Le tout dans un seul CRM, adapté à votre entreprise.'),
    ('<a class="btn" href="#crm">See it in action</a>', '<a class="btn" href="#crm">Voir le CRM en action</a>'),
    ('<a class="btn btn-ghost" href="#contact">Book a demo</a>', '<a class="btn btn-ghost" href="#contact">Réserver une démo</a>'),
    ('aria-label="Clutek CRM, step by step"', 'aria-label="Clutek CRM, étape par étape"'),
    ('<strong>Start your day with a plan&nbsp;<b class="ai">AI</b></strong><em><span class="beat" data-from="start">Ask the assistant to plan your day.</span> <span class="beat" data-from="tells">It tells you what to do first, and why.</span> <span class="beat" data-from="approve">Approve a task, and it\'s on your list.</span></em>',
     '<strong>Votre journée, déjà organisée&nbsp;<b class="ai">IA</b></strong><em><span class="beat" data-from="start">Demandez à l\'assistant de planifier votre journée.</span> <span class="beat" data-from="tells">Il vous dit quoi faire en premier, et pourquoi.</span> <span class="beat" data-from="approve">Vous approuvez une tâche, elle s\'ajoute à votre liste.</span></em>'),
    ('<strong>Website visitors become leads</strong><em><span class="beat" data-from="start">Someone fills in the form on your website.</span> <span class="beat" data-from="arrives">The lead appears in your CRM right away.</span> <span class="beat" data-from="notified">You\'re notified, with everything they wrote.</span></em>',
     '<strong>Vos visiteurs deviennent des prospects</strong><em><span class="beat" data-from="start">Quelqu\'un remplit le formulaire de votre site.</span> <span class="beat" data-from="arrives">Le prospect apparaît tout de suite dans votre CRM.</span> <span class="beat" data-from="notified">Vous recevez une notification, avec tout ce qu\'il a écrit.</span></em>'),
    ('<strong>Drip campaigns, sent for you</strong><em><span class="beat" data-from="start">Add the lead to a campaign, once.</span> <span class="beat" data-from="sends">The CRM sends each email on its day.</span> <span class="beat" data-from="stops">When the lead replies, the campaign stops and you\'re notified.</span></em>',
     '<strong>Des relances automatiques par courriel</strong><em><span class="beat" data-from="start">Ajoutez le prospect à une campagne, une seule fois.</span> <span class="beat" data-from="sends">Le CRM envoie chaque courriel le jour prévu.</span> <span class="beat" data-from="stops">Dès qu\'il répond, tout s\'arrête et le CRM vous avertit.</span></em>'),
    ('<strong>Turn the lead into a deal</strong><em><span class="beat" data-from="start">When the lead is ready, click Convert.</span> <span class="beat" data-from="created">The company, the contact and the deal are created.</span> <span class="beat" data-from="along">The emails and notes come along.</span></em>',
     '<strong>Le prospect devient une affaire</strong><em><span class="beat" data-from="start">Quand le prospect est prêt, cliquez sur Convertir.</span> <span class="beat" data-from="created">L\'entreprise, le contact et l\'affaire sont créés.</span> <span class="beat" data-from="along">Ses courriels et ses notes suivent.</span></em>'),
    ('<strong>Say it, and the quote is ready&nbsp;<b class="ai">AI</b></strong><em><span class="beat" data-from="start">Ask for it out loud.</span> <span class="beat" data-from="finds">The assistant finds the products in your price list.</span> <span class="beat" data-from="check">You check it and approve it.</span> <span class="beat" data-from="saved">The quote is saved, ready to send.</span> <span class="beat-or">Or build it by hand.</span></em>',
     '<strong>Dites-le, la soumission est prête&nbsp;<b class="ai">IA</b></strong><em><span class="beat" data-from="start">Demandez-la à voix haute.</span> <span class="beat" data-from="finds">L\'assistant trouve les produits dans votre liste de prix.</span> <span class="beat" data-from="check">Vous vérifiez et vous approuvez.</span> <span class="beat" data-from="saved">La soumission est enregistrée, prête à envoyer.</span> <span class="beat-or">Ou faites-la à la main.</span></em>'),
    ('<strong>They sign it online</strong><em><span class="beat" data-from="start">Email the quote as a private link.</span> <span class="beat" data-from="opens">Your customer opens it, no account needed.</span> <span class="beat" data-from="signs">They sign, and a code confirms it\'s them.</span></em>',
     '<strong>Votre client signe en ligne</strong><em><span class="beat" data-from="start">Envoyez la soumission par courriel, avec un lien privé.</span> <span class="beat" data-from="opens">Votre client l\'ouvre, sans créer de compte.</span> <span class="beat" data-from="signs">Il signe, et un code confirme son identité.</span></em>'),
    ('<strong>The deal closes itself</strong><em><span class="beat" data-from="start">You\'re notified the moment they sign.</span> <span class="beat" data-from="moves">The deal moves to won by itself.</span> <span class="beat" data-from="pdf">You both get the signed PDF.</span></em>',
     '<strong>La vente se conclut d\'elle-même</strong><em><span class="beat" data-from="start">Vous recevez une notification dès la signature.</span> <span class="beat" data-from="moves">L\'affaire passe à « gagnée » toute seule.</span> <span class="beat" data-from="pdf">Vous recevez tous les deux le PDF signé.</span></em>'),
    ('<p class="also wrap"><strong>Also included:</strong> reports sent to your inbox, one search for everything, and a way to restore what gets deleted by mistake.</p>',
     '<p class="also wrap"><strong>Aussi inclus :</strong> vos rapports envoyés par courriel, une seule barre de recherche pour tout trouver et la récupération de ce qui a été supprimé par erreur.</p>'),
    ('Made with real screens of Clutek CRM. The company and the data are made up, and the assistant\'s answers were written for the demo. The phone, the inbox and the other drawings are illustrations, and everything goes faster than in real life.',
     'Vidéos faites avec de vrais écrans de Clutek CRM. L\'entreprise et les données sont fictives, et les réponses de l\'assistant ont été écrites pour la démonstration. Le téléphone, la boîte de réception et les autres dessins sont des illustrations, et tout va plus vite que dans la réalité.'),
    ('<p class="eyebrow"><span class="tag-new">New</span>The Deal Room</p>', '<p class="eyebrow"><span class="tag-new">Nouveau</span>L\'Espace client</p>'),
    ('Send a link.<br><span class="signed">Get it signed.<svg', 'Envoyez un lien.<br><span class="signed">C\'est signé.<svg'),
    ('Your customer opens the quote on a private page, reads it and signs it on the spot. No account, no printing, no scanning.',
     'Votre client ouvre la soumission sur une page privée, la lit et la signe tout de suite. Pas de compte à créer, rien à imprimer, rien à numériser.'),
    ('<small>In your CRM</small><strong>Your quote was opened</strong>', '<small>Dans votre CRM</small><strong>Votre soumission a été ouverte</strong>'),
    ('<small>In your CRM</small><strong>Claire Bergeron signed the quote</strong>', '<small>Dans votre CRM</small><strong>Camille Tremblay a signé la soumission</strong>'),
    ('<span>Harbourline – Fleet tracking 2027</span>', '<span>Transports Boréal – Suivi de flotte 2027</span>'),
    ('<small>In your pipeline</small><strong>$109,500 won</strong><span>Harbourline Freight – Fleet tracking</span>', '<small>Dans votre pipeline</small><strong>Vente de 79 500 $ conclue</strong><span>Transports Boréal – Suivi de flotte</span>'),
    ('<p class="room-cap">Your customer\'s phone<button type="button" id="roomPause" aria-label="Pause the video"', '<p class="room-cap">Le téléphone de votre client<button type="button" id="roomPause" aria-label="Mettre la vidéo en pause"'),
    ('<strong>They open your link</strong><em>Your quote, your logo and a note from you, on a phone or a computer.</em>',
     '<strong>Votre client ouvre le lien</strong><em>Votre soumission, votre logo et un mot de votre part, sur téléphone ou ordinateur.</em>'),
    ('<strong>They sign with a finger</strong><em>Or they type their name, if they prefer. What they sign is exactly the quote they read.</em>',
     '<strong>Il signe avec le doigt</strong><em>Ou il tape son nom, s\'il préfère. Ce qu\'il signe, c\'est exactement la soumission qu\'il a lue.</em>'),
    ('<strong>A code confirms it\'s them</strong><em>The 6-digit code goes only to the email address you chose, and it works for 10 minutes.</em>',
     '<strong>Un code confirme son identité</strong><em>Le code à 6 chiffres est envoyé uniquement à l\'adresse courriel que vous avez choisie. Il est valide pendant 10 minutes.</em>'),
    ('<strong>The deal moves to won</strong><em>By itself. You both get the signed PDF, which shows who signed it and when.</em>',
     '<strong>L\'affaire passe à « gagnée »</strong><em>Automatiquement. Votre client et vous recevez le PDF signé, avec le nom du signataire, la date et l\'heure.</em>'),
    ('>See it with your own quote</a>', '>Voir une démo avec ma soumission</a>'),
    ('<strong>You know when they open it</strong>A notification in your CRM, the moment they look at your quote.', '<strong>Un avis dès l\'ouverture</strong>Vous recevez une notification dans votre CRM dès que votre client ouvre la soumission.'),
    ('<strong>English or French</strong>You choose the language of the page and the emails for each customer.', '<strong>En français ou en anglais</strong>Vous choisissez la langue de la page et des courriels pour chaque client.'),
    ('<strong>You stay in control</strong>Set the last day to sign, send a new version or turn the link off.', '<strong>Vous gardez le contrôle</strong>Choisissez la date limite de signature, envoyez une nouvelle version ou désactivez le lien.'),
    ('<strong>Part of your CRM</strong>No separate e-signature subscription to pay for.', '<strong>Inclus dans votre CRM</strong>Pas besoin de payer un autre abonnement pour la signature électronique.'),
    ('Real screen recording of the Deal Room, shown with a demo company and made-up data.', 'Vidéo filmée dans l\'Espace client. L\'entreprise et les données sont fictives.'),
    ('<p class="eyebrow">Made for your business</p>', '<p class="eyebrow">Sur mesure</p>'),
    ('<h2 id="custom-title">Shaped around your business.<br><span class="grad">Not set in stone.</span></h2>',
     '<h2 id="custom-title">Adapté à votre entreprise.<br><span class="grad">Et facile à modifier.</span></h2>'),
    ("<p class=\"lead\">Every business sells differently. Clutek CRM is customized for each client, so it fits the way you work instead of forcing you into someone else's process.</p>",
     "<p class=\"lead\">Chaque entreprise vend à sa façon. Nous personnalisons Clutek CRM pour chaque client : c'est l'outil qui s'adapte à votre façon de travailler, pas l'inverse.</p>"),
    ('<li><strong>Your own data</strong>Track what your business runs on: projects, shipments, properties, contracts, with the details you need.</li>',
     '<li><strong>Vos données</strong>Suivez ce qui compte pour votre entreprise (projets, expéditions, immeubles, contrats), avec les détails dont vous avez besoin.</li>'),
    ('<li><strong>Your sales stages</strong>Stages and step-by-step guidance that match how you really sell.</li>',
     '<li><strong>Vos étapes de vente</strong>Des étapes qui suivent votre façon de vendre, avec des conseils pour guider votre équipe.</li>'),
    ('<li><strong>Your screens</strong>Each team sees the information and buttons it needs, and nothing else.</li>',
     '<li><strong>Vos écrans</strong>Chaque équipe voit seulement les informations et les boutons dont elle a besoin.</li>'),
    ('<li><strong>Your rules and automation</strong>Checks that keep your data clean, new leads sent to the right person, and automation that runs your process for you.</li>',
     '<li><strong>Vos règles et automatisations</strong>Des vérifications pour éviter les erreurs, chaque nouveau prospect envoyé à la bonne personne et les tâches répétitives faites pour vous.</li>'),
    ('<li><strong>Your documents</strong>Quote, invoice and email templates in your brand.</li>',
     '<li><strong>Vos documents</strong>Des modèles de soumissions, de factures et de courriels avec votre logo et votre image de marque.</li>'),
    ('<li><strong>Your access</strong>Roles and permissions decide who sees and edits what.</li>',
     '<li><strong>Vos accès</strong>Vous décidez qui peut voir ou modifier chaque information, selon son rôle.</li>'),
    ('<p class="custom-end">And when your business changes, the CRM changes with it.</p>',
     '<p class="custom-end">Et quand votre entreprise évolue, le CRM évolue avec elle.</p>'),
    ('aria-label="Example businesses"', 'aria-label="Exemples d\'entreprises"'),
    ('data-biz="0">Logistics</button>', 'data-biz="0">Logistique</button>'),
    ('data-biz="2">Professional services</button>', 'data-biz="2">Services professionnels</button>'),
    ('<span class="obj">Shipment</span>', '<span class="obj">Expédition</span>'),
    ('<li>Quote</li><li>Booked</li><li>In transit</li><li>Delivered</li><li>Invoiced</li>', '<li>Soumission</li><li>Réservée</li><li>En route</li><li>Livrée</li><li>Facturée</li>'),
    ('<dt>Trucks</dt>', '<dt>Camions</dt>'), ('<dt>Pickup window</dt><dd>Jan 12, 8 to 10 AM</dd>', '<dt>Ramassage</dt><dd>12 janv., de 8 h à 10 h</dd>'),
    ('<dt>Hazardous goods</dt><dd>No</dd>', '<dt>Matières dangereuses</dt><dd>Non</dd>'), ('<dt>Driver</dt>', '<dt>Chauffeur</dt>'),
    ('<b>Automation</b>When a shipment is delivered, an invoicing task goes to accounting.', '<b>Automatisation</b>Quand une expédition est livrée, une tâche de facturation est envoyée à la comptabilité.'),
    ('<span class="obj">Project</span><h3>Rosemont triplex renovation</h3>', '<span class="obj">Projet</span><h3>Rénovation d\'un triplex à Rosemont</h3>'),
    ('<li>Site visit</li><li>Estimate</li><li>Permit</li><li>Build</li><li>Handover</li>', '<li>Visite</li><li>Estimation</li><li>Permis</li><li>Travaux</li><li>Livraison</li>'),
    ('<dt>Site address</dt>', '<dt>Adresse du chantier</dt>'), ('<dt>Area</dt><dd>2,400 sq ft</dd>', '<dt>Superficie</dt><dd>2 400 pi²</dd>'),
    ('<dt>Permit number</dt>', '<dt>Numéro de permis</dt>'), ('<dt>Site lead</dt>', '<dt>Responsable du chantier</dt>'),
    ("<b>Rule</b>A project can't move to Build without a permit number.", "<b>Règle</b>Un projet ne peut pas passer à « Travaux » sans numéro de permis."),
    ('<span class="obj">Engagement</span><h3>Annual audit 2027</h3>', '<span class="obj">Mandat</span><h3>Audit annuel 2027</h3>'),
    ('<li>Discovery</li><li>Proposal</li><li>Signed</li><li>Delivery</li><li>Renewal</li>', '<li>Analyse</li><li>Proposition</li><li>Signé</li><li>Réalisation</li><li>Renouvelé</li>'),
    ('<dt>Retainer hours</dt>', '<dt>Banque d\'heures</dt>'), ('<dt>Hours used</dt>', '<dt>Heures utilisées</dt>'),
    ('<dt>Partner in charge</dt>', '<dt>Associé responsable</dt>'), ('<dt>Renewal date</dt><dd>Dec 1, 2027</dd>', '<dt>Renouvellement</dt><dd>1er déc. 2027</dd>'),
    ("<b>Routing</b>New audit requests go straight to the audit team.", "<b>Attribution</b>Les nouvelles demandes d'audit vont directement à l'équipe d'audit."),
    ('Examples with made-up data. Same CRM, set up three different ways.', 'Le même CRM, configuré de trois façons différentes. Les données sont fictives.'),
    ('<h2 id="faq-title">Common questions</h2>', '<h2 id="faq-title">Questions fréquentes</h2>'),
    ('<p class="eyebrow">Get in touch</p>', '<p class="eyebrow">Nous joindre</p>'),
    ('<h2 id="contact-title">See Clutek CRM<br><span class="grad">with your own data.</span></h2>', '<h2 id="contact-title">Découvrez Clutek CRM<br><span class="grad">avec vos propres données.</span></h2>'),
    ("<p>Book a demo and we'll walk you through the CRM using your own sales process. We reply within 24 hours. No pitch, no pressure.</p>",
     "<p>Réservez une démo et voyez comment le CRM fonctionnerait dans votre entreprise. Réponse en moins de 24 heures, sans engagement.</p>"),
    ('<li><span>Email</span>', '<li><span>Courriel</span>'),
    ('<li><span>Location</span>', '<li><span>Emplacement</span>'),
    ('<li><span>Languages</span>English · Français</li>', '<li><span>Langues</span>Français · English</li>'),
    ('<label for="hp_website">Leave this field empty</label>', '<label for="hp_website">Laissez ce champ vide</label>'),
    ('<label>First name<input', '<label>Prénom<input'), ('placeholder="John"', 'placeholder="Jean"'),
    ('<label>Last name<input', '<label>Nom<input'), ('placeholder="Smith"', 'placeholder="Tremblay"'),
    ('<label>Work email<input', '<label>Courriel professionnel<input'), ('placeholder="john@company.com"', 'placeholder="jean@entreprise.com"'),
    ('<label>Company<input', '<label>Entreprise<input'), ('placeholder="Acme Corp"', 'placeholder="Acme inc."'),
    ('<label>Phone (optional)<input', '<label>Téléphone (facultatif)<input'),
    ('<label>Tell us about your team<textarea', '<label>Parlez-nous de votre équipe<textarea'),
    ('placeholder="How many people sell, and what you use today..."', 'placeholder="Combien de vendeurs avez-vous ? Quel outil utilisez-vous ?"'),
    ('Book my demo →', 'Réserver ma démo →'),
    ("Sorry, your message didn't go through. Please try again, or email us at", "Désolé, votre message n'a pas été envoyé. Réessayez, ou écrivez-nous à"),
    ('Your information is sent directly and securely to our CRM.', 'Vos renseignements sont transmis de façon sécurisée, directement à notre CRM.'),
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
     "C'est un logiciel de gestion de la relation client (CRM) conçu par Clutek pour les équipes de vente qui grandissent. Prospects, contacts, "
     "entreprises, affaires, courriels, soumissions, tâches et calendrier sont réunis au même endroit. Votre équipe sait toujours quoi faire ensuite."),
    ("Peut-on personnaliser Clutek CRM pour notre entreprise ?",
     "Oui, il est fait pour ça. Nous configurons les informations que vous voulez suivre, vos étapes de vente, vos écrans, vos règles, "
     "vos automatisations et vos modèles de soumissions et de courriels. Quand votre entreprise évolue, le CRM évolue avec elle."),
    ("Est-ce que le CRM nous appartient vraiment ?",
     "Oui. Votre copie du CRM est hébergée dans des comptes à votre nom (hébergement, base de données et courriel), et vous pouvez "
     "exporter toutes vos données quand vous voulez. Il n'y a aucuns frais de licence."),
    ("Combien allons-nous payer chaque mois ?",
     "Seulement l'hébergement, que vous payez directement aux fournisseurs : généralement moins de 100 $ US par mois pour toute votre équipe, "
     "peu importe le nombre d'utilisateurs. Si vous activez l'assistant IA, vous payez aussi ce que vous utilisez, jusqu'à la limite mensuelle que vous fixez. "
     "Le forfait de soutien (mises à jour, aide, modifications et site web) est facultatif."),
    ("Est-ce que les demandes de notre site web arrivent directement dans le CRM ?",
     "Oui. Clutek CRM vous fournit un formulaire de contact à placer sur votre site. Chaque demande crée un prospect dans le CRM. "
     "Vous pouvez ensuite le confier à un vendeur, l'appeler ou l'ajouter à une campagne de courriels automatiques."),
    ("Peut-on envoyer des courriels de suivi automatiques ?",
     "Oui. Une campagne envoie une série de courriels et de rappels selon le calendrier que vous choisissez, à partir d'une adresse courriel de votre entreprise. "
     "Une copie de chaque courriel est gardée dans la fiche du prospect, et vous pouvez suspendre ou arrêter une campagne à tout moment."),
    ("Peut-on envoyer des soumissions et des factures à partir du CRM ?",
     "Oui. Ajoutez des produits de votre liste de prix à une affaire, puis créez la soumission. Envoyez-la par courriel, sous forme de lien privé "
     "que votre client peut signer ou de PDF avec votre logo. Les factures s'envoient de la même façon, à partir de la même affaire."),
    ("Comment nos clients signent-ils une soumission en ligne ?",
     "Vous envoyez un lien privé à votre client. Il ouvre la soumission sur son téléphone ou son ordinateur, sans créer de compte. Il tape ou dessine "
     "sa signature, puis entre un code à 6 chiffres reçu par courriel. Votre client et vous recevez le PDF signé, avec le nom du signataire, la date et l'heure, "
     "et l'affaire passe automatiquement à « gagnée ». Certains documents, comme les actes notariés, exigent plus que ce type de signature. "
     "En cas de doute, consultez votre avocat."),
    ("Que peut faire l'assistant IA ?",
     "Posez-lui vos questions dans vos mots, à voix haute ou par écrit, en français ou en anglais. Il planifie votre journée, résume une affaire avant un appel "
     "et prépare pour vous un prospect, une affaire, une soumission avec ses produits ou une tâche. Vous vérifiez d'abord, et rien n'est enregistré sans "
     "votre accord. Il peut rédiger un courriel, mais il ne l'envoie pas à votre place. Comme toute IA, il peut se tromper : relisez avant d'approuver."),
    ("Où vont nos données quand on utilise l'assistant IA ?",
     "L'assistant utilise Claude, l'IA de l'entreprise Anthropic. Votre question et les fiches nécessaires pour y répondre sont envoyées à Anthropic, aux États-Unis, "
     "avec un compte à votre nom. Selon ses conditions commerciales, Anthropic ne peut pas s'en servir pour entraîner ses modèles. L'assistant voit seulement ce que "
     "la personne qui pose la question a le droit de voir. Vous pouvez aussi lui cacher certaines informations, et il reste désactivé tant que vous ne l'activez pas."),
    ("Pouvez-vous importer nos données d'un autre CRM ou de fichiers Excel ?",
     "Oui. Nous pouvons importer toutes vos données, pas seulement vos contacts, vos entreprises et vos affaires : produits, projets, commandes, "
     "équipements, historique ou tout ce que vous suivez. Nous vérifions le résultat avec vous avant le lancement."),
    ("Est-ce que Clutek peut créer un site web ou moderniser notre site actuel ?",
     "Oui. Nous pouvons créer un nouveau site web ou moderniser le vôtre, avec ou sans nouvelle image de marque : plus rapide, facile à consulter sur un téléphone, en français et en anglais. "
     "Ce travail peut être inclus dans votre forfait de soutien. "
     "Nous pouvons aussi relier son formulaire de contact à votre CRM. Chaque demande devient alors automatiquement un prospect."),
    ("Par où commencer ?",
     "Réservez une démo avec le formulaire ci-dessous ou écrivez à hello@clutek.ca. Nous répondons en moins de 24 heures et nous vous "
     "montrons comment le CRM fonctionnerait dans votre entreprise."),
]

CLIP_LABELS = {
    "dashboard": "L'assistant IA planifie la journée : quoi faire en premier, et pourquoi. Une tâche qu'il a préparée est approuvée et s'ajoute à la liste du jour",
    "web-lead": "Un visiteur remplit le formulaire d'un site web. Le prospect apparaît dans le CRM, avec une notification et tout ce qu'il a écrit",
    "nurture": "Le prospect est ajouté à une campagne : trois courriels partent tout seuls le jour prévu, le client répond et la campagne s'arrête",
    "convert": "Un clic transforme le prospect en entreprise, en contact et en affaire, et ses courriels suivent",
    "quote": "Une soumission est demandée à voix haute à l'assistant IA. Il trouve trois produits dans la liste de prix, la soumission est approuvée, puis ouverte avec son total",
    "deal-room": "La soumission part par courriel, avec un lien privé. Le client l'ouvre, la signe et confirme avec un code reçu par courriel",
    "won": "Une notification annonce la signature, l'affaire passe à « gagnée » dans le pipeline, et chacun reçoit le PDF signé",
}

ROOM_LABELS = ("Un client lit une soumission sur son téléphone, la signe avec le doigt et entre le code reçu par courriel",
               "Dernière page du PDF signé : la signature, le nom du signataire, la date et l'historique")


def typo(text):
    """French typography as recommended by the OQLF: no space before ? ! ;, a non-breaking space before : and inside « »,
    in amounts and before units, and curly apostrophes. Write the copy above with plain spaces and apostrophes."""
    text = re.sub(r' (?=[?!;])', '', text)
    text = re.sub(r' (?=[:»])|(?<=«) ', NBSP, text)
    text = re.sub(r'(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=[$%]|h\b|pi²)|(?<=\$) (?=(?:US|CA)\b)', NBSP, text)
    return re.sub(r"(?<=\w)'(?=[\w«])", '’', text)

HEAD, BODY = ([(en, typo(fr)) for en, fr in pairs] for pairs in (HEAD, BODY))
FAQ = [(typo(q), typo(a)) for q, a in FAQ]
CLIP_LABELS = {name: typo(label) for name, label in CLIP_LABELS.items()}
ROOM_LABELS = tuple(map(typo, ROOM_LABELS))
