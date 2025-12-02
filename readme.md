# M0 - Veille technologique pour Impact France


## 1. Contexte du projet
Dans le cadre d’une demande de projet IA, le client souhaite une documentation de veille **structurée et actionnable**, avec une attention particulière sur :

- **Biais éthiques**
- **Gouvernance des données**
- **Protection de la vie privée**

Cette veille ne consiste pas seulement à “lire des médias”, mais à **installer un rituel** permettant de :

1. **Automatiser la collecte**
2. **Évaluer la fiabilité**
3. **Analyser selon les besoins client**
4. **Partager et capitaliser**

---

## 2. Objectifs de la veille
### Objectif général
Mettre en place une veille IA, régulière et reproductible, pour sécuriser les décisions techniques et éthiques du projet client.

### Objectifs spécifiques
- Centraliser les sources pertinentes en un seul endroit.
- Détecter les nouveaux risques, régulations, méthodes...
- Construire une base de preuves et références auditables.
- Produire une synthèse partagée aux parties prenantes.

---

## 3. Périmètre thématique
La veille couvre ces axes :

### 3.1 Biais éthiques
- les données (incomplètes, déséquilibrées ou biaisées historiquement)
- biais de représentation / sélection (choix de conception, simplifications techniques ... )
- biais culturels, sociaux, genre (stéréotypes de genre, d’origine ou de statut social)

### 3.2 Gouvernance des données
- qualité, traçabilité, documentation
- ownership et responsabilité

### 3.3 Vie privée & conformité
- RGPD, anonymisation, sécurité ...
---

## 4. Outils retenus
Le rituel utilise **Feedly** et **Google Alerts**, complétés par **Semantic Scholar**.

### 4.1 Feedly (agrégateur RSS)
**Rôle :** centraliser les sources et lire via une seule interface.  
**Organisation :**
- Dossier **“IA éthique”**
- Dossier **“Gouvernance_protection_securité”**


### 4.2 Google Alerts
**Rôle :** push automatique d’alertes sur mots-clés.  
**Périodicité :** hebdomadaire.

### 4.3 Semantic Scholar
**Rôle :** suivi d’articles scientifiques à haut niveau de preuve.  
Possibilité de créer des alertes par email
**Exemples de filtres :**
- *bias mitigation*
- *fairness machine learning*
- *privacy-preserving ML*
- *AI data governance*

---

## 5. Paramétrage concret 

### 5.1 Exemples de flux RSS ajoutés dans Feedly


***IA éthique***

* Inria – News & Events (recherche IA de confiance, biais, évaluation)
Flux Inria actualités : https://www.inria.fr/fr/news_events/rss.xml
Bon pour capter les travaux FR/UE sur IA fiable, audit de biais, robustesse, etc.
ActuIA – actualités IA + éthique

* Flux principal ActuIA : https://www.actuia.com/feed/
Média FR dédié à l’IA, avec une rubrique explicite “Éthique de l’IA” et beaucoup d’articles sur biais, fairness, régulation.

* Recherche intelligente par mots clés


***Gouvernance / Sécurité / privacy***

* CNIL – actualités officielles
Flux CNIL : https://www.cnil.fr/fr/rss.xml
Source n°1 en FR : décisions, recommandations, sanctions, lignes directrices RGPD.

* Actualité de la cybersécurité — Siècle Digital
https://siecledigital.fr/cybersecurite/

* Recherche par key words : l'outil integre la possibilité
de recherche par mot clé comme : "AI biais", "Data gouverance" 

### 5.2 Google Alerts (mots-clés)

Alertes hebdomadaires sur mots-clés, comme : “AI bias”, “data governance”
-> Ne pas rater les sujets urgents ou émergents

## 6. Automatisation de collecte (script exemple)

Script Python minimal pour récupérer les derniers articles RSS et générer un fichier Markdown hebdomadaire.

```bash

import feedparser
from datetime import date

FEEDS = [
    "https://export.arxiv.org/rss/cs.AI",
    "https://export.arxiv.org/rss/cs.LG",
    "https://www.schneier.com/blog/atom.xml"
]

LIMIT_PER_FEED = 5
entries = []

for url in FEEDS:
    feed = feedparser.parse(url)
    entries.extend(feed.entries[:LIMIT_PER_FEED])

output = f"veille_ia_responsable_{date.today()}.md"

with open(output, "w", encoding="utf-8") as f:
    f.write("# Veille IA Responsable – Résumé hebdomadaire\n\n")
    for e in entries:
        f.write(f"## [{e.title}]({e.link})\n")
        f.write(f"*Publié le : {getattr(e, 'published', 'N/A')}*\n\n")
        summary = getattr(e, 'summary', '')
        f.write(summary[:400].replace('\n',' ') + "...\n\n")

```

## 7. Méthodologie d’analyse
### 7.1 Filtrage qualité / fiabilité

Chaque source est notée selon :

Type : scientifique / institutionnelle / média

Auteur : réputation, expertise, affiliation

Date : actualité et pertinence contextuelle

Preuves : citations, données, reproductibilité

Les sources institutionnelles et scientifiques sont priorisées.
Les médias servent surtout à détecter tendances et cas d’usage.

### 7.2 Grille de lecture pour le client

Pour chaque élément retenu :

Résumé (5 lignes max)

Lien direct

Risques / opportunités

Impact sur le projet client

Niveau de preuve (faible / moyen / fort)

## 8. Synthèse (exemple de restitution)

Cette section est destinée à être alimentée chaque semaine.

Semaine 1 — Résumé rapide

Biais :  ...

Gouvernance : ...

Vie privée : ...




