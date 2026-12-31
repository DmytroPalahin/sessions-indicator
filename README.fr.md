<div align="center">

# Custom Sessions Indicator

**Sessions, killzones, niveaux de liquidité, prix d'ouverture, opening range, initial balance et tableau de bord — un seul indicateur TradingView, entièrement configurable.**

[![Pine Script](https://img.shields.io/badge/Pine%20Script-v6-2962FF)](https://www.tradingview.com/pine-script-docs/)
[![On TradingView](https://img.shields.io/badge/on-TradingView-131722?logo=tradingview&logoColor=white)](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/)
[![Version](https://img.shields.io/badge/version-4.8.2-blue)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MPL--2.0-brightgreen)](LICENSE)
[![CI](https://github.com/DmytroPalahin/sessions-indicator/actions/workflows/ci.yml/badge.svg)](https://github.com/DmytroPalahin/sessions-indicator/actions/workflows/ci.yml)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-FE5196?logo=conventionalcommits&logoColor=white)](https://www.conventionalcommits.org/)
[![Keep a Changelog](https://img.shields.io/badge/changelog-Keep%20a%20Changelog-E05735)](https://keepachangelog.com/en/1.1.0/)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

[English](README.md) · [Русский](README.ru.md) · **Français**

[**Ouvrir sur TradingView**](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) · [Dernière version](https://github.com/DmytroPalahin/sessions-indicator/releases/latest) · [Paramètres](docs/SETTINGS.md) · [FAQ](docs/FAQ.md) · [Journal des modifications](CHANGELOG.md) · [Signaler un bug](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose)

<a href="https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/"><img src="docs/images/sessions-default.png" alt="Custom Sessions Indicator avec les paramètres par défaut sur EURUSD, 15 minutes : boîtes des sessions Asia, Frankfurt, London et New York" width="100%"></a>

<sub>Paramètres par défaut sur EURUSD, 15 minutes : Asia, Frankfurt, London et New York.</sub>

</div>

---

## De quoi s'agit-il

Un seul indicateur Pine Script v6 qui découpe la journée de trading sur votre graphique. Dès l'installation, il
dessine les sessions Asia, Frankfurt, London et New York sous forme de boîtes de couleur douces. Tout le reste
s'active d'une case à cocher et reste désactivé par défaut : le graphique reste propre tant que vous n'en demandez
pas plus.

On le cherche sous différents noms : indicateur de sessions pour TradingView, plus hauts et plus bas de session,
range asiatique (Asian range), killzones ICT, plus haut et plus bas de la veille, cassure du range d'ouverture
(opening range breakout), balance initiale de la première heure (initial balance). Il réunit tout cela dans un seul
script, et les horaires des sessions suivent d'eux-mêmes le passage à l'heure d'été.

> [!NOTE]
> **Aucune heure à convertir, rien à modifier au printemps ni en automne.** Chaque session suit l'horloge de sa propre
> ville, heure d'été comprise : London commence à 08:00 à Londres toute l'année, quel que soit le fuseau horaire de votre
> graphique. [Comment ça marche, avec l'image d'un changement d'heure](docs/HOURS.md)

| N° | Module | Ce que vous obtenez |
| --- | -------- | -------------- |
| ① | **General** | Profondeur de l'historique, limite d'unité de temps et votre propre fuseau horaire, pour que le tableau affiche chaque session à votre heure |
| ② | **Sessions** | 5 emplacements : Asia, Frankfurt, London, New York et un de réserve, chacun à l'heure locale de sa ville. Le nom, les heures, la ville et la couleur se modifient. Un jeu prêt à l'emploi existe pour les indices américains |
| ③ | **Session display** | Boîte, fond, les deux ou masqué · étiquette avec le nom et l'amplitude, ou le nom dans la boîte · ligne d'ouverture · médiane à 50 % |
| ④ | **Session high / low levels** | Les plus hauts et les plus bas restent sur le graphique jusqu'à ce que le prix les traverse |
| ⑤ | **Killzones** | 5 emplacements de plus avec leur propre apparence, préréglés sur les fenêtres habituelles Asia / London / New York |
| ⑥ | **Previous day / week / month** | PDH/PDL, PWH/PWL, PMH/PML, leurs médianes à 50 % et la clôture de la veille (PDC) — le cours de compensation sur les futures. Les niveaux cassés peuvent s'arrêter ou disparaître |
| ⑦ | **Opening prices** | Ouverture du jour, de la semaine, du mois, de minuit et jusqu'à trois horaires de votre choix, dont deux avec leur propre ville |
| ⑧ | **Opening range and initial balance** | Un opening range et deux initial balances — la première heure de Francfort et celle de New York — chacun avec son interrupteur : boîte du range, lignes prolongées avec étiquettes, médiane, projections, taille du range par rapport à sa moyenne, remplissage entre le haut et le bas et marqueurs de cassure en option ; les jours passés peuvent être masqués |
| ⑨ | **Time tools** | Séparateurs de jours et étiquettes des jours de la semaine |
| ⑩ | **Dashboard** | Quelle session est ouverte, ses heures à votre propre heure, temps restant ou temps avant l'ouverture, amplitude en cours face à sa moyenne, amplitude du jour face à l'ADR |
| ⑪ | **Style** | Taille du texte, style et épaisseur des lignes, options des étiquettes, filtre des niveaux éloignés |
| ⑫ | **Alerts** | Début des sessions et des killzones, cassure des niveaux de session et de la veille, de la semaine ou du mois précédents, cassure des ranges — une seule alerte TradingView pour tout |
| ⑬ | **Statistics** | Combien de fois le plus haut et le plus bas d'une session ont été cassés ensuite, et dans quelle session en premier — compté sur les barres de votre graphique |

## Captures d'écran

Chaque image ci-dessous montre le même indicateur avec quelques cases cochées. Les légendes indiquent lesquelles.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/images/sessions-background.png"><img src="docs/images/sessions-background.png" alt="Sessions dessinées en bandes de fond sur toute la hauteur du graphique"></a>
<b>Sessions sur toute la hauteur</b><br>
<sub>③ <i>Style</i> = <code>Background</code></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/sessions-labels-levels.png"><img src="docs/images/sessions-labels-levels.png" alt="Étiquettes des sessions avec l'amplitude en pips, et plus hauts et plus bas des sessions prolongés jusqu'à ce que le prix les traverse"></a>
<b>Étiquettes et niveaux des sessions</b><br>
<sub>③ <i>Label</i> = <code>Name + range</code> · ④ <i>Extend session high / low until broken</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/killzones-levels.png"><img src="docs/images/killzones-levels.png" alt="Killzones en bandes de fond avec le plus haut et le plus bas de la veille, l'ouverture du jour et l'ouverture de minuit"></a>
<b>Killzones, veille et prix d'ouverture</b><br>
<sub>⑤ <i>Show killzones</i> · ⑥ <i>Previous day high / low</i> · ⑦ <i>Day open</i>, <i>Midnight open</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/opening-range.png"><img src="docs/images/opening-range.png" alt="Boîte de l'opening range avec lignes prolongées, leurs étiquettes, médiane et deux projections"></a>
<b>Opening range</b><br>
<sub>⑧ <i>Show opening range</i>, <i>Projection 2 ×</i> = <code>2</code></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/dashboard-time-tools.png"><img src="docs/images/dashboard-time-tools.png" alt="Tableau de bord avec le statut, le compte à rebours et les amplitudes de chaque session, séparateurs de jours et étiquettes des jours de la semaine"></a>
<b>Tableau de bord et outils de temps</b><br>
<sub>⑩ <i>Show dashboard</i> · ⑨ <i>Day separators</i>, <i>Weekday labels</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/publication-showcase.png"><img src="docs/images/publication-showcase.png" alt="Boîtes des sessions avec étiquettes, killzones en boîtes, plus haut et plus bas de la veille, ouverture du jour et tableau de bord sur un même graphique"></a>
<b>Plusieurs modules ensemble</b><br>
<sub>③ <i>Label</i> = <code>Name + range</code> · ⑤ <i>Show killzones</i>, <i>Style</i> = <code>Box</code> · ⑥ <i>Previous day high / low</i> · ⑦ <i>Day open</i> · ⑩ <i>Show dashboard</i>, <i>Hours on my clock</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/initial-balance.png"><img src="docs/images/initial-balance.png" alt="Deux initial balances, la première heure de Francfort et celle de New York, chacun avec son étiquette de taille, ses lignes prolongées et leurs étiquettes"></a>
<b>Initial balance</b><br>
<sub>⑧ <i>Show initial balance</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/ranges-together.png"><img src="docs/images/ranges-together.png" alt="L'opening range et les deux initial balances pendant la matinée de New York, avec des étiquettes communes là où leurs lignes se rejoignent"></a>
<b>Opening range et initial balance ensemble</b><br>
<sub>⑧ <i>Show opening range</i> · <i>Show initial balance</i>, pendant la matinée de New York</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/dax-day.png"><img src="docs/images/dax-day.png" alt="Le future DAX avec l'enchère d'ouverture, l'heure qui la précède et l'enchère de la mi-journée en zones colorées, le prix à 17:30 et la clôture de la veille"></a>
<b>Une journée sur le future DAX</b><br>
<sub>⑧ <i>Opening range fill</i>, <i>IB fill</i> · ⑦ <i>Custom open 2</i> · ⑥ <i>Previous day close</i> · tous les réglages : <a href="docs/INITIAL-BALANCE.md#example-9--a-full-day-on-the-dax-future">exemple 9</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/opening-prices.png"><img src="docs/images/opening-prices.png" alt="Les prix d'ouverture de Londres et de New York, l'ouverture du jour et la clôture de la veille sur un même graphique"></a>
<b>Prix d'ouverture par ville</b><br>
<sub>⑦ <i>Day open</i>, <i>Custom open 2</i>, <i>Custom open 3</i> · ⑥ <i>Previous day close</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/sessions-us-index.png"><img src="docs/images/sessions-us-index.png" alt="Le Nasdaq 100 avec les sessions Asia, London, NY AM, Lunch et NY PM sur deux jours de bourse"></a>
<b>Sessions pour les indices américains</b><br>
<sub>② <i>Session set</i> = <code>US index</code> · ③ <i>Label</i> = <code>Name</code>, <code>Center</code> · <a href="docs/SETTINGS.md#a-ready-set-for-us-indices">les heures</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/previous-day-close.png"><img src="docs/images/previous-day-close.png" alt="Plus haut, plus bas et clôture de la veille sur le future DAX, avec les lignes des jours précédents"></a>
<b>La veille et sa clôture</b><br>
<sub>⑥ <i>Previous day high / low</i>, <i>Previous day close</i>, <i>Keep past periods</i> · ⑪ <i>Price in level labels</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/overnight-regular.png"><img src="docs/images/overnight-regular.png" alt="La nuit et la séance régulière du Nasdaq 100 dans deux boîtes, leurs plus bas prolongés vers la droite"></a>
<b>La nuit et la séance régulière</b><br>
<sub>② <code>1800-0930</code>, <code>0930-1600</code> · ④ <i>Extend session high / low until broken</i> · <a href="docs/SETTINGS.md#overnight-and-regular-hours">tous les réglages</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/vertical-lines.png"><img src="docs/images/vertical-lines.png" alt="Quatre lignes verticales colorées par jour sur le Nasdaq 100 : l'ouverture de Londres, 08:30, 09:30 et 16:00 à New York"></a>
<b>Lignes verticales aux heures choisies</b><br>
<sub>⑤ <i>Show killzones</i>, une ligne d'une minute : <code>0930-0931</code> · <a href="docs/SETTINGS.md#vertical-lines-at-chosen-hours">tous les réglages</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/name-inside-the-box.png"><img src="docs/images/name-inside-the-box.png" alt="Les noms Asia, London et New York écrits en grand et en pâle à l'intérieur de leurs boîtes"></a>
<b>Le nom de la session dans sa boîte</b><br>
<sub>③ <i>Name inside the box</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/previous-day-broken.png"><img src="docs/images/previous-day-broken.png" alt="Plus haut, plus bas et médiane de la veille sur EURUSD, les niveaux cassés en pointillé et arrêtés à la barre de la cassure"></a>
<b>Les niveaux encore intacts</b><br>
<sub>⑥ <i>Previous day high / low</i>, <i>Midline (50%)</i>, <i>Broken levels</i> = <code>Stop, faded</code> · <a href="docs/SETTINGS.md#levels-that-have-been-broken">le détail</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/statistics.png"><img src="docs/images/statistics.png" alt="Un tableau qui compte dans quelle session le plus haut et le plus bas de l'Asie ont été cassés en premier"></a>
<b>Statistiques</b><br>
<sub>⑬ <i>Show statistics</i> · ⑩ <i>Show dashboard</i></sub>
</td>
<td width="50%" valign="top">
<b>Comment le lire</b><br>
Le graphique contient 214 jours. Dans 43 % des cas, Londres a été la première à casser le plus haut de l'Asie, dans 48 % le plus bas. Dans 35 % des cas, le plus haut a tenu jusqu'à la session asiatique suivante. C'est un décompte du passé, pas une prévision : <a href="docs/SETTINGS.md#-statistics">la méthode</a>.
</td>
</tr>
</table>

<sub>EURUSD en 30, 15 et 5 minutes, le future DAX et le Nasdaq 100 en 15 minutes, thème de graphique clair. Cliquez sur une image pour l'ouvrir en taille réelle.</sub>

## Démarrage rapide

**Depuis TradingView.** Ouvrez la [publication sur TradingView](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) et cliquez sur **Use on chart**. La
publication est en open source : TradingView affiche son code sur la page, et ce code est le fichier de ce
dépôt.

**Depuis le code source.**

1. Ouvrez [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) et copiez le fichier en entier.
2. Sur TradingView, ouvrez un graphique, puis le **Pine Editor**.
3. Remplacez le contenu de l'éditeur par le code copié et cliquez sur **Add to chart**.
4. Ouvrez les **Settings** de l'indicateur pour activer les modules. Les étiquettes avec le nom et l'amplitude de la
   session se trouvent dans *③ Session display → Label*.

Les sessions nécessitent un graphique intrajournalier (60 minutes ou moins par défaut).

L'indicateur fonctionne avec l'abonnement gratuit de TradingView ; seules les alertes demandent un abonnement payant.
[Ce qui change avec l'abonnement gratuit](docs/FAQ.md#does-it-work-on-the-free-tradingview-plan)

## Sessions par défaut

Chaque session est écrite à l'heure locale de sa propre ville et suit le changement d'heure de cette ville. Le
graphique la dessine à votre heure : il n'y a rien à convertir. [HOURS.md](docs/HOURS.md) montre ce qui se passe pendant les semaines
où seules certaines villes ont changé d'heure.

| Emplacement | Nom | Heures | Ville | Activé |
| ------ | ------ | ------- | ------ | ---- |
| 1 | Asia | 08:00 – 16:00 | Tokyo | oui |
| 2 | Frankfurt | 08:00 – 09:00 | Frankfurt | oui |
| 3 | London | 08:00 – 16:00 | London | oui |
| 4 | New York | 08:00 – 16:00 | New York | oui |
| 5 | Sydney | 08:00 – 16:00 | Sydney | non |

Asia, London, New York et Sydney correspondent à la journée de travail 08:00 – 16:00 de leur ville. Frankfurt est
l'heure qui précède l'ouverture de Londres. Asia est bleue, Frankfurt violette, London
verte et New York orange, dessinées en boîtes douces sans bordure. *③ Session display → Style → Background* colore
toute la hauteur du graphique au lieu de l'amplitude.

Pour le Nasdaq, le S&P 500 et le Dow, *② Session set → US index* dessine un jeu prêt à l'emploi à la place des lignes :
Asia, London, NY AM, Lunch et NY PM. Voir [les heures et une image](docs/SETTINGS.md#a-ready-set-for-us-indices).

Killzones par défaut : Asia 20:00 – 00:00, London 02:00 – 05:00, NY AM 07:00 – 10:00, NY Lunch 12:00 – 13:00,
NY PM 13:30 – 16:00, en heure de New York — le *Clock* de ce groupe. Ce sont des conventions, pas des règles :
chaque fenêtre est modifiable.

Cochez *⑩ Dashboard → Hours on my clock* : un petit tableau affiche les heures de chaque session à votre heure.
TradingView n'indique pas à un indicateur quel fuseau horaire votre graphique affiche : choisissez-le dans
*① General → My timezone*. Pour saisir les heures telles que vous les voyez sur votre graphique, décochez *Hours
are local* sous les lignes des sessions.

## Documentation

La documentation détaillée est rédigée en anglais.

| Document | À lire pour |
| ---------- | -------------------------- |
| [docs/SETTINGS.md](docs/SETTINGS.md) | savoir ce que fait chaque paramètre et quelle est sa valeur par défaut |
| [docs/HOURS.md](docs/HOURS.md) | comprendre pourquoi les sessions restent justes au changement d'heure, et quelle horloge suit chaque partie |
| [docs/INITIAL-BALANCE.md](docs/INITIAL-BALANCE.md) | régler l'initial balance pour votre marché et lire ce qu'il trace, par l'exemple |
| [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md) | voir ce que montre chaque unité de temps du graphique, de 1 minute à 4 heures, avec des captures |
| [docs/FAQ.md](docs/FAQ.md) | régler « rien ne s'affiche » ou « les sessions sont décalées d'une heure » |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | comprendre ou modifier le code |
| [docs/TESTING.md](docs/TESTING.md) | tester une modification avant de l'envoyer |
| [CONTRIBUTING.md](CONTRIBUTING.md) | installer les outils, envoyer une modification, ou voir comment fonctionnent les vérifications et les versions du dépôt |
| [docs/PUBLISHING.md](docs/PUBLISHING.md) | publier une version sur TradingView |
| [CHANGELOG.md](CHANGELOG.md) | voir ce qui a changé d'une version à l'autre |
| [SUPPORT.md](SUPPORT.md) | poser une question ou signaler un problème |

## Comportement

- **Aucun repaint depuis le futur.** Les valeurs du jour, de la semaine et du mois précédents sont lues avec un
  décalage d'une barre : une barre historique montre exactement ce qui était connu à sa clôture.
- **Un niveau de session est cassé par un passage du prix.** Un plus haut est cassé par un plus haut supérieur, un
  plus bas par un plus bas inférieur.
- **Une cassure de l'opening range ou de l'initial balance exige une clôture.** Quand les marqueurs sont activés,
  l'un d'eux apparaît dès qu'une barre clôture en dehors du range.
- **Les niveaux en cours ne peuvent pas disparaître.** TradingView ne conserve que les 500 lignes, étiquettes et
  boîtes les plus récentes. Les niveaux en cours sont redessinés sur la dernière barre : la limite ne supprime donc
  que l'historique ancien.

## Limites

Elles découlent du fonctionnement de Pine Script et de TradingView. Elles sont listées pour que rien ne vous
surprenne.

- Les sessions, les killzones, l'opening range et l'initial balance sont des outils intrajournaliers. Ils se masquent
  au-dessus de l'unité de temps définie dans *① General*, 1 heure par défaut, car les barres des unités de temps
  supérieures ne commencent pas là où commencent les sessions. Si rien d'autre n'est activé, le graphique y est vide.
  Jusqu'à cette limite, les niveaux des ranges sont exacts dans toutes les unités de temps ; la boîte couvre les barres
  qui contiennent la fenêtre : 09:30 – 10:30 en 1 heure a une boîte de 09:00 à 11:00. [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md) montre chaque unité de temps.
- Les niveaux éloignés du prix écrasent les bougies, car TradingView fait tenir tous les niveaux d'un indicateur dans
  l'échelle des prix. *⑪ Style → Hide levels farther than* les retire ; l'option *Scale price chart only* du menu de
  l'échelle des prix aussi.
- L'horloge du tableau de bord suit l'horaire, pas le calendrier de la bourse : elle ignore les week-ends et les
  jours fériés. Comme tout script, elle se met à jour quand le graphique reçoit un tick.
- Les moyennes des sessions sont calculées sur les barres chargées sur le graphique.

## État du projet

La version 4.8.2 est la version actuelle, celle qui est publiée sur TradingView. Elle compile et fonctionne sans
erreur ni avertissement, et elle a été exécutée sur des graphiques forex, crypto, futures et actions, et sur le forex
dans toutes les unités de temps, de 1 seconde à l'hebdomadaire. Le journal de vérification de
[docs/TESTING.md](docs/TESTING.md) indique ce qui a été vérifié et ce qui reste ouvert.

## Feuille de route

- Projections en écarts-types de l'amplitude d'une session choisie
- Profil de volume par session
- Quand la liste des niveaux est pleine, retirer d'abord les niveaux cassés, pas ceux encore valides
- VWAP de session, recalculé à chaque session, jour, semaine ou mois — module écrit et testé sur des graphiques
  réels, présent dans les versions 1.0 à 1.4 : le tag [`v1.4.0`](https://github.com/DmytroPalahin/sessions-indicator/tree/v1.4.0) en garde le code jusqu'à
  une prochaine version

Une idée ? [Ouvrez une demande de fonctionnalité](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose).

## Liens

| | |
| --- | --- |
| Indicateur sur TradingView | [Sessions, Killzones, Opening Range and Dashboard with Auto DST](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) |
| Auteur sur TradingView | [dmitry_plhn](https://www.tradingview.com/u/dmitry_plhn/) |
| Tutoriel sur TradingView | [How to read a trading day by sessions: Asia, London, New York](https://www.tradingview.com/chart/EURUSD/FphEacgY-How-to-read-a-trading-day-by-sessions-Asia-London-New-York/) (en anglais) |
| Tutoriel sur TradingView | [Killzones and opening prices: one clean intraday chart](https://www.tradingview.com/chart/NAS100USD/hAzMYkwU-Killzones-and-opening-prices-one-clean-intraday-chart/) (en anglais) |
| Code source | [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) |
| Dernière version | [DmytroPalahin/sessions-indicator/releases/latest](https://github.com/DmytroPalahin/sessions-indicator/releases/latest) |
| Toutes les versions | [Releases](https://github.com/DmytroPalahin/sessions-indicator/releases) · [Journal des modifications](CHANGELOG.md) |
| Bugs et idées | [Issues](https://github.com/DmytroPalahin/sessions-indicator/issues) |
| Signalements de sécurité | [SECURITY.md](SECURITY.md) |

## Contribution et support

Les rapports de bugs, les idées et les pull requests sont les bienvenus. Commencez par
[CONTRIBUTING.md](CONTRIBUTING.md) : chaque modification, les miennes comprises, passe par une issue et une pull
request, et `make` lance les vérifications que lance la CI, sauf les hooks de pre-commit. Pour obtenir de l'aide,
voyez [SUPPORT.md](SUPPORT.md). Merci de respecter le [Code de conduite](CODE_OF_CONDUCT.md).

## Licence

[Mozilla Public License 2.0](LICENSE). Vous pouvez utiliser, modifier et partager le script ; les modifications de
ses fichiers restent ouvertes sous la même licence.

## Avertissement

Cet indicateur est un outil d'analyse graphique. Il ne constitue pas un conseil financier et ne prédit pas le
marché. Le trading comporte des risques ; vous êtes responsable de vos propres décisions.
