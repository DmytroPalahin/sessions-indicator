# FAQ and troubleshooting

## Nothing is drawn

Check these in order.

1. **Timeframe.** Sessions are hidden above *① General → Hide sessions above, minutes*, 60 by default, so with the
   default settings a chart of 4 hours, 1 day or 1 week is empty. Switch to 1 hour or lower. Raising the limit shows them
   up to 4 hours, but above 1 hour the boxes follow the bars and not the hours: see
   [TIMEFRAMES.md](TIMEFRAMES.md#4-hours). To be reminded of it on the chart, tick *① Note when the timeframe hides
   everything*.
2. **History.** Boxes, lines and labels are drawn for the last *History, days* only. Scroll to recent bars or
   raise the value. A background covers the whole loaded history.
3. **The slot is off.** In *② Sessions* the checkbox of the row must be ticked, and *Session set* must be at `My rows`.
4. **The market does not trade then.** A US stock chart without extended hours has no bars during the working day
   of Tokyo, so there is no Asia session to draw, and London starts only at the opening bell of the stock market.

## Do I have to change the hours for my timezone or for daylight saving time?

> [!NOTE]
> **No, neither.** Each session is kept on the clock of its own city. It is drawn at the right moment on a chart set to any
> timezone, and it follows the clock changes of that city by itself. Leave the hours as they are.

[HOURS.md](HOURS.md) explains how that works, shows a chart in the week of a clock change and has a check that takes a
minute.

## Why does every session start at 08:00 in the settings?

Because the hours of a row are the local time of the city on that row: 08:00 in Tokyo, 08:00 in Frankfurt, 08:00
in London and 08:00 in New York are four different moments. The line under the rows says so — *Hours are local:
08:00 is 8 o'clock in the row's city*.

On your chart each of them falls where your own clock puts it. A chart set to Paris or Berlin time shows London
from 09:00 to 17:00, a chart set to New York time from 03:00 to 11:00 — the same eight hours, read on another
clock. The indicator can do that conversion for you: tick *⑩ Dashboard → Hours on my clock*, pick your timezone in
*① General → My timezone*, and a small table lists every session as your chart shows it. With Paris or Berlin:
Asia 00:00 – 08:00, Frankfurt 08:00 – 09:00, London 09:00 – 17:00 and New York 14:00 – 22:00.

## I picked my timezone and the hours in the settings did not change

They stay as they are on purpose. *My timezone* does not rewrite the session rows and, with the default settings,
does not move anything on the chart: a session row keeps the local time of its city, which is what keeps it in
the right place all year.
What changes is the hours table, when *⑩ Dashboard → Hours on my clock* is ticked. If you would rather type the
hours as you see them on your chart, see the next entry.

## I want to type the hours as I see them on my chart

Pick your timezone in *① General → My timezone*, then either untick *Hours are local* under the session rows —
every row is then read on your own clock and its city is ignored — or set the city of a single row to `My time`.
London becomes `0900-1700` for Paris or Berlin, Asia `0000-0800`, Frankfurt `0800-0900`, New York `1400-2200`.

The price is that such a row follows your clock changes and no longer the city's. That matters for a city that
changes its clocks on other dates than yours or not at all: Asia would be an hour off for half of the year.

## Why can't the indicator simply use the timezone of my chart?

TradingView does not give a script access to the timezone of the chart: it is a display setting that scripts
cannot read. That is why the hours in the settings cannot follow your chart by themselves, why every row names
its own city, and why *My timezone* has to be picked once by hand.

## What is *My timezone* for?

For three things: the hours table (the *Hours* column when the dashboard is on), every clock set to `My time`,
and every session row once *Hours are local* is unticked. With the default settings the last two are not in use:
sessions, killzones and opens are drawn in the right place whatever it is set to, so there is nothing to break by
leaving it alone. Its default, Paris, is only a starting value: pick your own, and press
**Defaults → Save as default** if you want TradingView to remember it.

## How do I see the session hours on my own clock?

Tick *⑩ Dashboard → Hours on my clock*. A small table appears in the corner chosen in *Position*; with the
dashboard on, the hours are a column of the dashboard instead.

## A session is shifted by an hour

- The city of the row is not the one you mean: `Frankfurt` and `London` are an hour apart.
- The row has the city `My time`, or *Hours are local* is unticked, and *My timezone* is not the timezone of
  your chart.
- The city changed its clocks and yours did not, or the other way round — see the next entry.

[HOURS.md](HOURS.md#when-a-session-can-still-be-off) has the full list and a way to check the hours on your chart.

## The sessions move on my chart for a few weeks in spring and autumn

Every session follows the clock of its own city. The United States, Europe and Australia change their clocks on
different dates, and Tokyo does not change them at all. So for a few weeks a year the distance between two sessions
on the chart is an hour shorter or longer than usual, and Asia moves by an hour against a European or American
chart twice a year. This is real: the markets do open at another time on your clock then.
[HOURS.md](HOURS.md#how-it-is-solved-here) shows those weeks in a picture and in a table.

## After an update my sessions are in the wrong place

Versions 3.0.0 and 4.0.0 changed how hours are written and the order of the settings. Three things to know:

- An indicator that is already on a chart keeps its version, so nothing moves until you
  [update it](#i-updated-the-script-but-the-chart-still-shows-the-old-version).
- Settings saved as your defaults for an older version are applied by position and no longer fit. Open the
  settings and press **Defaults → Reset settings**.
- Up to 2.1.1 the hours of every session were read in New York time. Now they are the local time of the city on
  the row. Either type them in the local time of that city, or set the city of the row to `New York` and keep
  the hours you had.

## The box does not start exactly at the session time

A session starts on the first bar that opens inside the window and ends when the last such bar closes. On a
1-hour chart a 09:30 start can only be shown from the 10:00 bar, and on a 45-minute chart a session can start or
end up to 45 minutes late. Its high, its low and its range are then those of the bars in the box, not of the hours
in the settings. Use a timeframe whose bars open at the start and at the end of the session: 30 minutes or lower
fits every default on a chart whose bars open on the hour and the half hour.
[TIMEFRAMES.md](TIMEFRAMES.md#timeframes-that-do-not-fit) shows the difference in numbers.

## The candles got squeezed after I switched on weekly or monthly levels

TradingView fits every line an indicator draws into the price scale. A monthly high far above price therefore
compresses the candles. Two ways out:

- *⑪ Style → Hide levels farther than, × ADR* — set it to `2` or `3` and distant levels of *⑥* and *⑦* are not
  drawn;
- right-click the price scale and tick **Scale price chart only** — the scale then ignores all indicators.

## The level labels are cut off at the right edge

By default a level label sits at the right end of its line — over it, or under it for a low — and that end is
one bar more than *① General → Level labels offset, bars* after the last bar: six bars with the default `5`. The
label is complete as long as the right margin of the chart is at least that wide; TradingView's default margin is
10 bars. If you made the margin narrower, drag the chart to the left or lower the offset.

With *⑪ Style → Level labels position* set to `After the line` the text follows the line instead. It then needs
room for the whole text after the line end, which the default margin does not give to longer labels such as
`London High`.

## Two level labels are printed over each other

Up to version 4.7.0 every level had a label of its own, so two levels at one price printed two labels in one place.
Later versions print one label with both names, `Asia High · PDH`, or move one of the two labels to the other side of
its line: [SETTINGS.md](SETTINGS.md#labels-that-meet).

It can still happen where many levels lie close together and there is no free side, or on a chart that is zoomed far in
or far out. Set *⑪ Style → Text size* to `Tiny`, or switch off the levels you do not use. Nothing is wrong with the
levels themselves.

## A session label is crossed by candles

The label sits above the high of its session. After a short session such as Frankfurt, which lasts one hour, price
often keeps moving through that spot and the next candles cross the text. A shorter label helps: choose `Name` or
`Range` in *③ Session display → Label*.

## Some old sessions are missing

Boxes, lines and labels are drawn for the last *History, days* only, 20 by default. Raise the value, or set `0`
for the whole loaded history.

TradingView keeps the newest 500 boxes, 500 lines and 500 labels of a script and deletes the oldest. With a long
history and many modules on, the oldest days lose some of their drawings: lower *History, days* or switch off
modules you do not use.

A background, the `Background` style of sessions and killzones, is a colour of the bars and has no such limit: it
covers the whole loaded history, whatever *History, days* says. How much history a chart loads depends on the
TradingView plan.

## The text of a label is a shade darker than its line

That is on purpose. A label takes the colour of its line or zone, and most default colours are chosen for dark
charts: on a white background yellow, orange, light green and grey text is hard to read. With *⑪ Style → Label
text adapts to the chart background* on, which is the default, such a colour is darkened on a light chart and
lightened on a dark one until the text reads well. Lines and zones keep the colour you chose. Switch the setting
off to print text in the exact colour.

A thin line in a pale colour can still be faint on a white chart. Pick a darker colour for it in the input next
to the line it belongs to.

## The dashboard says a session is open on Saturday

The status follows the clock and the session schedule. It does not know the exchange calendar, so weekends and
holidays are not excluded.

## The dashboard countdown does not move

A script runs when the chart receives a tick. On a closed market there are no ticks, so the table shows the last
computed values.

## The "Avg" column is empty

A cell shows `—` when there is nothing to average. The average needs at least one completed session on the
chart, and on timeframes above the session limit there are no sessions to average.

## The ranges and the averages change when I switch the timeframe

Two reasons, and [TIMEFRAMES.md](TIMEFRAMES.md) shows both with numbers.

- **The bars do not fit the session.** On 45 minutes, and above 1 hour when the limit is raised, a box follows the
  bars, so its range is the range of other hours. On 30 minutes and lower the ranges are the same on every
  timeframe.
- **The chart holds less history.** `Avg` is taken over the completed sessions in the bars of the chart. A
  1-minute or a second-based chart reaches fewer days back, so it averages fewer sessions.

## Can a session fill the whole height of the chart?

Yes. Set *③ Session display → Style* to `Background`: every session shades the chart from top to bottom, like a
classic session-highlight indicator. `Box + background` draws the range box on top of the band. *Background
transparency* sets how strong the shade is.

![Sessions as full-height background bands](images/sessions-background.png)

## Which markets and timeframes does it work on?

Any symbol. What is drawn depends on the timeframe of the chart:

- sessions, killzones, the opening range and the initial balance — intraday charts up to *① General → Hide
  sessions above, minutes*, 60 by default;
- previous day, week and month levels and the day, week and month opens — timeframes lower than the period itself;
- the midnight and the custom opens, day separators and weekday labels — every intraday timeframe.

[TIMEFRAMES.md](TIMEFRAMES.md) shows the timeframes from 1 minute to 4 hours with snapshots and says which of
them are exact.

A market that is closed during a session has no bars there, so that session is not drawn. A US stock chart
without extended hours has no Asia and no Frankfurt session, and its London session starts at the opening bell.

## Does it work on the free TradingView plan?

Yes. The sessions, the levels, the ranges, the dashboard and the statistics work there, and the indicator has no paid
part of its own. **Only the alerts need a paid plan.** The free plan is called *Basic*; these limits are from the
[plan table of TradingView](https://www.tradingview.com/pricing/) in December 2026:

| Limit of Basic | What it means here |
| ---------------- | -------------------- |
| 2 indicators per chart | This indicator takes one of the two places. |
| No technical alerts | *⑫ Alerts* cannot be used: for TradingView every alert on an indicator is a technical one. The 3 price alerts of the plan still work, set by hand at the price of a level. |
| 5,000 bars of history | Drawings, averages and statistics reach less far back, see the table below. |
| No Bar Replay by the minute | A replay covers daily bars and higher, and sessions are not drawn on those. |
| Intraday charts for some exchanges only | Sessions need an intraday chart. A symbol that offers daily bars only has none. |

This is how far 5,000 bars reach on `OANDA:EURUSD`:

| Timeframe | History | Days counted in *⑬ Statistics* |
| ----------- | --------- | -------------------------------- |
| 1 minute | 3 days | 2 |
| 5 minutes | 3 weeks | 16 |
| 15 minutes | 10 weeks | 51 |
| 30 minutes | 5 months | 103 |
| 1 hour | 9 months | 207 |

**TradingView says "You've reached the maximum number of indicators allowed per chart for your current plan".** The
upgrade it offers is not needed for this indicator:

- **You are not signed in.** Without an account TradingView runs no community script at all and shows this message
  even on an empty chart. Sign in, a free account is enough.
- **Both places are taken.** Remove an indicator you do not need from the chart and add this one again.

## What is the initial balance and how do I show it?

The initial balance, IB for short, is the range of the first hour of a session. Which hour that is depends on the
market: 09:30 to 10:30 in New York for US stocks and index futures, where the term comes from, and 09:00 to 10:00
in Frankfurt for the DAX and other European markets. Forex has no official session, so traders pick one of the
two, or the first hour of London.

Tick *⑧ Opening range and initial balance → Show initial balance*. Two rows are ready, `EU IB` for Frankfurt and
`NY IB` for New York; untick the one you do not need. Each first hour gets a box; when it closes, its high
(`NY IBH`), its low (`NY IBL`) and its middle are extended for the hours set in *IB extend, hours*, with extension
lines half a range and a whole range away on both sides. The label over the box gives the size of the first hour
and its share of the average of the last days.

![Two initial balances with their size labels, their lines and the labels of the lines](images/initial-balance.png)

A row is checkbox · name · window · city, like a session row. For another market type its own first hour and pick
its city, for example `0800-0900` and `London`. The name is free text and starts every label of the row. The
opening range next to them can stay on: all three are separate switches.

[INITIAL-BALANCE.md](INITIAL-BALANCE.md) has worked examples: the set-up for several markets, a day read line by
line, and the dashboard rows.

## Where is the close of the previous day?

Tick *⑥ Previous day / week / month → Previous day close*. The line is labelled `PDC`. On futures it shows the settlement
price of the exchange, which can differ from the last trade of the day.

## Which previous highs and lows has price already taken?

Set *⑥ Previous day / week / month → Broken levels* to `Stop, faded`. The line of a broken level ends at the bar that broke
it, so a line that still runs on is a level price has not reached. `Remove` leaves only those.
[SETTINGS.md](SETTINGS.md#levels-that-have-been-broken) has a picture.

## How often does London take the high or the low of Asia?

Tick *⑬ Statistics → Show statistics*. The table says in which session the high and the low of Asia were broken first and on
how many days they held; *High and low of* chooses another session. It counts the bars loaded on your chart, so it describes
the past of that symbol and does not predict the next day.
[SETTINGS.md](SETTINGS.md#-statistics) explains how it counts.

## Can the name of a session stand inside its box?

Yes: *③ Session display → Name inside the box*. The number next to it sets how pale the name is. *⑤ Killzones* has the same
switch. To remove the small caption over the box, set *Label* to `Hidden`, which is the default.

## Can I see only today's opening range?

Yes. Untick *⑧ Opening range and initial balance → Keep past ranges*. The chart then shows the latest opening range and
the latest initial balance of each row, and a range goes when its next window starts. The averages and the dashboard
stay the same.

## The opening range or the initial balance is not drawn

Check these in order.

1. **The switches.** An initial balance needs *Show initial balance* and the checkbox of its own row.
2. **Timeframe limit.** All of them hide above *① General → Hide sessions above, minutes*, 60 by default.
3. **History.** Only the last *History, days* are drawn. Where the bars do not fit the window, such as 09:30 – 10:00
   on a 1-hour chart, the range is read from 1-minute bars, and these reach back a limited number of days. A Bar
   Replay that adds whole bars has none for the replayed days:
   [TIMEFRAMES.md](TIMEFRAMES.md#ranges-on-bars-that-do-not-fit).
4. **Version.** Up to version 4.6.0 a range was drawn only on bars that fit its window, so 09:30 – 10:00 needed
   30 minutes or lower.
5. **The market does not trade then.** No bars in the window, no range.

## Does the indicator have alerts?

Yes, since 4.6.0: the start and the end of a session, the start of a killzone, a broken session high or low, a broken
previous day, week or month high or low, and the breakouts of the opening range and of the initial balance.
*⑫ Alerts* chooses the events, and one TradingView alert receives them all. [SETTINGS.md](SETTINGS.md#-alerts) shows
how to create it. TradingView offers alerts on indicators on its paid plans only:
[what works on the free plan](#does-it-work-on-the-free-tradingview-plan).

## I created an alert and nothing arrives

- **The condition is not the right one.** TradingView fills in `Session 1 high` and `Crossing`. Change `Crossing` to
  **Any alert() function call**; only that condition receives the events of *⑫ Alerts*.
- **The event is not ticked.** By default the start of a session, a broken session level and a broken previous day
  high or low are on, the other events are off.
- **You changed the settings after creating the alert.** An alert keeps the settings it was created with. Delete it
  and create it again.
- **The chart timeframe is too high.** Sessions, killzones and ranges are not followed above *① Hide sessions above,
  minutes*, 60 by default. The alert keeps the timeframe it was created on.
- **The slot is off.** Only sessions ticked in *②*, killzones ticked in *⑤* and initial balances ticked in *⑧* are
  reported. Their drawings may be hidden.

## Where can I read the high and low of a session as numbers?

On the chart, set *③ Session display → Label* to `Name + range` or `Range` for the size of the range, or switch
on *④ Extend session high / low until broken* with *⑪ Style → Price in level labels* for the two prices of a
finished session. The high and low of a session that is still running are in TradingView's *Data Window*, as
`Session 1 high`, `Session 1 low` and so on, numbered like the session rows.

## Where did the session VWAP go?

It is taken out of the indicator for now. It was part of versions 1.0 to 1.4: the tag
[`v1.4.0`](https://github.com/DmytroPalahin/sessions-indicator/tree/v1.4.0) of the repository holds the code, and it may return in a later release.

## Can I use a 24-hour session?

Yes. A window such as `1800-1800` restarts every day at its start time. The same logic keeps sessions correct on
charts with regular trading hours only, where the last bar of one day is followed directly by the first bar of the
next.

## Does it repaint?

Previous day, week and month values do not: they are read with a one-bar offset. The high and low of the session
that is *still running* move while the session makes new extremes — that is what a running range is. The breakout
markers of the opening range and of the initial balances, when they are switched on, appear only after a bar has
closed.

## I updated the script but the chart still shows the old version

An indicator that is already on a chart keeps its version until you update it. TradingView does not do that by itself,
and the author of a script cannot do it for you.

- **The publication.** Click the round purple icon, *Update available*, next to the name of the indicator at the top left
  of the chart, then **Update to latest version**. If the list of indicators there is folded, unfold it first with the
  small arrow; if there is no icon, reload the page. The browser remembers the newest version for up to an hour, so
  shortly after a release the icon can still be missing or lead to the version before. *Update on all charts* means all
  charts of the open layout: other layouts are updated one by one.
- **Your own saved script.** After saving a new version, press **Update on chart** in the editor (the button next
  to the script name).

The settings you changed stay as you set them, and a setting you never touched takes the default of the new version.
There is one exception, version 4.8.1: it gave *① Hide sessions above, minutes* another name, and TradingView drops the
value of a renamed setting. 4.8.2 has the old name back. If you had changed that limit, type your number again after an
update to 4.8.1 or from it; an update from 4.8.0 or older straight to 4.8.2 keeps it.

Removing the indicator and adding it again works too, but then all your settings start from the defaults. If the
indicator you just added from *Favorites* is still the old version, the Indicators dialog is the reason. It
keeps its Favorites list in the browser's cache, versions included. A favourite that is already in that list is not
asked for again, and each time the dialog opens the list is stored anew — so the old version stays for as long as
you open the dialog at least once a day. The list is dropped, and the current version loaded, in three cases:

- the dialog has not been opened in that browser for 24 hours;
- you sign out of TradingView;
- you clear the cached data of the TradingView site.

Each browser and the desktop app keep their own copy. Adding your own saved script from *My scripts* gives the
newest version at once.

*Settings → Defaults → Reset settings* brings back the defaults of the new version.

## Can I rename "Asia" to something else?

Yes. The name field in each row is free text, and the new name is used in labels and in the dashboard.

## I change a session row and nothing happens on the chart

*② Session set* is at `US index`. The ready set takes the place of the rows, so their checkboxes, names, hours, cities and
colours are not read. Choose `My rows` and the rows are back as you left them.

## How do I set the sessions for the Nasdaq or the S&P 500?

Choose *② Session set → US index*. It draws Asia, London, NY AM, Lunch and NY PM, each on the clock of its own city. The
hours are in [SETTINGS.md](SETTINGS.md#a-ready-set-for-us-indices).

## How do I show the overnight high and low?

Give one session row the hours `1800-0930` in New York and tick *④ Extend session high / low until broken*. A second row with
`0930-1600` does the same for the regular session. The settings and a picture are in
[SETTINGS.md](SETTINGS.md#overnight-and-regular-hours).

## Can I draw a vertical line at a chosen time?

Yes, with a killzone of one minute: `0930-0931` in the style `Background` marks the bar that opens at 09:30. The settings and a
picture are in [SETTINGS.md](SETTINGS.md#vertical-lines-at-chosen-hours).

## Pips look wrong on my symbol

`Pips` is defined for forex pairs: 0.0001, or 0.01 for JPY pairs. On other markets it falls back to the minimum tick.
Choose `Price`, `Ticks` or `Percent` in *③ Session display → Range unit* instead.

## Where do I get the indicator?

From its [page on TradingView](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/): press **Use on chart**. The publication is open-source, so TradingView
shows its code on the page; the same code is in this repository, in
[src/custom_sessions_indicator.pine](../src/custom_sessions_indicator.pine).

Until 2026-11-27 the indicator lived on another page, *Custom Sessions Indicator*. The description of that page
could not be corrected, so it stopped at version 4.3.1 and was hidden by the TradingView moderators at the author's
request: its link no longer opens. If your chart has the indicator from that page, add it again from the new one;
the settings are the same.

## Still stuck?

See [SUPPORT.md](../SUPPORT.md).
