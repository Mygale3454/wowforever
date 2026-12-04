# Sources à balayer à chaque « MAJ du site »

## Français
- https://wowforever.judgehype.com (news + correctifs traduits)
- https://kami-labs.fr/wow-forever/
- dépôt forge (changelog.json : patchs, talents)

## Anglais
- https://wowforever.news/ (agrégateur : Wowhead, Icy Veins, Blizzard… le meilleur point d'entrée)
- https://www.wowhead.com/forever + https://www.wowhead.com/forever/blue-tracker (messages Blizzard)
- https://news.blizzard.com (correctifs officiels « WoW: Forever Hotfixes - <date> »)
- https://us.forums.blizzard.com/en/wow/c/wow-forever/346 (forum, bugs)
- https://wowforevertalents.com/patch-notes/ , https://foreverchanges.pro/patch-notes (notes classe par classe)
- https://www.icy-veins.com/wow-forever/ (demandé par Mygale le 4 déc. 2026 : à balayer à chaque MAJ ; si la page bloque, passer par la recherche web « site:icy-veins.com/wow-forever/news » ou wowforever.news)
- Maxroll : pas lisible directement, passer par la recherche web

## Allemand
- https://www.chromie.de/forever (news rapides, souvent des infos que personne d'autre n'a)
- https://www.kritgaming.de/wow-forever (blueposts résumés)
- https://mmonster.co/de/wow-forever/guides/articles (+ /changelog)
- https://space4games.com/de/games/world-of-warcraft-forever-guides/
- https://mein-mmo.de , https://jessirocks.tv/wow-forever/

Règle : toujours vérifier les noms français dans f_new.sqlite (table l10n, locale frFR),
et dire clairement quand une info n'est pas confirmée par Blizzard.

## Vignettes des news
Chaque news de js/news.js a un thème `cat` et la vignette `images/news/cat-<cat>.jpg` :
donjons, metiers, jcj, classes, races, correctifs, quetes, objets, general, videos, site.
Pour changer le style : tools/vignettes_news.py.
