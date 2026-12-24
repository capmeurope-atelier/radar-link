# Radar Link (téléphone) — notice technique
Version 3.3 — 24/12/2026

## Rôle
Régler la hauteur du plafond détecté par le radar du chariot, depuis le téléphone, par le boîtier CAN Bluetooth.
Le radar commande la réduction de vitesse en intérieur : après chaque réglage, vérifier la détection sous le plafond.

## Utilisation
- Téléphone Android, avec Chrome. Menu ⋮ → « Ajouter à l'écran d'accueil » pour l'installer. Autoriser les « appareils à proximité » (et la position avant Android 12).
- App Android : la liste des boîtiers s'ouvre d'elle-même ; toucher le sien. Version web : « Se connecter » d'abord. Régler, puis « Appliquer » et confirmer.
- La liste ne montre que les boîtiers CAN (marque « systech » ou « nations » dans les données fabricant de l'annonce, ou service de module série annoncé : FFE0, FFE5, FFF0, FFB0, FF00, FFD0, 18F0, AE30 ou FFC0 ; le nom n'est pas utilisé, il est modifiable). Absent ? Fermer la liste, puis « Tous les appareils ».
- Aucun boîtier n'est retenu : la liste s'ouvre à chaque connexion, et l'autorisation du navigateur est rendue à la déconnexion et à l'ouverture.
- Le boîtier est alimenté par la machine. Une fois choisi, il est guetté sans limite de temps, jusqu'à « Déconnecter » ou la fermeture de l'app : contact remis = liaison reprise seule, au même débit, réglage en cours gardé. App Android : écoute radio de ce boîtier, liaison dès qu'il émet ; une coupure trop courte pour être vue par le téléphone est repérée au silence du radar (1,5 s). Version web : nouvel essai toutes les 0,5 s.
- État en haut à droite (point vert : en ligne ; orange : attente ; gris : hors ligne) ; le toucher montre le nom du boîtier et « Déconnecter ». Il n'y a plus de réglages avancés.

## Réglages
- Couleurs : bleu, ce qui se règle (poignées et ligne du plafond, toujours bleue) ; vert, plafond détecté (titre, faisceau, jauge). Pendant un réglage, titre et faisceau passent au gris : la nouvelle hauteur n'est pas encore dans le radar.
- Plafond : poignée bleue pleine, à droite, de mètre en mètre : elle suit le doigt, puis se pose sur le mètre. La hauteur est posée sur la ligne du plafond et compte depuis le sol. Tenue tout en haut, l'échelle s'agrandit.
- Radar : poignée bleue creuse, à gauche, par 0,1 m. Elle avance moins vite que le doigt (16 points par dixième). Hors des poignées, la moitié gauche de la scène règle le radar, la droite le plafond.
- Dessin : le plafond est placé à partir du toit du chariot. Réglé au plus bas, sa ligne reste à 84 points ou plus du radar : poignées et textes ne se touchent jamais. Le dessin n'est donc pas à l'échelle ; les valeurs affichées font foi.
- En bas, une seule chose à la fois : « Se connecter » hors ligne ; « Annuler / Appliquer » quand un réglage attend ; « ✓ Enregistré dans le radar » pendant 2 s après un envoi réussi ; sinon la jauge de la dernière minute (historique glissant, le plus récent à droite ; vert : plafond vu ; gris : pas vu ; clair : pas de mesure). Refus ou silence du radar : une fenêtre courte.
- Hauteur de pose : gardée dans le téléphone, pas dans le radar. La vérifier en changeant de chariot ou d'appareil.
- Distance écrite = plafond − pose, par pas de 0,1 m, de 2 à 25 m : le plafond réglé reste au moins 2 m au-dessus du radar, et la pose s'arrête 2 m sous le plafond. Radar déjà réglé plus bas : 2 m sont proposés, à appliquer. Zone 20 m et sensibilité 10 proposées d'office.
- Zone 20 m et sensibilité 10 : proposées d'office à chaque « Appliquer », non modifiables à l'écran.
- Débit : cherché seul, 125 puis 250 puis 500 kbit/s, avec un retour à 125 si rien ne répond. Radar entendu : arrêt immédiat. Sinon, si d'autres trames passent, le débit est bon et aucun autre n'est essayé. Le boîtier n'a pas d'écoute seule : un essai au mauvais débit peut perturber le bus, se connecter chariot à l'arrêt.
- Rien n'est écrit sans confirmation. La réponse du radar est comparée au réglage demandé.

## Protocole
- Service 0xFFE0, écriture 0xFFE9, réception par notification.
- `14 05 01 03` cadence ; `12 23 06 00 00 débit(4)` ; `12 24 0B banc 01 01 id(4) masque(4)` filtre ; `12 27 01 01` ouvre le CAN.
- Trame CAN : `24 01 info id(4) données(8)`. Filtres : 0x400-0x4FF et 0x711.
- Radar : état 0x4EA ou 0x711 (octet 4, bits 0-1 : 1 intérieur, 2 extérieur) ; 0x403 `DD` lecture, `CC 00 zone distance×10 sensibilité 00 débit 00` écriture ; réponse 0x404.

## App Android
- Installation : page `installer/` (QR code). Android 8 et plus. Autorisation « Appareils à proximité » (« Position » et localisation activée avant Android 12).
- Même page que la version web, embarquée : ouverture immédiate, sans réseau. Le Bluetooth passe par l'app (objet `RLN`), la liste des boîtiers est dessinée par la page.
- Reconnaissance du boîtier : « systech » ou « nations » dans l'annonce radio, hors champs du nom (types 08 et 09), ou service de module série. Sinon « Voir les autres appareils », puis « Signature du boîtier ».
- Mise à jour : la page est téléchargée en arrière-plan, contrôlée (`sha` de version.json) et utilisée à l'ouverture suivante. Réinstaller seulement si la partie Bluetooth de l'app change (`native`).

## Fichiers
`src.html` : source. `python3 build.py` produit `index.html`, `sw.js` et `version.json`. L'app s'ouvre depuis le téléphone, sans attendre le réseau. Une nouvelle version se télécharge en arrière-plan et s'affiche dès que l'app est au repos, jamais pendant une liaison.

Affichage : deux calques (faisceau et plafond ; chariot), redessinés seulement si leur contenu change ; textes écrits seulement s'ils changent. Au repos, rien n'est redessiné ; seule la jauge glisse, déplacée par la puce graphique.

Chariot : dessin vectoriel compris dans `src.html`. Police : Saira (licence SIL OFL 1.1), réduite aux caractères utiles et comprise dans la page.

## Historique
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
