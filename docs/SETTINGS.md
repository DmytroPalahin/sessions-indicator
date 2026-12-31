# Settings reference

Every input of the indicator, in the order of the settings panel. Inputs without a visible title sit on the same row
as the titled input before them.

> **Tip.** Hover the ⓘ icon next to an input in TradingView to read the same explanation without leaving the chart.

With every input at its default the chart shows the four main sessions and nothing else:

![Default settings: Asia, Frankfurt, London and New York session boxes](images/sessions-default.png)

## ① General

| Input | Default | What it does |
| ------- | --------- | -------------- |
| History, days (0 = all) | `20` | Boxes, lines and labels older than this many days are skipped. `0` draws them on the whole loaded history, where TradingView keeps the newest 500 of each kind. The backgrounds of sessions and killzones are not limited: they always cover the whole loaded history. |
| Hide sessions above, minutes | `60` | Sessions, killzones, the opening range and the initial balance are hidden on chart timeframes above this value, from `1` to `1440`: with the default settings a chart of 4 hours, 1 day or 1 week is empty. `240` shows them on 4 hours; daily and higher charts never show them. Above 1 hour the bars of most charts do not start where sessions start, so a box can only follow the bars: [TIMEFRAMES.md](TIMEFRAMES.md) shows every timeframe. |
| Level labels offset, bars | `5` | How far to the right of the last bar the level lines end: one bar more than this number, so `5` ends them six bars after it and `0` one bar after it. Their labels sit at that end, so keep the right margin of the chart at least that wide. The lines of the opening range and of the initial balance end there too while they extend. |
| My timezone | `Paris, Berlin, Madrid` | The timezone your own chart shows — the clock in its bottom right corner. TradingView does not tell an indicator which one it is, so pick it here. It is used in three places: the hours table (*⑩ Dashboard → Hours on my clock*), which shows every session on your clock; every clock set to `My time`; and every session row once *② Sessions → Hours are local* is unticked. With the defaults nothing on the chart depends on it: sessions are drawn in the right place whatever is chosen here. |
| Note when the timeframe hides everything | off | When the limit above hides everything that is switched on, a small line on the chart says so: `Sessions are shown on 1 hour or lower`. It names the limit that is set and sits in the corner chosen in *⑩ Dashboard → Position*. As soon as the indicator draws anything on that timeframe, a level, an opening price, a separator or the dashboard, there is no note. |

*My timezone* offers `Honolulu`, `Los Angeles`, `Denver`, `Chicago`, `Mexico City`, `New York, Toronto`,
`Bogota, Lima`, `Sao Paulo, Buenos Aires`, `UTC`, `London, Lisbon`, `Paris, Berlin, Madrid`, `Lagos`,
`Athens, Kyiv`, `Johannesburg`, `Istanbul, Moscow, Riyadh`, `Dubai`, `Karachi`, `Mumbai`, `Dhaka`,
`Bangkok, Jakarta`, `Singapore, Hong Kong`, `Tokyo, Seoul`, `Sydney`, `Auckland` and `Exchange`, the timezone of
the symbol. Pick the entry whose clock is yours: it follows the daylight saving time of the cities it names.

## ② Sessions

Five rows. Each row is: checkbox · name · hours · city. Under them sit the colours of the five rows, in the same
order, one line that says how the hours are read, and a list that puts a ready set in place of the rows.

> [!NOTE]
> The hours of a row are the local time of the city in that row, daylight saving time included. Do not convert them to your
> own timezone and do not change them in spring or autumn: see [HOURS.md](HOURS.md).

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Hours are local: 08:00 is 8 o'clock in the row's city | on | On: the hours of every row are the local time of the city in that row. That is why every row can start at 08:00: it is 8 o'clock in Tokyo, in Frankfurt, in London and in New York, four different moments on your chart. London `0800-1600` follows London's daylight saving time. Off: every row is read in *① General → My timezone*, whatever its city says, so the hours are typed as you see them on your chart. |
| Session set | `My rows` | `My rows` draws the five rows. `US index` draws a [ready set for US indices](#a-ready-set-for-us-indices) in their place. |

The chart draws every session on its own clock, so nothing has to be converted. Tick *⑩ Dashboard → Hours on my
clock* to read the result in a small table.

| Slot | Name | Hours | City | On |
| ------ | ------ | ------- | ------ | ---- |
| 1 | Asia | `0800-1600` | `Tokyo` | yes |
| 2 | Frankfurt | `0800-0900` | `Frankfurt` | yes |
| 3 | London | `0800-1600` | `London` | yes |
| 4 | New York | `0800-1600` | `New York` | yes |
| 5 | Sydney | `0800-1600` | `Sydney` | no |

Asia, London, New York and Sydney are the 08:00 – 16:00 working day of their city. Frankfurt is the hour before
London opens. Default colours: Asia blue, Frankfurt purple, London green, New York orange, Sydney teal. Every slot
can be renamed and retimed, so the fifth one doubles as a spare.

Cities: `Sydney`, `Tokyo`, `Hong Kong`, `Singapore`, `Shanghai`, `Mumbai`, `Dubai`, `Frankfurt`, `London`,
`New York`, `Chicago`, `UTC`, `Exchange` and `My time`. `Exchange` follows the symbol. `My time` reads the hours of
the row in *① General → My timezone*: type them as you see them on your chart.

Hours may cross midnight and may be up to 24 hours long (`1800-1800` restarts every day at 18:00).

### A ready set for US indices

Traders of the Nasdaq, the S&P 500 and the Dow split the New York day into a morning, a lunch and an afternoon. *Session
set* → `US index` draws that day, with nothing to type:

| Name | Hours | City | Colour |
| ------ | ------- | ------ | -------- |
| Asia | 08:00 – 16:00 | Tokyo | blue |
| London | 08:00 – 13:30 | London | green |
| NY AM | 08:30 – 12:00 | New York | orange |
| Lunch | 12:00 – 13:00 | New York | grey |
| NY PM | 13:00 – 16:00 | New York | orange |

![Asia, London, NY AM, Lunch and NY PM on the Nasdaq](images/sessions-us-index.png)

*② Session set → US index, ③ Label → Name and Center; Nasdaq 100 on 15 minutes, 22 and 23 December 2026, the chart set to
Paris time.*

All five sessions are drawn. The checkboxes, names, hours, cities and colours of the rows and *Hours are local* are not
read while the set is on. They keep their values, so `My rows` brings your own sessions back. Everything built on the
sessions follows the set: the labels, the levels, the dashboard, the hours table and the alerts.

London ends at 13:30, which is 08:30 in New York for most of the year. In the weeks when only one of the two cities has
changed its clock, three in March and one in autumn, New York starts an hour earlier for London, and the last hour of
London lies over the first hour of NY AM.

To change one of these sessions, stay with `My rows` and type the hours and cities of the table into the rows.

## ③ Session display

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Style | `Box` | `Box` frames the session range. `Background` shades the whole height of the chart. `Box + background` does both. `Hidden` draws neither: the label, the open line and the midline still show when they are on, and the session stays active for the levels and the dashboard. |
| Box fill transparency | `95` | 0 is solid, 100 is invisible. |
| Background transparency | `92` | Same scale, for the `Background` styles. |
| Border transparency | `100` | Same scale, for the box border. The default draws no border; lower it to get one. |
| Border | `Solid`, `1` | Line style of the box border — `Solid`, `Dashed` or `Dotted` — and its width, 1 to 4. |
| Label | `Hidden`, `Left` | The caption above the session: `Name + range`, `Name`, `Range` or `Hidden`, and where it sits: `Left`, `Center` or `Right`. Off by default, so a fresh chart shows only the boxes. |
| Range unit | `Auto` | Unit of every range in labels and in the dashboard: `Price`, `Ticks`, `Pips` or `Percent`. `Auto` uses pips on forex and price elsewhere. Pips are printed as `24.0 p`, ticks as `240 t`, percent as `0.22%`. |
| Open line | off | A dotted line at the opening price of the session, in the colour of the session. |
| Midline (50%) | off | A dashed line at the middle of the session range, in the colour of the session. It moves while the range grows. |
| Name inside the box | off, `70` | The name in the middle of the zone, large and pale. The number is its transparency: 0 is solid, 100 is invisible. |

![Sessions as full-height background bands](images/sessions-background.png)

*③ Style = `Background`: every session shades the whole height of the chart. EURUSD on 15 minutes.*

![The names Asia, London and New York printed large and pale inside their boxes](images/name-inside-the-box.png)

*③ Name inside the box with its default transparency. EURUSD on 15 minutes.*

The name fits itself to the range of the session: it grows while the session runs, and a short session such as Frankfurt
has a small one. Zoom in and it becomes larger with the box. It works with every *Style*; with `Background` and `Hidden` it
stands where the box would be. *Label* is separate, so the caption with the range can stay over the box.

## ④ Session high / low levels

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Extend session high / low until broken | off | When a session ends, its high and low stay as lines. A high is broken by a higher high, a low by a lower low. |
| Broken levels | `Keep, faded` | `Keep, faded` stops the line at the breaking bar, makes it dotted and dims it, and takes its label away. `Remove` deletes the line. |
| Max levels on chart | `12` | The oldest level is removed when this number is exceeded. |

A level is drawn in the colour of its session, from the bar that made the high or the low, and carries the name
of the session: `London High`, `London Low`. Its look is set in *⑪ Style*.

![Session labels and session levels](images/sessions-labels-levels.png)

*③ Label = `Name + range` and ④ Extend session high / low until broken, EURUSD on 15 minutes. The dotted lines
are levels that price has already traded through.*

### Overnight and regular hours

On US index futures and stocks many traders watch two pairs of levels: the high and the low of the night, and those of the
regular session, 09:30 – 16:00 in New York. Two session rows and the switch above draw them:

| Input | Set it to |
| ------- | ----------- |
| *② Session set* | `My rows` |
| *②* Row 1 | name `Overnight`, `1800-0930`, `New York` |
| *②* Row 4 | name `Regular`, `0930-1600`, `New York` |
| *②* Rows 2, 3 and 5 | off |
| *③ Label* | `Name` |
| *④ Extend session high / low until broken* | on |

![The night and the regular session of the Nasdaq 100 as two boxes, with their lows extended to the right](images/overnight-regular.png)

*Nasdaq 100 on 15 minutes, 22 to 24 December 2026, the chart set to Paris time. The earlier highs were broken, so only the
lows still extend. The low of the regular session of 22 December and that of the night after it share one label.*

- **Timeframe.** 09:30 is on the half hour: use 30 minutes or lower.
- **Extended hours.** The night needs bars. A stock chart that shows regular hours only has none, so switch on extended hours
  in the settings of the chart. For the pre-market alone type `0400-0930`.
- **More of the same day.** *⑦ Custom open* at `9`, `30` in `New York` adds the opening price of the regular session, and
  `NY IB` in *⑧* its first hour.

## ⑤ Killzones

The windows are written in the local time of the *Clock* above them — `New York` by default, the clock killzones
are usually quoted in — and the chart draws them on its own clock.

| Input | Default | What it does |
|-------|---------|--------------|
| Show killzones | off | Master switch for all five rows. |
| Clock | `New York` | The city whose local time the windows below are written in. Same list as for a session row, `Exchange` and `My time` included. |

| Slot | Name | Window |
| ------ | ------ | -------- |
| 1 | Asia KZ | `2000-0000` |
| 2 | London KZ | `0200-0500` |
| 3 | NY AM KZ | `0700-1000` |
| 4 | NY Lunch | `1200-1300` |
| 5 | NY PM KZ | `1330-1600` |

Each row is: checkbox · name · window · colour. Default colours: Asia KZ blue, London KZ green, NY AM KZ orange,
NY Lunch grey, NY PM KZ red. A row is drawn when its own checkbox and *Show killzones* are both ticked.

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Style | `Background` | Same choices as for sessions. A killzone box has a thin dotted border. |
| Box fill transparency | `88` | Used by the `Box` styles. |
| Background transparency | `90` | Used by the `Background` styles. |
| Label | `Name`, `Left` | Caption content and position. Killzone captions sit below the zone, so they do not collide with session captions above it. |
| Name inside the box | off, `70` | The name in the middle of the killzone, as in *③*. The number is its transparency. |

### Vertical lines at chosen hours

A killzone of one minute is a vertical line: with the style `Background` it shades the one bar that opens at that minute, over
the whole height of the chart. Each of the five rows gives one line a day.

| Input | Set it to |
| ------- | ----------- |
| Show killzones | on |
| Clock | `New York` |
| Row 1 | name `London`, `0300-0301` |
| Row 2 | name `NY 08:30`, `0830-0831` |
| Row 3 | name `NY 09:30`, `0930-0931` |
| Row 4 | name `Close`, `1600-1601` |
| Row 5 | off |
| Style | `Background` |
| Background transparency | `60` |

![Four coloured vertical lines a day on the Nasdaq 100, at the open of London, at 08:30, 09:30 and 16:00 in New York](images/vertical-lines.png)

*Nasdaq 100 on 15 minutes, the chart set to Paris time: 09:30 in New York is 15:30 there. The default sessions stay on
behind the lines.*

- **A bar has to open at that minute.** 09:30 is there on 30 minutes and lower, but not on a 1-hour chart whose bars open on
  the hour. The same goes for hours in which the symbol does not trade. The line is as wide as the bar.
- **The names.** *Label* → `Hidden` leaves only the lines.
- **A line at midnight** needs no killzone: *⑨ Day separators* draws it.
- All rows share one clock. 03:00 in New York is 08:00 in London for most of the year, not in the weeks when only one of the
  two cities has changed its clock.

## ⑥ Previous day / week / month

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Previous day high / low | off | Lines labelled `PDH` and `PDL`. |
| Previous week high / low | off | Lines labelled `PWH` and `PWL`. |
| Previous month high / low | off | Lines labelled `PMH` and `PML`. |
| Keep past periods | off | Keeps the lines of earlier days, weeks and months. Also applies to *⑦ Opening prices*. |
| Previous day close | off | A line labelled `PDC`: the price at which the previous day closed. |
| Midline (50%) | off | A dashed line half-way between the previous high and low, labelled `PD 50%`, `PW 50%` or `PM 50%`. Drawn for every period whose high and low are on. |
| Broken levels | `Extend` | What happens to a high, a low or a midline once price has been there. `Extend` draws the line to the end all the same. `Stop, faded` ends it at the bar that broke it, dotted and pale, without its label. `Remove` takes it off the chart. |

Each row has its own colour next to the checkbox: grey for the day, yellow for the week, orange for the month, brown for
the close. A period is shown only on chart timeframes lower than the period itself. The lines kept by *Keep past
periods* are fainter than the current ones.

On futures the close is the **settlement**, the price the exchange fixes at the end of the day. It can be far from the
last trade: on 22 December 2026 the DAX future settled at 26,181 and traded at 26,293 at the end of the evening session.
`PDC` takes the settlement whatever the chart settings say. On every other symbol it is the close of the daily bar.

![Previous day high, low and close on the DAX future, with the lines of earlier days](images/previous-day-close.png)

*⑥ Previous day high / low, Previous day close and Keep past periods, ⑪ Price in level labels, DAX future on
15 minutes. On 22 December the evening ended above the settlement, so `PDC` lies under the price at which the next day
began.*

### Levels that have been broken

A high counts as broken when a bar trades above it, a low when a bar trades below it, and the middle when a bar trades at
it. With *Broken levels* set to `Stop, faded` a line that runs on is a level price has not been to yet, and a dotted end
shows when the others were taken:

![Previous day high, low and midline on EURUSD, the broken ones dotted and stopped at the bar that broke them](images/previous-day-broken.png)

*⑥ Previous day high / low with a blue colour, Keep past periods, Midline (50%), Broken levels = `Stop, faded`; EURUSD on
30 minutes. On 27 December only `PDH` still runs on: the low of the day before was broken in the morning, and its middle by
the first bar.*

- **Past periods follow the same rule** when *Keep past periods* is on: each line ends where its own day, week or month
  broke it.
- **A level broken before the first bar of the chart** has no bar to end at. A 1-minute chart can begin in the middle of the
  month; the line then ends at the left edge of the loaded bars.
- **`PDC` and the opening prices** always run to the end.
- The alerts do not depend on this setting.

## ⑦ Opening prices

| Input | Default | Label on the chart |
| ------- | --------- | -------------------- |
| Day open | off | `D Open` |
| Week open | off | `W Open` |
| Month open | off | `M Open` |
| Midnight open (00:00) | off | `00:00 Open` — the price at 00:00 on the clock below |
| Custom open (hour, minute) | off, `8`, `30` | `08:30 Open` — the price at this time on the clock below |
| Midnight and custom clock | `New York` | — the city whose local time those two opens use |
| Custom open 2 | off, `9`, `30`, `New York` | `09:30 New York Open` — the price at this time in the city of the row |
| Custom open 3 | off, `8`, `0`, `London` | `08:00 London Open` — the same for a third time |
| Colours of 2 and 3 | violet, blue | — the colours of those two rows, in the same order |

Day, week and month follow the trading calendar of the symbol. Midnight and the first custom time follow the clock
under them. *Custom open 2* and *3* are laid out like the session rows: checkbox · hour · minute · city, with the
colours under them. The time is the local time of that city and follows its daylight saving time, so the opens of
London and of New York can be on the chart together. Their labels name the city, because the same hour can be shown
for two of them.

Every price has a colour of its own. The day, week and month opens are shown on chart timeframes lower than their
period, like the levels of *⑥*; the midnight and the custom opens are shown on intraday charts only.

The midnight and the custom opens have the same price on every intraday timeframe. On a chart with a bar that
opens at that time it is the open of that bar. On a chart with no such bar, like 08:30 on a 1-hour chart whose
bars open on the hour, it is read from the 1-minute bars inside the bar that holds the time, and the line starts
at that bar. When the market does not trade at that time, there is no line.
[TIMEFRAMES.md](TIMEFRAMES.md#opening-prices-at-a-time-with-no-bar) has the details.

![Killzones, previous day high and low, day open and midnight open](images/killzones-levels.png)

*⑤ Show killzones, ⑥ Previous day high / low, ⑦ Day open and Midnight open, EURUSD on 5 minutes.*

![The opens of London and of New York with the day open and the previous close, whose lines share one label](images/opening-prices.png)

*⑦ Day open, Custom open 2 and Custom open 3 with their default times, ⑥ Previous day close, ⑪ Level labels position =
`After the line`, EURUSD on 15 minutes. The day opened one pip under the previous close, so the two lines share a label:
[Labels that meet](#labels-that-meet).*

## ⑧ Opening range and initial balance

Ranges measured at the start of a session: one opening range and two initial balances, each with its own switch.
All of them work the same way: a box while the window runs, then lines from its high, its low and its middle, and
projections above and below. They can be shown together — a 30-minute opening range inside the first-hour initial
balance of New York is a common pair.

### Opening range

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Show opening range | off | Master switch. |
| Window | `0930-1000` | The window in which the range is measured, written in the local time of the clock below. |
| Clock | `New York` | The city whose local time the window is written in. `Exchange` follows the symbol. |
| Colour | cyan | Colour of the box, the lines and the markers. |
| Extend for, hours | `6.0` | How long the lines keep extending after the window closes. |
| Midline | on | A dashed line at the middle of the range. |
| Projection 1 × | `1.0` | Lines at one range above the high and below the low. `0` turns them off. |
| Projection 2 × | `0.0` | A second pair of projections. |
| Breakout markers | off | A triangle on the first bar that closes outside the range, once per side: under the bar for a close above the range, over the bar for a close below it. A breakout is looked for while the lines extend, that is for *Extend for, hours* after the window closes. |
| Size label | off | Prints the size of the range under its box and, once the window has closed, its share of the average of the last ranges: `OR`, `12.0 p`, `85% of avg`, one under the other. |
| Opening range fill | off, `90` | Fills the area between the high and the low line after the window, in the colour of the range. The number is the transparency: `0` is solid, `100` is invisible. The row is at the end of the group. |

![Opening range with its line labels and two projections](images/opening-range.png)

*⑧ Show opening range with Projection 2 × = `2`, EURUSD on 5 minutes.*

### Initial balance

The initial balance is the range of the first hour of a session. It comes from the market profile, where the rest
of the day is read against that first hour: price that stays inside it, leaves it on one side or leaves it on
both. Which hour it is depends on the market, so there are two rows, and both can be on at once:

- `EU IB` — the first hour of Frankfurt, 09:00 to 10:00, which the DAX and other European markets are read against;
- `NY IB` — the first hour of New York, 09:30 to 10:30, the classic one for US stocks and index futures.

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Show initial balance | off | Master switch for both rows. |
| Row 1 | on · `EU IB` · `0900-1000` · `Frankfurt` | Checkbox · name · window · city. The window is written in the local time of that city and follows its daylight saving time. The name starts every label of the row. |
| Row 2 | on · `NY IB` · `0930-1030` · `New York` | The same for the second initial balance. For another market type its own first hour, for example `0800-0900` and `London`. |
| IB colours | violet, pink | Colours of the two rows, in the same order: box, lines, labels and markers. |
| IB extend, hours | `5.5`, `5.5` | How long the lines of each row keep extending after its window closes. With the defaults the lines of Frankfurt end when New York opens, and the lines of New York at its close at 16:00. |
| IB midline | on | A dashed line at the middle of each initial balance. |
| IB extensions × | `0.5`, `1.0`, `0.0` | Three pairs of lines above the high and below the low, as multiples of the size of the initial balance: `0.5` is half a range away, `1.0` a whole range. `0` turns a pair off. |
| IB size label | on | Prints the name and the size of an initial balance over its box and, once the window has closed, its share of the average of the last days: `NY IB`, `18.6 p`, `86% of avg`, one under the other. |
| IB breakout markers | off | A triangle on the first bar that closes outside an initial balance, once per side, while its lines extend. |
| IB fill | off, `90` | The same fill for both initial balances, each in its own colour. |
| Keep past ranges | on | Keeps the opening ranges and the initial balances of past days on the chart. Untick it to see only the latest one of each. |

![Two initial balances with their size labels, their lines and the labels of the lines](images/initial-balance.png)

*⑧ Show initial balance with every other input at its default, EURUSD on 5 minutes with the chart set to Paris
time: the first hour of Frankfurt is 09:00 – 10:00 there and the first hour of New York 15:30 – 16:30.*

Set-ups for the DAX, for US index futures, for London, Tokyo and crypto, and two days read line by line, are in
[INITIAL-BALANCE.md](INITIAL-BALANCE.md).

The size label tells a narrow first hour from a wide one. Many traders expect price to leave a narrow initial
balance more easily and to stay inside a wide one more often; it is a tendency, not a rule, and the indicator only
shows the number.

### What the ranges share

- **Lines.** The high and the low are solid lines, the midline is dashed and the projections or extensions are
  dotted.
- **Fill.** *Opening range fill* and *IB fill* colour the area between the high and the low for as long as the two
  lines extend, also on past days. Where two filled ranges overlap, their colours mix; a higher number makes the
  fill lighter.
- **Labels.** With *⑪ Style → Level labels* on, the lines of the latest range carry their names at the right end:
  `ORH`, `ORL`, `OR 50%`, `OR ×1` and `NY IBH`, `NY IBL`, `NY IB 50%`, `NY IB ×0.5`, `NY IB ×1`. *Price in level
  labels* adds the price. Lines at almost the same price share one label, `ORH · NY IBH`: the high of the first
  half hour is often the high of the first hour. The rule is the same for every level line of the indicator:
  [⑪ Style](#labels-that-meet).
- **Size label.** It sits over the middle of the box — under it for the opening range — with one fact per line, so
  it stays about as narrow as the box and the bars of the window cannot cross it.
- **Line end.** While the lines extend they end *① General → Level labels offset, bars* to the right of the last
  bar, like every other level line, and never later than their *Extend for* time.
- **Past days.** The opening range keeps all its lines. An initial balance keeps its box, its high and its low;
  the midline and the extensions stay for the latest day only, which keeps the chart readable and leaves room
  within TradingView's limit of 500 lines. Without *Keep past ranges* a range leaves the chart when its next window
  starts, so there is never more than one opening range and one of each initial balance. The dashboard, the
  averages and the alerts are the same with and without it.
- **Average.** The average behind `% of avg` and behind the dashboard is taken over the last
  *⑩ Dashboard → Average length* ranges, from the bars loaded on the chart. The share is printed from the second
  completed window on the chart.
- **Timeframes.** A range is drawn up to *① General → Hide sessions above, minutes*, and its levels are the same on
  every timeframe. Where the bars of the chart do not fit the window, such as 09:30 – 10:00 on 1 hour, the high and
  the low are read from the 1-minute bars, and the box covers the bars that hold the window:
  [TIMEFRAMES.md](TIMEFRAMES.md#ranges-on-bars-that-do-not-fit).

![The opening range and both initial balances during the New York morning](images/ranges-together.png)

*⑧ Show opening range and Show initial balance, EURUSD on 5 minutes at 11:35 in New York: the lines of the opening
range and of `NY IB` still extend past the last bar, and lines that meet share a label.*

## ⑨ Time tools

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Day separators | off | A dotted vertical line at the first bar of each calendar day on the clock below. Its colour is on the same row. |
| Weekday labels | off | `Mon`, `Tue`, … below that bar. |
| Day starts at midnight in | `New York` | The city at whose midnight a new day starts for the two tools above. |

Both tools are drawn on every intraday timeframe, also above the limit of *① General → Hide sessions above*.

## ⑩ Dashboard

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Show dashboard | off | Master switch. |
| Position | `Top right` | Corner or side of the chart: `Top left`, `Top center`, `Top right`, `Middle left`, `Middle right`, `Bottom left`, `Bottom center` or `Bottom right`. |
| Text size | `Small` | Size of the table text: `Tiny`, `Small`, `Normal` or `Large`. |
| Average length | `20` | Number of completed sessions and days behind the `Avg` column. A chart that holds fewer sessions averages those it has: see [TIMEFRAMES.md](TIMEFRAMES.md#history-on-small-timeframes). |
| Day range row | on | Adds the day range and its share of the average daily range. |
| Hours on my clock | off | Shows the hours of every session in *① General → My timezone*. With the dashboard off it is a small table of its own, in the corner chosen in *Position*: session · hours on your clock, with enabled killzones listed under the sessions. With the dashboard on it is the *Hours* column of the sessions and of the ranges; the dashboard has no rows for killzones. |

Columns: session name · hours on your own clock · status (`Open · 2h 05m left` or `Opens in 5h 03m`) · current or
latest range · average range. With *Hours on my clock* on, the first line names the timezone the hours are shown
in. The last row, `Day`, shows the range of the current day, its share of the average daily range (`62% of ADR`)
and that average. It shows the same day on every timeframe: a chart above 1 day reads it from the daily bars.

The opening range and each initial balance, when they are on, have a row under the sessions. Their status is
`Forming · 23m left` while the window runs; `Inside`, `Broken up`, `Broken down` or `Broken both ways` while their
lines extend; and `Opens in 17h 30m` after that. A range is broken by a bar that closes outside it.

The hours table of its own is shown on the timeframes where sessions are drawn. The dashboard stays on every
timeframe; above the session limit the *Range* and *Avg* cells of the sessions, of the opening range and of the
initial balance show `—`, while the status goes on with the clock.

![Dashboard, day separators and weekday labels](images/dashboard-time-tools.png)

*⑨ Day separators and Weekday labels, ⑩ Show dashboard and Hours on my clock, EURUSD on 15 minutes with the chart
set to Paris time, the default of ① My timezone.*

## ⑪ Style

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Text size | `Small` | Size of every label on the chart: `Tiny`, `Small`, `Normal` or `Large`. |
| Dashboard text follows the chart theme | on | Dark text on light charts, light text on dark charts. |
| Dashboard text colour | light grey | Used when the option above is off. |
| Level lines | `Solid`, `1` | Style — `Solid`, `Dashed` or `Dotted` — and width, 1 to 4, of session levels, previous highs and lows, and opening prices. |
| Level labels | on | Text at the right end of each level line, the lines of the opening range and of the initial balance included. |
| Price in level labels | off | Appends the price to the label. |
| Hide levels farther than, × ADR (0 = never) | `0.0` | The lines of *⑥* and *⑦* that are farther from the last price than this many average daily ranges are not drawn, and the session levels of *④* fold back to the bar where they formed. Use it when a distant weekly or monthly level squeezes the candles. The lines of *⑧* and the lines kept by *Keep past periods* are not filtered. The average daily range is taken over *⑩ Dashboard → Average length* days. |
| Level labels position | `At the line end` | `At the line end` prints the text over the right end of the line — under it for lows — inside the chart, where the price scale cannot cut it off. `After the line` prints it to the right of the line; that needs a right margin wide enough for the whole text. |
| Label text adapts to the chart background | on | A label takes the colour of its line or zone. When this is on, a colour that would be hard to read on the chart background is darkened on a light chart and lightened on a dark one until its contrast reaches 4.5 : 1 — for the text only: captions, level labels and the session names in the dashboard. Lines and zones keep their colour. Switch it off to print text in the exact colour. |

### Labels that meet

Two level lines are often close together: London made the high of the previous day, or an opening price lies next to
the low of a range. The labels then arrange themselves, on every bar:

- **Almost the same price: one label with all the names**, `Asia High · PDH`. It is printed in the colour of the line
  that lies on top. With *Price in level labels* on, names at one price are followed by that price once,
  `ORH · NY IBH  1.09552`, and names at different prices keep their own.
- **Close, but too far apart for one label: the other side of the line.** The label of a high moves under its line, or
  the label of a low over it, when its usual place is taken.
- **No room on either side:** the label stays in its usual place, and two labels can touch.
- **The size label of a range** makes way: it moves up to three lines farther from its box, to the place where the
  level labels cover least of it.

How close is close depends on the size of the text and on the height of the chart. A script cannot read the zoom, so it
takes the highest and the lowest price of the last 150 bars for the height of the chart. If you zoom far in or far out,
names can share a label a little early or labels can come closer to each other.

## ⑫ Alerts

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Session start | on | A session ticked in *②* has opened. |
| Session end | off | A session ticked in *②* has closed. Sent with the first bar after the session. |
| Killzone start | off | A killzone ticked in *⑤* has opened, also while *Show killzones* is off. |
| Session high / low broken | on | Price has traded through the high or the low of a finished session, also while *④* is off. A level is watched until it breaks or until *④ Max levels on chart* pushes it out. |
| Previous day high / low broken | on | Price has traded through the previous high or low for the first time in the running day, also while the line of *⑥* is hidden. |
| Previous week high / low broken | off | The same for the running week. |
| Previous month high / low broken | off | The same for the running month. The first time is looked for in the bars loaded on the chart: on a low timeframe the month, and sometimes the week, has begun before them. |
| Opening range breakout | off | A bar has closed outside the opening range, once per side, for as long as its lines extend. Uses the window and the clock of *⑧*, also while *Show opening range* is off. |
| Initial balance breakout | off | The same for each initial balance ticked in *⑧*, also while *Show initial balance* is off. |

> [!NOTE]
> Alerts on an indicator need a paid TradingView plan. The free plan has price alerts only:
> [what works on the free plan](FAQ.md#does-it-work-on-the-free-tradingview-plan).

These switches choose the events. TradingView sends them only after you create an alert on the chart:

1. Press **Alt + A** (**⌥ A** on a Mac), or the alarm clock in the top toolbar. If TradingView offers a text field,
   choose **Create manually**.
2. **Condition:** the indicator, listed as `Sessions`. TradingView then fills in `Session 1 high` and `Crossing`.
   Open the line that says `Crossing` and choose **Any alert() function call**.
3. **Notifications:** the app, a sound, an email. Then **Create**.

One alert receives every ticked event of that symbol and that timeframe. What to know about it:

- **It keeps the settings it was created with.** After a change in the settings, a new version of the indicator
  included, delete the alert and create it again.
- **It is sent at once.** A session is reported with its first price, a broken level on the tick that breaks it. The
  breakouts of *⑧* are the exception: they are defined by a close, so they come when the bar closes.
- **Events of the same moment are one message:** `EURUSD · Asia ended · London started`. A broken level is named
  with its price: `EURUSD · Asia High broken: 1.06942`.
- **It follows the chart timeframe.** A session starts with the first bar that opens inside it, and above
  *① Hide sessions above, minutes* there are no sessions, killzones and ranges to report.

## ⑬ Statistics

| Input | Default | What it does |
| ------- | --------- | -------------- |
| Show statistics | off | A small table that counts what happened to the high and the low of one session after it had ended. |
| High and low of | `Row 1` | The session that is followed, by its place in *②*: `Row 1` is Asia at the start. With *Session set* at `US index` it is the place in that set. |
| Position | `Bottom right` | Corner of the table. Choose another one than that of *⑩ Dashboard*: two tables in one corner cover each other. |

![A table that counts in which session the high and the low of Asia were broken first](images/statistics.png)

*⑬ Show statistics and ⑩ Show dashboard, EURUSD on 15 minutes.*

How to read the picture. The chart holds 214 days with an Asian session. On 43% of them the high of Asia was broken first
in London, on 8% in Frankfurt and on 14% in New York. On 35% it held until the next Asian session began. The right column
says the same about the low. On 39% of the days both were broken, on 2% neither.

How it counts:

- **A break is a trade beyond the level**, by a wick too: a bar with a higher high, or with a lower low.
- **From the end of the session to its next start.** What Friday leaves is followed until the session opens again on Monday.
- **Only the first break counts.** Each high and each low belongs to one line of the table, so a column adds up to 100%,
  give or take the rounding.
- **When two sessions are open, the break belongs to the one that started last.** From the start of New York to the end of
  London that is New York. `Between sessions` is a break while none was open.
- **The day that is still running is not in the numbers.** It is added when the session starts again.

What to keep in mind:

- **It is a count of the past, not a forecast**, and it says nothing about how far price went after the break.
- **The number of days matters.** The table counts the bars loaded on the chart, and TradingView loads more or fewer of them
  depending on your plan. A higher timeframe reaches farther back: the same symbol gave 214 days on 15 minutes and 1,032 on
  1 hour, with London at 43% and 45%. Ten days are too few to say anything.
- **The hours and the switches in *②* decide the result.** A session that is unticked is not in the table, and its breaks go to
  another open session or to `Between sessions`.
- **Up to *① Hide sessions above, minutes*.** Above that timeframe there are no sessions to count.

## Data Window and the Style tab

Two things live outside the settings groups above.

- **Data Window.** The indicator plots the running high and low of every session row: `Session 1 high`,
  `Session 1 low` … `Session 5 high`, `Session 5 low`, numbered like the rows of *② Sessions*, or
  like the sessions of the ready set while it is on. They draw nothing on the chart: open TradingView's *Data Window* and move the cursor over a bar to read them. A value is shown
  while the bar is inside the session and is empty outside it.
- **Style tab.** The full-height bands of the `Background` styles are listed on the *Style* tab of the settings as
  `Session 1 background` … `Session 5 background` and `Killzone 1 background` … `Killzone 5 background`. The
  colour of a band comes from its row and its strength from *Background transparency*; unticking an entry on that
  tab hides that one band.
