<div align="center">

# Custom Sessions Indicator

**Sessions, killzones, liquidity levels, opening prices, opening range, initial balance and a dashboard — one TradingView overlay, every part of it configurable.**

[![Pine Script](https://img.shields.io/badge/Pine%20Script-v6-2962FF)](https://www.tradingview.com/pine-script-docs/)
[![On TradingView](https://img.shields.io/badge/on-TradingView-131722?logo=tradingview&logoColor=white)](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/)
[![Version](https://img.shields.io/badge/version-4.8.2-blue)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MPL--2.0-brightgreen)](LICENSE)
[![CI](https://github.com/DmytroPalahin/sessions-indicator/actions/workflows/ci.yml/badge.svg)](https://github.com/DmytroPalahin/sessions-indicator/actions/workflows/ci.yml)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-FE5196?logo=conventionalcommits&logoColor=white)](https://www.conventionalcommits.org/)
[![Keep a Changelog](https://img.shields.io/badge/changelog-Keep%20a%20Changelog-E05735)](https://keepachangelog.com/en/1.1.0/)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

**English** · [Русский](README.ru.md) · [Français](README.fr.md)

[**Open on TradingView**](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) · [Latest release](https://github.com/DmytroPalahin/sessions-indicator/releases/latest) · [Settings](docs/SETTINGS.md) · [FAQ](docs/FAQ.md) · [Changelog](CHANGELOG.md) · [Report a bug](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose)

<a href="https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/"><img src="docs/images/sessions-default.png" alt="Custom Sessions Indicator with default settings on EURUSD, 15 minutes: Asia, Frankfurt, London and New York session boxes" width="100%"></a>

<sub>Default settings on EURUSD, 15 minutes: Asia, Frankfurt, London and New York.</sub>

</div>

---

## What it is

A single Pine Script v6 indicator that maps the trading day on your chart. Out of the box it draws the Asia,
Frankfurt, London and New York sessions as soft colour boxes. Everything else is one checkbox away and off by default,
so the chart stays clean until you ask for more.

People look for it under different names: a TradingView session indicator, session high and low levels, the Asian
range, ICT killzones, previous day high and low, an opening range breakout tool, the initial balance of the first
hour. It is all of these in one script, and the session hours follow daylight-saving time on their own.

> [!NOTE]
> **No hours to convert, nothing to change in spring and autumn.** Every session keeps the clock of its own city, daylight
> saving time included: London starts at 08:00 in London all year, whatever timezone your chart shows.
> [How it works, with a picture of a clock change](docs/HOURS.md)

| # | Module | What you get |
| --- | -------- | -------------- |
| ① | **General** | History depth, timeframe limit, and your own timezone, so the dashboard can show every session on your clock |
| ② | **Sessions** | 5 slots: Asia, Frankfurt, London, New York and one spare, each in the local time of its city. Name, hours, city and colour are yours to change. There is also a ready set for US indices |
| ③ | **Session display** | Box, background, both or hidden · label with name and range, or the name inside the box · open line · 50% midline |
| ④ | **Session high / low levels** | Highs and lows stay on the chart until price trades through them |
| ⑤ | **Killzones** | 5 more slots with their own look, preset to the usual Asia / London / New York windows |
| ⑥ | **Previous day / week / month** | PDH/PDL, PWH/PWL, PMH/PML, their 50% midlines, and the previous day's close (PDC) — the settlement on futures. Broken levels can stop or disappear |
| ⑦ | **Opening prices** | Day, week, month, midnight and up to three times of day of your choice, two of them with a city of their own |
| ⑧ | **Opening range and initial balance** | An opening range and two initial balances — the first hour of Frankfurt and of New York — each with its own switch: range box, extended lines with labels, midline, projections, the size of the range against its average, an optional fill between the high and the low, optional breakout markers; past days can be hidden |
| ⑨ | **Time tools** | Day separators and weekday labels |
| ⑩ | **Dashboard** | Which session is open, its hours on your own clock, time left or time to open, current range against its average, day range against ADR |
| ⑪ | **Style** | Text size, line style and width, label options, a filter for distant levels |
| ⑫ | **Alerts** | Session and killzone starts, broken session and previous day, week or month levels, range breakouts — one TradingView alert for all of them |
| ⑬ | **Statistics** | How often the high and the low of a session were broken later, and in which session first — counted on the bars of your chart |

## Screenshots

Every picture below is the same indicator with a few checkboxes switched on. The captions name them.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/images/sessions-background.png"><img src="docs/images/sessions-background.png" alt="Sessions drawn as background bands that fill the whole height of the chart"></a>
<b>Sessions in full height</b><br>
<sub>③ <i>Style</i> = <code>Background</code></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/sessions-labels-levels.png"><img src="docs/images/sessions-labels-levels.png" alt="Session labels with the range in pips, and session highs and lows extended until price trades through them"></a>
<b>Labels and session levels</b><br>
<sub>③ <i>Label</i> = <code>Name + range</code> · ④ <i>Extend session high / low until broken</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/killzones-levels.png"><img src="docs/images/killzones-levels.png" alt="Killzones as background bands with the previous day high and low, the day open and the midnight open"></a>
<b>Killzones, previous day and opening prices</b><br>
<sub>⑤ <i>Show killzones</i> · ⑥ <i>Previous day high / low</i> · ⑦ <i>Day open</i>, <i>Midnight open</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/opening-range.png"><img src="docs/images/opening-range.png" alt="Opening range box with extended lines, their labels, midline and two projections"></a>
<b>Opening range</b><br>
<sub>⑧ <i>Show opening range</i>, <i>Projection 2 ×</i> = <code>2</code></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/dashboard-time-tools.png"><img src="docs/images/dashboard-time-tools.png" alt="Dashboard with the status, countdown and ranges of every session, day separators and weekday labels"></a>
<b>Dashboard and time tools</b><br>
<sub>⑩ <i>Show dashboard</i> · ⑨ <i>Day separators</i>, <i>Weekday labels</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/publication-showcase.png"><img src="docs/images/publication-showcase.png" alt="Session boxes with labels, killzones as boxes, the previous day high and low, the day open and the dashboard on one chart"></a>
<b>Several modules together</b><br>
<sub>③ <i>Label</i> = <code>Name + range</code> · ⑤ <i>Show killzones</i>, <i>Style</i> = <code>Box</code> · ⑥ <i>Previous day high / low</i> · ⑦ <i>Day open</i> · ⑩ <i>Show dashboard</i>, <i>Hours on my clock</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/initial-balance.png"><img src="docs/images/initial-balance.png" alt="Two initial balances, the first hour of Frankfurt and of New York, each with a size label, extended lines and their labels"></a>
<b>Initial balance</b><br>
<sub>⑧ <i>Show initial balance</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/ranges-together.png"><img src="docs/images/ranges-together.png" alt="The opening range and both initial balances during the New York morning, with shared labels where their lines meet"></a>
<b>Opening range and initial balance together</b><br>
<sub>⑧ <i>Show opening range</i> · <i>Show initial balance</i>, during the New York morning</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/dax-day.png"><img src="docs/images/dax-day.png" alt="The DAX future with the opening auction, the hour before it and the intraday auction as filled zones, the price at 17:30 and the previous close"></a>
<b>A day on the DAX future</b><br>
<sub>⑧ <i>Opening range fill</i>, <i>IB fill</i> · ⑦ <i>Custom open 2</i> · ⑥ <i>Previous day close</i> · all settings: <a href="docs/INITIAL-BALANCE.md#example-9--a-full-day-on-the-dax-future">example 9</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/opening-prices.png"><img src="docs/images/opening-prices.png" alt="The opening prices of London and of New York, the day open and the previous close on one chart"></a>
<b>Opening prices by city</b><br>
<sub>⑦ <i>Day open</i>, <i>Custom open 2</i>, <i>Custom open 3</i> · ⑥ <i>Previous day close</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/sessions-us-index.png"><img src="docs/images/sessions-us-index.png" alt="The Nasdaq 100 with the sessions Asia, London, NY AM, Lunch and NY PM on two trading days"></a>
<b>Sessions for US indices</b><br>
<sub>② <i>Session set</i> = <code>US index</code> · ③ <i>Label</i> = <code>Name</code>, <code>Center</code> · <a href="docs/SETTINGS.md#a-ready-set-for-us-indices">the hours</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/previous-day-close.png"><img src="docs/images/previous-day-close.png" alt="Previous day high, low and close on the DAX future, with the lines of earlier days"></a>
<b>Previous day with its close</b><br>
<sub>⑥ <i>Previous day high / low</i>, <i>Previous day close</i>, <i>Keep past periods</i> · ⑪ <i>Price in level labels</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/overnight-regular.png"><img src="docs/images/overnight-regular.png" alt="The night and the regular session of the Nasdaq 100 as two boxes, with their lows extended to the right"></a>
<b>Overnight and regular hours</b><br>
<sub>② <code>1800-0930</code>, <code>0930-1600</code> · ④ <i>Extend session high / low until broken</i> · <a href="docs/SETTINGS.md#overnight-and-regular-hours">all settings</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/vertical-lines.png"><img src="docs/images/vertical-lines.png" alt="Four coloured vertical lines a day on the Nasdaq 100, at the open of London, at 08:30, 09:30 and 16:00 in New York"></a>
<b>Vertical lines at chosen hours</b><br>
<sub>⑤ <i>Show killzones</i>, a row of one minute: <code>0930-0931</code> · <a href="docs/SETTINGS.md#vertical-lines-at-chosen-hours">all settings</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/name-inside-the-box.png"><img src="docs/images/name-inside-the-box.png" alt="The names Asia, London and New York printed large and pale inside their boxes"></a>
<b>Session names inside the boxes</b><br>
<sub>③ <i>Name inside the box</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/previous-day-broken.png"><img src="docs/images/previous-day-broken.png" alt="Previous day high, low and midline on EURUSD, the broken ones dotted and stopped at the bar that broke them"></a>
<b>Which levels are still untouched</b><br>
<sub>⑥ <i>Previous day high / low</i>, <i>Midline (50%)</i>, <i>Broken levels</i> = <code>Stop, faded</code> · <a href="docs/SETTINGS.md#levels-that-have-been-broken">how it works</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/statistics.png"><img src="docs/images/statistics.png" alt="A table that counts in which session the high and the low of Asia were broken first"></a>
<b>Statistics</b><br>
<sub>⑬ <i>Show statistics</i> · ⑩ <i>Show dashboard</i></sub>
</td>
<td width="50%" valign="top">
<b>How to read it</b><br>
The chart holds 214 days. On 43% of them London was the first to break the high of Asia, on 48% the low. On 35% the high held until the next Asian session. It is a count of the past, not a forecast: <a href="docs/SETTINGS.md#-statistics">how it counts</a>.
</td>
</tr>
</table>

<sub>EURUSD on 30, 15 and 5 minutes, the DAX future and the Nasdaq 100 on 15 minutes, light chart theme. Click a picture to open it in full size.</sub>

## Quick start

**From TradingView.** Open the [publication on TradingView](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) and press **Use on chart**. The
publication is open-source: TradingView shows its code on the page, and that code is the file in this repository.

**From the source.**

1. Open [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) and copy the whole file.
2. On TradingView open any chart, then the **Pine Editor**.
3. Replace the editor content with the copied code and press **Add to chart**.
4. Open the indicator **Settings** to switch modules on. Labels with the session name and range are in
   *③ Session display → Label*.

The indicator needs an intraday chart for sessions (60 minutes or lower by default).

It works on the free TradingView plan; only the alerts need a paid one.
[What is different on the free plan](docs/FAQ.md#does-it-work-on-the-free-tradingview-plan)

## Default sessions

Every session is written in the local time of its own city and follows that city's daylight saving time. The chart
draws it on your clock, so there is nothing to convert. [HOURS.md](docs/HOURS.md) shows how that works in the weeks when
only some of the cities have changed their clocks.

| Slot | Name | Hours | City | On |
| ------ | ------ | ------- | ------ | ---- |
| 1 | Asia | 08:00 – 16:00 | Tokyo | yes |
| 2 | Frankfurt | 08:00 – 09:00 | Frankfurt | yes |
| 3 | London | 08:00 – 16:00 | London | yes |
| 4 | New York | 08:00 – 16:00 | New York | yes |
| 5 | Sydney | 08:00 – 16:00 | Sydney | no |

Asia, London, New York and Sydney are the 08:00 – 16:00 working day of their city.
Frankfurt is the hour before London opens. Asia is blue, Frankfurt purple, London green and New York orange, drawn
as soft boxes without a border. *③ Session display → Style → Background* shades the whole height of the chart
instead of the range.

For the Nasdaq, the S&P 500 and the Dow, *② Session set → US index* draws a ready set in place of the rows: Asia, London,
NY AM, Lunch and NY PM. See [the hours and a picture](docs/SETTINGS.md#a-ready-set-for-us-indices).

Killzone presets: Asia 20:00 – 00:00, London 02:00 – 05:00, NY AM 07:00 – 10:00, NY Lunch 12:00 – 13:00,
NY PM 13:30 – 16:00, in New York time — the *Clock* of that group. These are conventions, not rules: every window
is editable.

Tick *⑩ Dashboard → Hours on my clock* and a small table shows the hours of every session on your own clock.
TradingView does not tell an indicator which timezone your chart shows, so pick it in *① General → My timezone*.
To type the hours as you see them on your chart, untick *Hours are local* under the session rows.

## Documentation

| Document | Read it when you want to |
| ---------- | -------------------------- |
| [docs/SETTINGS.md](docs/SETTINGS.md) | know what every input does and what its default is |
| [docs/HOURS.md](docs/HOURS.md) | see why the sessions stay right when the clocks change, and which clock each part uses |
| [docs/INITIAL-BALANCE.md](docs/INITIAL-BALANCE.md) | set up the initial balance for your market and read what it draws, by example |
| [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md) | see what each chart timeframe shows, from 1 minute to 4 hours, with snapshots |
| [docs/FAQ.md](docs/FAQ.md) | fix "nothing is drawn" or "sessions are an hour off" |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | understand or change the code |
| [docs/TESTING.md](docs/TESTING.md) | test a change before sending it |
| [CONTRIBUTING.md](CONTRIBUTING.md) | set up the tools, send a change, or see how the checks and the releases of the repository work |
| [docs/PUBLISHING.md](docs/PUBLISHING.md) | publish a release on TradingView |
| [CHANGELOG.md](CHANGELOG.md) | see what changed between versions |
| [SUPPORT.md](SUPPORT.md) | ask a question or report a problem |

## How it behaves

- **No repainting from the future.** Previous day / week / month values are read with a one-bar offset, so a
  historical bar shows exactly what was known when it closed.
- **Session levels break on a trade-through.** A high is broken by a higher high, a low by a lower low.
- **Opening range and initial balance breakouts need a close.** With the markers switched on, one appears when a
  bar closes outside the range.
- **Live levels cannot disappear.** TradingView keeps only the newest 500 lines, labels and boxes. Current levels are
  redrawn on the last bar, so the limit only ever removes old history.

## Limitations

These come from how Pine Script and TradingView work. They are listed so that nothing surprises you.

- Sessions, killzones, the opening range and the initial balance are intraday tools. They hide above the timeframe
  set in *① General*, 1 hour by default, because the bars of higher timeframes do not start where sessions start.
  When nothing else is switched on, the chart is empty there.
  Up to that limit the levels of the ranges are exact on every timeframe; the box covers the bars that hold the window,
  so 09:30 – 10:30 on 1 hour has a box from 09:00 to 11:00. [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md) shows every
  timeframe.
- Levels far from price squeeze the candles, because TradingView fits every level of an indicator into the price
  scale. *⑪ Style → Hide levels farther than* removes them; so does *Scale price chart only* in the price-scale menu.
- The dashboard clock follows the schedule, not the exchange calendar: it does not know about weekends and holidays.
  Like every script, it refreshes when the chart receives a tick.
- Session averages are computed from the bars loaded on the chart.

## Project status

Version 4.8.2 is the current release and the version published on TradingView. It compiles and runs with no errors and
no warnings, and it has been run on forex, crypto, futures and stock charts, on forex on every timeframe from 1 second
to weekly. The verification log in [docs/TESTING.md](docs/TESTING.md) lists what has been checked and what is still
open.

## Roadmap

- Standard-deviation projections of a chosen session range
- Session volume profile
- When the level list is full, drop broken levels before live ones
- Session VWAP, re-anchored at each session, day, week or month — built and run on live charts, part of
  versions 1.0 to 1.4: the tag [`v1.4.0`](https://github.com/DmytroPalahin/sessions-indicator/tree/v1.4.0) holds the code until a later release

Have an idea? [Open a feature request](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose).

## Links

| | |
| --- | --- |
| Indicator on TradingView | [Sessions, Killzones, Opening Range and Dashboard with Auto DST](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) |
| Author on TradingView | [dmitry_plhn](https://www.tradingview.com/u/dmitry_plhn/) |
| Tutorial on TradingView | [How to read a trading day by sessions: Asia, London, New York](https://www.tradingview.com/chart/EURUSD/FphEacgY-How-to-read-a-trading-day-by-sessions-Asia-London-New-York/) |
| Tutorial on TradingView | [Killzones and opening prices: one clean intraday chart](https://www.tradingview.com/chart/NAS100USD/hAzMYkwU-Killzones-and-opening-prices-one-clean-intraday-chart/) |
| Source code | [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) |
| Latest release | [DmytroPalahin/sessions-indicator/releases/latest](https://github.com/DmytroPalahin/sessions-indicator/releases/latest) |
| All releases | [Releases](https://github.com/DmytroPalahin/sessions-indicator/releases) · [Changelog](CHANGELOG.md) |
| Bugs and ideas | [Issues](https://github.com/DmytroPalahin/sessions-indicator/issues) |
| Security reports | [SECURITY.md](SECURITY.md) |

## Contributing and support

Bug reports, ideas and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md): every change, mine
included, goes through an issue and a pull request, and `make` runs the checks that CI runs, apart from the
pre-commit hooks. For help see [SUPPORT.md](SUPPORT.md). Please follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## License

[Mozilla Public License 2.0](LICENSE). You may use, modify and share the script; changes to its files stay open
under the same license.

## Disclaimer

This indicator is a charting tool. It is not financial advice and it does not predict the market. Trading involves
risk; you are responsible for your own decisions.
