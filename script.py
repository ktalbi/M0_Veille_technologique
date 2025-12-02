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
