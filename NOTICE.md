# Radar Link (téléphone) — notice technique
Version 202612281644 — 28/12/2026

## Rôle
Régler, depuis le téléphone et par le boîtier CAN Bluetooth, la hauteur de plafond sous laquelle le chariot ralentit.
Le radar commande la réduction de vitesse : après chaque réglage, vérifier la détection sous chaque plafond, en roulant.

## Utilisation
- Téléphone Android, avec Chrome. Menu ⋮ → « Ajouter à l'écran d'accueil » pour l'installer. Autoriser les « appareils à proximité » (et la position avant Android 12).
- App Android : la liste des boîtiers s'ouvre d'elle-même ; toucher le sien. Version web : « Se connecter » d'abord. Régler, puis « Appliquer ».
- La liste ne montre que les boîtiers CAN (marque « systech » ou « nations » dans les données fabricant de l'annonce, ou service de module série annoncé : FFE0, FFE5, FFF0, FFB0, FF00, FFD0, 18F0, AE30 ou FFC0 ; le nom n'est pas utilisé, il est modifiable). Absent ? Fermer la liste, puis « Tous les appareils ».
- Aucun boîtier n'est retenu : la liste s'ouvre à chaque connexion, et l'autorisation du navigateur est rendue à la déconnexion et à l'ouverture.
- Le boîtier est alimenté par la machine. Une fois choisi, il est guetté sans limite de temps, jusqu'à « Déconnecter » ou la fermeture de l'app : contact remis = liaison reprise seule, au même débit, réglage en cours gardé. App Android : écoute radio de ce boîtier, liaison dès qu'il émet ; une coupure trop courte pour être vue par le téléphone est repérée au silence du radar (1,5 s). Version web : nouvel essai toutes les 0,5 s.
- État de la liaison en haut à gauche (point vert : en ligne ; orange : attente ; gris : hors ligne) ; le toucher montre le nom du boîtier, « Renommer » et « Déconnecter ». Bouton « i » en haut à droite : version de l'app.

## Réglages
- À l'écran : « Ralentit si plafond sous … m », comptée depuis le sol ; hauteur du radar, à gauche, comptée aussi depuis le sol. Une flèche de cote part du sol vers chaque valeur.
- En bas : « Vitesse réduite » (vert) si le radar voit un plafond plus bas que la limite, « Vitesse normale » sinon. C'est l'ordre donné par le radar, pas la vitesse mesurée du chariot. Un grand local à plafond haut donne « Vitesse normale », comme dehors.
- Jauge : la dernière minute, le plus récent à droite ; vert : plafond bas vu ; gris : pas vu ; clair : pas de mesure.
- Toucher une valeur ouvre sa roue (façon réveil) ; elle se referme seule. Limite : de mètre en mètre, conseil « Toit + 2 m au moins ». Radar : par 0,1 m, de 0 à 5 m, 2 m par défaut.
- Dès qu'une roue est touchée, « Annuler / Appliquer » restent affichés. « Annuler » remet les valeurs enregistrées. « Appliquer » écrit dans le radar ; « ✓ Enregistré dans le radar » reste 2 s. Refus ou silence du radar : une fenêtre courte.
- Distance écrite = limite − hauteur du radar, de 2 à 25 m : la limite reste au moins 2 m au-dessus du radar.
- Limite toujours affichée en mètres entiers. Si le radar contient une valeur intermédiaire (8,2 m), l'app affiche le mètre du dessous ; rien n'est écrit tant que « Appliquer » n'est pas touché, mais « Appliquer » écrit exactement la valeur affichée.
- Hauteur du radar : elle vient toujours du radar, le téléphone n'en garde aucune copie. Rangée à « Valider » ou « Appliquer », puis relue : « Enregistré dans le radar » n'est affiché qu'après cette relecture (« Envoi… » pendant ce temps, 1 à 2 s). Chariot jamais réglé, ou hauteur illisible : l'app montre seulement ce que le radar sait (« Au-dessus du radar ») et « ? » pour sa hauteur ; toucher un réglage pose la question « Hauteur du radar sur ce chariot ? », en partant de 2 m. Regarder n'écrit rien.
- Radar qui refuse, ne répond pas, ou dont le filtre sert déjà : « Hauteur non enregistrée ». La limite se règle quand même, mais la hauteur est redemandée à la connexion suivante.
- Le dessin n'est pas à l'échelle ; les valeurs affichées font foi. Le plafond dessiné est toujours à la même place sous la limite : le radar dit seulement s'il en voit un, pas à quelle hauteur.
- Zone 20 m et sensibilité 10 : proposées d'office à chaque « Appliquer », non modifiables à l'écran.
- Débit : cherché seul, 125 puis 250 puis 500 kbit/s, avec un retour à 125 si rien ne répond. Radar entendu : arrêt immédiat. Sinon, si d'autres trames passent, le débit est bon et aucun autre n'est essayé. Le boîtier n'a pas d'écoute seule : un essai au mauvais débit peut perturber le bus, se connecter chariot à l'arrêt.
- Rien n'est écrit sans « Appliquer ». La réponse du radar est comparée au réglage demandé.

## Protocole
- Service 0xFFE0, écriture 0xFFE9, réception par notification.
- `14 05 01 03` cadence ; `12 23 06 00 00 débit(4)` ; `12 24 0B banc 01 01 id(4) masque(4)` filtre ; `12 27 01 01` ouvre le CAN.
- Trame CAN : `24 01 info id(4) données(8)`. Filtres : 0x400-0x4FF et 0x711.
- Radar : état 0x4EA ou 0x711 (octet 4, bits 0-1 : 1 intérieur, 2 extérieur) ; 0x403 `DD` lecture, `CC 00 zone distance×10 sensibilité 00 débit 00` écriture ; réponse 0x404.
- Hauteur du radar rangée dans le filtre de distance du radar : lecture 0x500 `21`, réponse 0x501 `A1 01 0000 maxi(2)` ; écriture 0x500 `A1 01 00 00 maxi(2) 00 00`, maxi = 2500 + hauteur en centimètres. Le filtre va donc de 0 à 25 m au moins : il laisse passer tous les plafonds réglables. Le radar ne confirme pas l'écriture et se tait plus d'une seconde : l'app relit. Filtre déjà utilisé par autre chose : l'app n'y touche pas. Remise d'origine : `A1 00 00 00 00 00 00 00`.
- Essais sur le vrai radar (version 1.0.2.0) : 28/12/2026, valeur écrite et relue, réglages inchangés, remise d'origine confirmée ; filtre coupé, le radar oublie les valeurs. 23/12/2026, filtre de 26 à 27 m : gardé après coupure, toit à 9 m toujours détecté. 28/12/2026, sur le chariot, filtre de 0 à 27 m au moins : hauteur et limite gardées, lues pareil par le PC et l'app ; limite 5 m, plafond à 4,5 m : détecté, le chariot ralentit.

## App Android
- Installation : page `installer/` (QR code). Android 8 et plus. Autorisation « Appareils à proximité » (« Position » et localisation activée avant Android 12).
- Même page que la version web, embarquée : ouverture immédiate, sans réseau. Le Bluetooth passe par l'app (objet `RLN`), la liste des boîtiers est dessinée par la page.
- Reconnaissance du boîtier : « systech » ou « nations » dans l'annonce radio, hors champs du nom (types 08 et 09), ou service de module série. Sinon « Voir les autres appareils », puis « Signature du boîtier ».
- Mise à jour : la page est téléchargée en arrière-plan, contrôlée (`sha` de version.json) et utilisée à l'ouverture suivante. Réinstaller seulement si la partie Bluetooth de l'app change (`native`).

## Fichiers
`src.html` : source. `python3 build.py` produit `index.html`, `sw.js` et `version.json`. L'app s'ouvre depuis le téléphone, sans attendre le réseau. Une nouvelle version se télécharge en arrière-plan et s'affiche dès que l'app est au repos, jamais pendant une liaison.

Affichage : calques séparés (faisceau et plafond ; lignes et cotes ; valeurs ; sol ; chariot), redessinés seulement si leur contenu change. Sol en béton calculé au fur et à mesure, sans motif répété. Le chariot freine en passant sous un plafond bas ; l'onde du radar monte seulement, et s'arrête au plafond. Un changement d'état de moins de 0,35 s n'est pas dessiné. « Réduire les animations » du téléphone est respecté.

Chariot : dessin vectoriel compris dans `src.html`. Police : Saira (licence SIL OFL 1.1), réduite aux caractères utiles et comprise dans la page.

## Historique
202612281644 — Aide en trois dessins dans le bouton « i » (hauteur du radar, ligne bleue, vitesse réduite) ; la version passe en haut à droite de ce panneau.
202612281359 — Plus aucune copie de la hauteur du radar dans le téléphone : elle est lue dans le radar, sinon « ? ». « Enregistré » affiché seulement après relecture.
202612281250 — Hauteur du radar rangée dans le radar : relue par tout téléphone, plus de question sur un chariot déjà réglé.
202612280911 — Limite toujours tout en haut de l'écran, quelle que soit sa taille. Flèches de cote centrées sous des cases identiques, à gauche et à droite. Le bouton « i » s'efface pendant le réglage du plafond. Protocole inchangé.
202612272125 — Nouvel écran. Réglage dit en une phrase, « Ralentit si plafond sous », et état « Vitesse normale / réduite » à la place de « plafond détecté ». Cotes depuis le sol. Roues pour les deux hauteurs. Radar de 0 à 5 m par 0,1 m, 2 m par défaut. Limite en mètres entiers. Lecture de la configuration sans rien demander ; hauteur du radar demandée seulement pour régler un autre chariot. Chariot redessiné, qui roule, freine et passe sous le plafond bas. Protocole et réglages envoyés inchangés. Testée avec un boîtier et un radar virtuels ; à vérifier sur un vrai téléphone et sur la machine.
202612241344 — Boutons : retour immédiat (enfoncement, vibration) et appui pris en compte même si le doigt glisse (marge de 40 points autour du bouton) ; avant, le navigateur annulait l'appui au-delà de 15 points. Une fenêtre à peine ouverte (250 ms) ignore l'appui, pour qu'un double appui ne valide rien. Renommage du boîtier : menu « En ligne », bouton « Renommer ». Trame `14 01 longueur nom` écrite en 0xFFE9, réponse `14 01 81` = accepté ; 1 à 14 caractères ASCII imprimables, accents convertis ; 3 essais de 700 ms, sinon « Enregistrement échoué ». Testé avec un boîtier virtuel ; renommage à vérifier sur un vrai boîtier.
202612241105 — Numéro de version : date et heure (AAAAMMJJHHMM), écrit par `build.py`, visible en touchant l'état en haut à droite. Fenêtre de choix du boîtier à hauteur constante. Contact coupé : la jauge reste, plus de bouton grisé inutile. Point orange pendant la recherche et la connexion. Confirmation du plafond en mètres entiers.
3.7 (24/12/2026) — Point d'état vert en ligne, orange en attente, gris hors ligne. Liste : tous les boîtiers reconnus affichent « Boîtier CAN ».
3.6 (24/12/2026) — Jauge : glissement continu, sans saccade (elle avançait par sauts de 0,25 s, vus sur un vrai téléphone).
3.5 (24/12/2026) — Jauge : retour de l'historique glissant sur une minute. Les morceaux gardent leur largeur en avançant, sans s'étirer.
3.4 (24/12/2026) — Ligne du plafond toujours bleue. Jauge fixe, sans défilement. Poignée du plafond qui suit le doigt. Affichage allégé : rien n'est redessiné au repos. Titre vert aussi sur un radar dont la zone ou la sensibilité restent à appliquer. Bluetooth et réglages envoyés inchangés. Testée avec un boîtier et un radar virtuels ; à vérifier sur un vrai téléphone.
3.3 (24/12/2026) — Nouvel écran clair : une seule chose en valeur à la fois, hauteur posée sur la ligne du plafond, commandes en bleu, chariot redessiné. Poignées et textes ne se chevauchent plus, quelles que soient les hauteurs. « Enregistré » affiché 2 s, puis jauge de la dernière minute. Bluetooth et réglages inchangés. Testée avec un boîtier et un radar virtuels ; à vérifier sur un vrai téléphone.
3.2 (23/12/2026) — Radar réglé à gauche comme le plafond à droite, chariot au centre avec volant, scène d'un bord à l'autre. Règle et graduation retirées. État du réglage à la place du bouton. Testée avec un boîtier virtuel.
3.1 (23/12/2026) — Écran simplifié : un seul gros réglage, le plafond, compté depuis le sol. Réglages avancés retirés. Débit automatique, 125 en premier. Reprise de liaison dès le retour du contact. Reconnaissance du boîtier confirmée sur le vrai boîtier. Reprise et débit automatique testés avec un boîtier virtuel ; à vérifier sur la machine.
3.0 (23/12/2026) — App Android : liste des boîtiers propre à l'app, ouverture immédiate. Testée avec un boîtier virtuel ; à vérifier sur un vrai téléphone.
2.3 (23/12/2026) — Ouverture sans attendre le réseau (l'icône pouvait rester affichée 20 s).
2.2 (23/12/2026) — Filtre sur la marque du fabricant dans l'annonce radio, relevée dans l'app d'origine, sans le nom. À confirmer avec la signature du vrai boîtier.
2.1 (23/12/2026) — « Tous les appareils » lit l'annonce radio du boîtier choisi pendant 4 s et l'affiche (« Signature du boîtier », bouton Copier), pour établir un filtre sans le nom.
2.0 (23/12/2026) — L'app ne retient plus aucun boîtier et ne se connecte plus seule à l'ouverture.
1.9 (23/12/2026) — Liste Bluetooth : une seule demande à la fois ; Bluetooth coupé, autorisation manquante et liste non ouverte sont distingués d'une liste fermée, avec le détail de l'erreur. Version affichée dans les réglages avancés.
1.8 (23/12/2026) — Liste Bluetooth élargie (services annoncés par le vrai boîtier : pas encore relevés).
1.7 (23/12/2026) — Poignée du plafond : pas de 1 m. Tenue tout en haut, l'échelle continue de monter (elle se bloquait).
1.6 (23/12/2026) — Ondes du radar dessinées sur le toit : vertes si un plafond est détecté, grises sinon, absentes sans mesure.
Mât à hauteur du toit.
1.5 (23/12/2026) — Plafond réglé : au moins 2 m au-dessus du radar.
1.4 (23/12/2026) — Valeurs et poignées sur le dessin, règle plus grande, chariot simplifié. Premier essai réussi avec le vrai boîtier (version 1.3).
1.3 (23/12/2026) — Filtre sur le service Bluetooth seul, plus sur le nom.
1.2 (23/12/2026) — Liste Bluetooth filtrée.
1.1 (23/12/2026) — Simulation retirée : l'app ne montre que le vrai radar.
1.0 (23/12/2026) — Première version. Testée avec un boîtier et un radar virtuels ; à vérifier avec le vrai boîtier.
