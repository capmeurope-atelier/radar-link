# Radar Link (téléphone) — notice technique
Version 3.0 — 23/12/2026

## Rôle
Régler la hauteur du plafond détecté par le radar du chariot, depuis le téléphone, par le boîtier CAN Bluetooth.
Le radar commande la réduction de vitesse en intérieur : après chaque réglage, vérifier la détection sous le plafond.

## Utilisation
- Téléphone Android, avec Chrome. Menu ⋮ → « Ajouter à l'écran d'accueil » pour l'installer. Autoriser les « appareils à proximité » (et la position avant Android 12).
- « Se connecter » : choisir le boîtier dans la liste. Régler, puis « Appliquer » et confirmer.
- La liste ne montre que les boîtiers CAN (marque « systech » ou « nations » dans les données fabricant de l'annonce, ou service de module série annoncé : FFE0, FFE5, FFF0, FFB0, FF00, FFD0, 18F0, AE30 ou FFC0 ; le nom n'est pas utilisé, il est modifiable). Absent ? Fermer la liste, puis « Tous les appareils ».
- Aucun boîtier n'est retenu : la liste s'ouvre à chaque connexion, et l'autorisation du navigateur est rendue à la déconnexion et à l'ouverture.
- Boîtier perdu : nouvel essai après 0,8 s, puis toutes les 4 s. Le réglage en cours est gardé.
- État en haut à droite ; le toucher ouvre les réglages avancés (débit, zone, sensibilité, son, déconnexion).

## Réglages
- Dessin : glisser la poignée ronde (ou la ligne) du plafond, en bleu, ou du radar, en noir. Le plafond avance au mètre, le radar au demi-mètre.
- Règle : la faire défiler pour ajuster au dixième ; toucher un trait l'amène au centre. Lever le doigt ne change pas la valeur.
- Hauteur de pose : gardée dans le téléphone, pas dans le radar. La vérifier en changeant de chariot ou d'appareil.
- Distance écrite = plafond − pose, par pas de 0,1 m, de 2 à 25 m : le plafond réglé reste au moins 2 m au-dessus du radar, et la pose s'arrête 2 m sous le plafond. Radar déjà réglé plus bas : 2 m sont proposés, à appliquer. Zone 20 m et sensibilité 10 proposées d'office.
- Débit : 125 kbit/s par défaut. Le boîtier n'a pas d'écoute seule : « Auto » essaie plusieurs débits et peut perturber le bus.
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

## Historique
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
