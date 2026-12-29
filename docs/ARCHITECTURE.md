# Architecture

This document explains how the indicator is built and why. Read it before changing the code.

## The constraints we design around

Pine Script is not a general-purpose language, and four of its rules shape everything here.

1. **The script runs once per bar, left to right.** There is no main loop of our own. State that must survive from one
   bar to the next lives in `var` variables.
2. **An indicator is one file.** Pine has no local imports; only libraries published on TradingView can be imported.
   Structure therefore comes from regions, types and naming, not from folders.
3. **Drawings are limited.** A script keeps at most 500 lines, 500 labels and 500 boxes. When the limit is reached
   TradingView silently deletes the oldest ones.
4. **`plot` and `bgcolor` must be called in the global scope.** They cannot sit in a loop or a
   function, so the code that feeds them is written out once per slot.

## File layout

[src/custom_sessions_indicator.pine](../src/custom_sessions_indicator.pine) is divided into twelve regions. A region
only uses what the regions above it define.

| # | Region | Contains | Rule |
| --- | -------- | ---------- | ------ |
| 1 | Constants | compile-time values, group names, tooltips | no logic |
| 2 | Enums | every dropdown of the settings panel | a dropdown is always an enum; dropdowns with the same choices share one |
| 3 | Inputs | the settings panel | one block per module, prefixed `i_` |
| 4 | Environment | values derived once per bar from the chart and the inputs | read-only for everything below |
| 5 | Types | state containers | fields only |
| 6 | Helpers | conversion and formatting | pure functions, no drawing, no state |
| 7 | Engine | methods that advance state and draw | creates every drawing that belongs to a type |
| 8 | State | the long-lived objects | created once, with `var` |
| 9 | Pipeline | the per-bar orchestration | reads top to bottom; draws only what has no state, the day separators and the weekday labels |
| 10 | Plots | `bgcolor` and `plot` calls | global scope |
| 11 | Dashboard | the two tables | runs on the last bar only |
| 12 | Alerts | the message of the tick | runs on the realtime bar only; reads the events, decides none |

## The per-bar pipeline

```mermaid
flowchart TD
    A[Environment<br/>timezone, timeframe gates, higher-timeframe data] --> B[runZones: sessions]
    A --> C[runZones: killzones]
    B --> D[addLevel<br/>on every session end]
    D --> E[updateLevels<br/>retire broken levels]
    A --> F[Period.feed × 3<br/>day, week, month]
    A --> G[followOpen × 4<br/>midnight, three custom times]
    A --> H[runRange × 3<br/>opening range, two initial balances]
    F --> J{last bar?}
    G --> J
    J -- yes --> K[Period.redraw / Anchor.refresh<br/>redraw current levels]
    K --> P[placeLabels<br/>one place for the labels of all levels]
    E --> P
    H --> P
    B --> L[Plots]
    C --> L
    B --> M[Dashboard]
    F --> M
    H --> M
    B --> N[Alerts]
    C --> N
    E --> N
    F --> N
    H --> N
```

## Types

| Type | Role | Draws? |
| ------ | ------ | -------- |
| `Tracker` | State machine of one recurring time window: active / started / ended, open, high, low, the times of the extremes, the last completed window and a buffer of past ranges. | never |
| `ZoneView` | How a family of zones looks: style, transparencies, border, caption. One instance for sessions, one for killzones. | — |
| `Zone` | One slot of the settings panel: its configuration, the timezone its hours are written in, its `Tracker` and the drawings of the running window. | yes |
| `Tag` | The label of a level line: its name, its price, the side of the line it belongs to, and what it prints on this bar. | yes |
| `Level` | A session high or low waiting to be broken. | yes |
| `Marker` | A horizontal segment with a tag at its right end. | yes |
| `Period` | Day, week or month: previous high and low, open, running range, break flags; for the day also the previous close. Four `Marker`s. | through `Marker`; the frozen lines of past periods itself |
| `Anchor` | An opening price taken at a fixed time of day, with one `Marker`. | through `Marker`; the frozen lines of past days itself |
| `OpeningRange` | A range measured at the start of a session: its window and its look, a `Tracker`, the lines extended from it with their labels, and the breakout state. Three instances: the opening range and the two initial balances. | yes |

## Design decisions

### 1. State and drawing are separate

`Tracker` knows what a window is doing and never touches the chart. `Zone.draw`, `OpeningRange.run` and the others
read a tracker and draw. Sessions, killzones, the opening range and the initial balance therefore share one
implementation of "what is a time window", and a display bug cannot corrupt statistics.

### 1a. A window run has an identity

A tracker cannot rely on seeing a bar *outside* the window between two runs. On a regular-hours chart the 16:00 bar
is followed directly by the next day's 09:30 bar, and both are inside a 08:00–17:00 session. `windowKey` gives every
bar the calendar date on which its run started; when the key changes while the window is active, the tracker ends the
old run and starts the new one on the same bar. This also makes 24-hour windows work.

### 2. One engine for sessions and killzones

A killzone is a session with a different look. Both are `Zone` objects in an array; the only difference is the
`ZoneView` passed to `runZones`. Adding a slot is one input row, one `push` and its lines in the *Plots* region:
a `bgcolor` and, for a session, the two `plot` calls of its high and its low.

### 2a. One engine for the opening range and the initial balances

An initial balance is an opening range with an hour-long window and a look of its own. The opening range and the
two initial balances are three `OpeningRange` objects. No method of the type reads an input of one of them: the
window, the name, the colour, the projections and the switches are fields, filled once by `newRange`, so the three
differ only in the values they were built with. A third initial balance would be one row of inputs and one more
object in the family.

The size label of a range sits over the middle of its box — under it for the opening range — one fact per line.
That keeps it about as narrow as the box, and inside the box's own time no bar of the window can reach it. When the
label of a level needs that place, the size label moves away from the box ([11a](#11a-level-labels-are-placed-together)).

### 3. Live levels are redrawn, history is frozen

Lines that must be visible *now* — previous highs and lows, opening prices — are deleted and recreated on the last bar
(`Marker.place`). A freshly created object is always the newest, so the 500-object garbage collector can never remove it.
Everything historical is created once and left alone.

### 4. Higher-timeframe data without look-ahead

Previous day, week and month values come from `request.security` with `lookahead_on` and a one-bar offset
(`high[1]`, `low[1]`). This is the documented non-repainting pattern: a historical bar receives the value that was
already final when the bar opened. The open and the start time of the current period are known from its first bar, so
reading them is not a look-ahead either.

The same requests return the high and the low of the current period, `high` and `low` without an offset. In history these
are a look-ahead: they know the whole day on its first bar. Only `Period.redraw` reads them, and it runs on the last bar,
where the period has not gone further than the chart. They answer one question: was a level broken before the first bar the
chart has loaded? Everything after that bar comes from the bars of the chart.

The previous close, `close[1]`, follows the same pattern in a request of its own, made only when its line is on. On
futures that request goes to a symbol changed by `ticker.modify` with `settlement_as_close.on`, so the close is the
settlement whatever the chart uses. `Period.feed` takes it on every bar and not only on the first bar of a day, because
an exchange can publish a settlement after the next day has begun.

Tracking these values by hand was rejected: a 1-minute chart loads only a few weeks, so the previous month would be
wrong or missing.

Three things come from a lower timeframe, with no lookahead either: such a request returns the last of the bars
inside the chart bar.

- The midnight and the custom opens ask for 1-minute bars on a chart whose bars are longer. The expression of the
  request, `latestOpen`, runs on the requested bars and keeps the time and the open of the latest bar at that time
  of day; `Anchor.capture` takes a price that was found inside the current chart bar.
- The opening range and the initial balances ask for 1-minute bars on a chart whose bars do not fit their window.
  `windowState` follows the window on the requested bars and hands over its high, its low and whether it still runs:
  see [decision 6](#6-timeframe-gates-instead-of-wrong-drawings).
- The `Day` row of the dashboard asks for daily bars on a chart above 1 day, where a chart bar holds several days.

These requests sit in an `if`, so a chart that does not need them does not make them. A request that was never made on
the history of the chart cannot be made on a live bar. Whether bars of 45 minutes or of 2 hours and more fit a window
can change with the clocks, so on such charts `runRange` asks once on the first bar, whether the data is needed then
or not.

### 5. Every time names its clock

A session row, a row of the initial balance and the second and third custom open carry the city whose local time
their hours are written in; the killzones, the opening range, the midnight open with the first custom open and the
day separators each have a clock of their own, New York by default. A `Zone` stores its timezone, and everything
that asks "is this bar inside?" goes through it: `time()`, the identity of a run and the dashboard countdown. Named
IANA zones carry their own daylight saving rules, so the weeks in which New York, London and Sydney are out of step
need no date arithmetic in the script. [HOURS.md](HOURS.md) shows the result to users, with a chart of such a week.

There is no timezone for the whole indicator. A global field called "timezone" is read by users as "my
timezone", and it was set to the user's own city with every window moving as a result. A clock that sits next
to the hours it governs cannot be misread that way.

What users ask for is hours "as on my chart". A script cannot do that by itself: the timezone of the chart is a
display setting that Pine does not expose. Most public session indicators therefore write every window in one
timezone, UTC or New York, and leave the conversion to the user; a few give each session the timezone of its
city; one offers a "your timezone" mode for the times it prints. This script takes the second and the third:
the city per row keeps the hours true all year, and *① General → My timezone* is the one thing the user tells
the script, used for the hours table and for any clock set to `My time`.

That table is off by default: the default chart carries the sessions and nothing else, and a table in a corner is
something the user asks for with one checkbox. (For two releases it was on, so that picking a timezone had a
visible effect at once; a clean chart won.) The question "why does every row start at 08:00?" is answered where
it is asked: a checkbox under the rows whose title is the answer — *Hours are local: 08:00 is 8
o'clock in the row's city*. Its title is read by everyone who opens the dialog, which a group heading in small
capitals and a tooltip were not. Unticked, it reads every row in *My timezone*, for those who want to type the
hours as their chart shows them. It is declared last and joins its group at the end, so no saved setting moved.

Above the timeframe limit the default settings draw nothing, and an empty chart cannot be told from a broken script. In
4.8.0 a note in the corner said so by default. It was the one text nobody had asked for, on a chart that is meant to be
clean, so it is a switch now, off by default, and the limit explains itself where people look for the reason: its name
says that 60 is 1 hour, and its tooltip starts with the empty chart. The switch was kept because taking it out would move
every setting after it (see [New inputs go last](#12-new-inputs-go-last)). `EMPTY` is worked out from the inputs and the
timeframe before the first bar, not from what has been drawn, so it never flickers. That is why every module is named in
one of two lists there, those the limit hides and those it does not, and why a new module has to be added to one of them.
The note is a cell of the dashboard table, which is never needed at the same time.

A script cannot write into its own settings, so a list that fills the rows with other hours is not possible. *Session
set* therefore takes the place of the rows: on the first bar `sessions` is filled either from the inputs or from the
ready set, and nothing after that line knows which one it was. The names, hours and colours of a set are fixed in the
code; whoever wants to change one uses the rows. A set always has five sessions, because the plots of the *Data Window*
and the backgrounds are declared for five.

Up to 2.1.1 there was one timezone for all sessions, New York by default. It kept the engine one line shorter and
made the settings hard to read: "London 03:00 – 11:00" only makes sense to someone who knows that the numbers are
New York time, and no label fixed that. It also put every session defined in another city's hours an hour off
while the clock changes were out of step. "London 08:00 – 16:00, London" needs no explanation, and a script cannot
read the timezone of the chart, so the hours cannot simply be shown on the user's own clock.

### 6. Timeframe gates instead of wrong drawings

A session on a daily chart is meaningless, and a previous-week level on a weekly chart is the bar itself. Each module
checks the chart timeframe and stays silent when it cannot be right (`intradayOk`, `Period.visible`).

The numbers of the opening range and of the initial balances are read as exact levels, so `onGrid` asks whether the
bars of the chart can measure the window: it has to be a whole number of bars long, and a bar has to open a whole
number of bars after its start. Bars that fit are measured themselves, which needs no request and reaches as far back
as the chart. On bars that do not fit, such as 1-hour bars and a window from 09:30 to 10:00, `runRange` takes the high
and the low from the 1-minute bars (`windowState`). Up to 4.6.0 nothing was drawn there.

The tracker and the drawings are the same in both cases. What differs is the end: a window measured on its own bars is
over when the next bar opens, and a window that ends inside a bar is over in the middle of it. `OpeningRange.run` gets
the moment as `closed` and starts the lines and the search for a breakout on that same bar.

A Bar Replay that adds whole bars has no 1-minute bars: a request gets the whole chart bar as one bar of its last
minute. Its high and low are not those of the window, so `runRange` measures nothing on such a bar, and a window that
was running when the replay began is dropped (`abandon`).

Sessions and killzones have no such check. A bar belongs to a window when it opens inside it (`time()` with the
session string), so on bars that do not fit a window the box follows the bars. The first gate is what keeps this
off the chart: above one hour the bars of most symbols start somewhere else than the sessions do.

The midnight and the custom opens are prices, not windows, so the next bar is never good enough. The price is the
open of the chart bar that opens at that time or, on a chart with no such bar, the open of the first 1-minute bar
at or after that time inside the chart bar that holds it (`opensAt`). A later chart bar is not used: a market that
is closed at that time gets no line. All of them are followed on intraday charts only.
[TIMEFRAMES.md](TIMEFRAMES.md) shows the result on every timeframe.

### 7. Breaks and breakouts are defined once

- A **session level** or a **previous high / low** is broken by a trade-through: `high > level` or `low < level`.
- A **breakout** of the opening range or of an initial balance is a close outside the range on a confirmed bar,
  once per side.

Markers, line styles and alerts read the same flags.

### 8. Enums for every dropdown

Dropdowns are `enum` inputs, not strings. A typo in a comparison is a compile error instead of a silent bug.

### 9. Every function has its own name

Pine does not let an overloaded function read global variables (compile error `CE10182`), and a user method that
shares its name with a built-in method counts as an overload. Methods here read inputs and environment values
directly, so each one has a unique name: `Tracker.advance`, `Period.feed`, `Anchor.capture`, `OpeningRange.run`,
`Marker.place`. `tools/check.py` enforces this.

### 10. No wrapped lines

Pine reserves multiples of four spaces for blocks and requires other indentations for wrapped lines. To keep that rule
out of everyone's way the source does not wrap lines at all; long calls stay on one line.

### 11. Level labels grow into the chart

A script cannot read how wide the right margin of the chart is, so a label that follows its line cannot be fitted
to it: with TradingView's default margin the price scale cut `London High` after a few letters. By default the
label is therefore anchored at the end of the line and grows to the left — over the line, or under it for a low,
which is the side price is not on while the level is unbroken. `levelTagStyle` picks the label style; the old
placement stays available as `After the line`.

### 11a. Level labels are placed together

Session levels, previous periods, opening prices and ranges are drawn by different types, and each knows only its own
lines. Their labels meet all the same, so no type prints its own text. Each keeps a `Tag`, and on the last bar
`placeLabels` gets the tags of all of them and gives every one a side and a text:

1. the usual side, over a high and under a low;
2. a label that already has its place there prints both names when the two lines are close too: `Asia High · PDH`;
3. otherwise the other side of the line, by the same two rules;
4. with no room on either side the label stays where it belongs and overlaps.

Names are joined only when the *lines* are close, not when only the texts are. Two texts can meet between two lines that
are far apart, and a shared label at one of these lines would name a level that is not there.

The size label of a range comes last. `clearSize` tries four distances from the box and takes the one where the level
labels cover least of it. The distance is made of empty lines in the text, so it is exact at any zoom.

The tags are seated from the last line drawn to the first. Of two lines at one price the last one is seen, so its label
is the one that stays, in the colour the reader sees.

A script can read neither the zoom nor the height of the chart. The height of a text in price is therefore an estimate:
a share of the range of the last `VIEW_BARS` bars, one share for each text size. The shares were measured on a chart
785 pixels high. The lines that *Keep past periods* has left over these bars belong to that range as well, because
TradingView fits them into the price scale; `pastLines` holds the latest of them.

### 12. New inputs go last

TradingView stores the settings of an indicator by the position of each input. An input added in the middle
shifts every saved value after it into the wrong field. A new input is declared after the last one, also when
its group sits earlier in the file — `i_tagSpot` is the example. Such an input still joins the group and the
`inline` row it names, at the end of that row.

The name of an input is fixed as well. When an indicator on a chart is updated to a newer version, TradingView carries a
changed value over only if the input still has the same name; a renamed one goes back to its default. 4.8.1 renamed
*Hide sessions above, minutes* and lost its value that way. What a name does not say belongs in the tooltip.

A major version is the only place where inputs are reordered or renamed. 3.0.0 did it to put the city next to the hours of
each session row, 4.0.0 to give every module its own clock.

### 13. Text is adjusted for contrast, lines are not

A label is printed in the colour of its line or zone, so the eye links the two. The default colours suit dark
charts; on a white background most of them fell below a contrast of 3 : 1 as text. `inkOf` therefore moves a
text colour towards black on a light chart, or towards white on a dark one, in steps of a tenth until it reaches
`INK_CONTRAST` (4.5 : 1, the WCAG mark for normal text), and returns a colour that already reads well unchanged.
Every place that prints text in a user colour calls it: zone captions, level labels and the session names of
the dashboard. Lines, boxes and backgrounds use the colour as it is, because their hue is the information.

### 14. A settings row holds four controls

The settings dialog is 550 px wide. Checkbox, name, hours and city fill a row; a fifth control wraps to a second
line and breaks the table look of the group. So the five session colours share one row under the session rows, in
the same order, and the dropdown of a row shows a city name short enough for its 96 px box — `Frankfurt` fits,
`Europe/Berlin` would be cut to `Europe…`.

### 15. A module that shows and reports nothing does no work

The script runs on every loaded bar - 5 000 to 40 000 of them, depending on the plan - so a few checks per bar
add up. The Pine profiler showed that 4.3.0, with the settings it starts with, spent almost half of its 815 ms
on modules that were switched off: five killzone slots, the opening range, two opening prices and three periods
were advanced on each bar although nothing drew them. Now a zone slot that is off is skipped, the identity of a
window (see 1a) is read only on a bar of that window, a zone stretches only the drawings it has, and the periods,
opening prices and the opening range run only when a line, the dashboard or an alert needs them. The same chart takes
406 ms.

The price of this rule: the conditions in the pipeline list the consumers of each module. The alerts are one of
them: `i_alDay` keeps the previous day followed while its lines are off. A new consumer has to be added too, or it
will never get a value.

### 16. An alert does not depend on what is drawn

A ticked event is sent whether or not its lines are on the chart. The other way round, *Session high / low broken*
would do nothing until *④* is switched on as well, and a switch that silently needs another one looks like a broken
alert. So the engine follows more than it draws: a level gets no line but keeps its place in the list (`addLevel`),
so the alert watches the levels the chart would show; a killzone gets a hidden view; and a range runs with
`shown = false` (`runRange`).

The messages are built in one place, region 12, on the realtime bar only:

- **One `alert()` call per tick.** All events of a tick are joined into one message. TradingView stops an alert that
  fires more than 15 times in three minutes, and the open of London alone can bring a session, a killzone and two
  broken levels.
- **Every event once per bar.** On each tick Pine takes the script back to the last closed bar, so an event of the
  bar is found again and again. `told` is a `varip` array, which is not taken back, and holds what the bar has sent.
  `alert.freq_once_per_bar` cannot do this: it lets one message per bar through, so the second level broken inside a
  bar would be lost.
- **No waiting for the close.** A trade-through cannot be undone (decision 7), so a broken level is sent on the tick
  that breaks it. A breakout is a close by definition and comes with the last tick of the bar.

There are no `alertcondition()` entries. Their text is fixed at compile time and cannot name the session, and an
entry for an event that is switched off would be offered in the dialog and never fire.

### 17. Every input can be changed at any time

About ninety inputs belong to something that can be switched off, and Pine can grey them out with `active`. This was
built for 4.6.0 and taken out before the release. After *Defaults → Reset settings* TradingView no longer updates the
grey state in a script that reads `chart.bg_color` or `chart.fg_color`: the killzones are switched on, and their style
stays locked until the chart is reloaded. Labels that are readable on light and dark charts need the background
colour, so there is no way round it in Pine, and a setting that is locked is worse than one that does nothing.

To see whether TradingView has fixed it: put these lines on a chart, press *Reset settings*, tick *Show*. *Width* has
to wake up.

```pine
//@version=6
indicator("Reset test", overlay = true)
bool show  = input.bool(false, "Show")
int  width = input.int(5, "Width", active = show)
plot(show ? close + width * syminfo.mintick : close, color = color.new(chart.fg_color, 0))
```

The code with `active` on those inputs is in commit `b3cd59a`.

### 18. No input prints its value

TradingView prints the value of every number, text and dropdown after the name of the indicator, in the status line
and in the name of an alert. With 74 of them the list hid the name, so each has `display = display.none`;
`tools/check.py` refuses an input without it.

## Object budget

| Drawing | Per day, defaults | Per day, everything on |
| --------- | ------------------- | ------------------------ |
| Boxes | 4 | 12 |
| Labels | 0 | about 26 |
| Lines | 0 | about 35 |

The initial balances are drawn with this budget in mind: a finished day keeps its box, its high and its low, and the
midline, the extensions and the line labels exist for the latest day only.

The fill of a range is a `linefill` between its high and its low line. It needs no line of its own and no code to extend
or remove it: it follows its two lines, and when TradingView drops an old line, its fill is no longer drawn.

With everything enabled the 500-line limit covers roughly two weeks of history, which is why *History* defaults to
20 days and why live levels are redrawn. *History* does not apply to the backgrounds of sessions and killzones:
`bgcolor` colours bars and counts against no limit, so the backgrounds cover the whole loaded history.

## Realtime behaviour

On the realtime bar Pine re-runs the script on every tick and rolls `var` state back to the last confirmed bar first.
The design relies on that: a level broken intrabar is "re-broken" on each tick and stays broken at the close, because
a bar's high and low only ever widen.

## Parked: session VWAP

A VWAP that restarts at each session, day, week or month, with optional bands, was part of versions 1.0 to 1.4.
It is taken out for now; the tag [`v1.4.0`](https://github.com/DmytroPalahin/sessions-indicator/tree/v1.4.0) holds the code. It needs nothing from the engine but the list of
sessions that started on the bar, which `runZones` still returns, so bringing it back means one group of inputs,
one step in the pipeline and three plots.

## Scale and distant levels

TradingView includes script drawings in the automatic price scale. A level far from price would squeeze the candles,
so `tooFar` lets the user cap the distance (in average daily ranges): markers beyond it are not drawn and session
levels fold back to their first bar.

## Known limits

- Session averages and the running day range depend on the bars loaded on the chart.
- On a phone-width chart the dashboard with the *Hours* column is wider than the pane, and its first column
  is cut off. Without that column, and as the hours table alone, it fits.
- The dashboard status uses the wall clock; it does not know the exchange calendar.
- Two level labels can still overlap where many levels lie close together and neither side of a line is free, or on a
  chart zoomed far in or out: how much room a text needs is an estimate ([11a](#11a-level-labels-are-placed-together)).
- A level label ends at the end of its line, `i_offset` bars after the last bar. It is complete only when the
  right margin of the chart is at least that wide.
- Lines keep the colours of the inputs. A thin line in a pale default colour can be faint on a white chart.
- The level list is trimmed by age. With `Keep, faded` a broken level can push out an older level that is still
  live.
