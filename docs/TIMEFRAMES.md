# Timeframes

What the indicator draws depends on the timeframe of the chart. This page says which timeframes fit which module,
shows the timeframes used most, and says what happens on the ones that do not fit. Every input named here is
described in [SETTINGS.md](SETTINGS.md).

The short version: **30 minutes and lower show everything exactly. 1 hour shows the sessions exactly on forex,
crypto and futures. Above 1 hour the sessions are hidden**, and the levels of the day, the week and the month
stay. The levels of the opening range and of the initial balance are exact on every timeframe that shows them.

## What is drawn on which timeframe

| Module | Timeframes |
| -------- | ------------ |
| Sessions, killzones, session highs and lows that wait to be broken, the hours table | intraday, up to *① General → Hide sessions above, minutes*, `60` by default |
| Opening range, initial balance | the same, with exact levels also on bars that do not fit the window: see [below](#ranges-on-bars-that-do-not-fit) |
| Previous day high and low, day open | every timeframe lower than a day |
| Previous week high and low, week open | every timeframe lower than a week |
| Previous month high and low, month open | every timeframe lower than a month |
| Midnight open, custom opens, day separators, weekday labels | every intraday timeframe, also above the limit |
| Dashboard | every timeframe. Above the limit the *Range* and *Avg* of the sessions and of the ranges show `—`; the *Day* row stays and shows the same day on every timeframe |

## Bars that fit a window

The indicator works bar by bar. A session, a killzone or a range is a window of time, and a bar belongs to a window
when it **opens** inside it. So a drawing can only start and end where a bar starts.

- **The bars open on both edges of the window.** The drawing is exact: it starts and ends on the minute, and its
  high and low are those of the window. With the default hours this is every standard timeframe from 1 second to
  30 minutes.
- **They do not.** A session or a killzone is drawn on the bars that open inside it. It starts with the first of
  them, up to one bar late, and ends when the last of them closes, up to one bar late. Its high, its low and its
  range are those of these bars. A window in which no bar opens is not drawn.
- **The opening range and the initial balance do not follow the bars.** Their numbers are read as exact levels, so
  on bars that do not fit they are measured on the 1-minute bars: see
  [below](#ranges-on-bars-that-do-not-fit).

Where the bars open depends on the symbol: TradingView counts intraday bars from the start of the trading day of
the symbol.

| Market, example | Trading day starts | 1-hour bars open | 4-hour bars open |
| ----------------- | -------------------- | ------------------ | ------------------ |
| Forex, `OANDA:EURUSD` | 17:00 in New York | on the hour | 17:00, 21:00, 01:00, 05:00, 09:00, 13:00 in New York |
| Crypto, `BINANCE:BTCUSDT` | 00:00 UTC | on the hour | 00:00, 04:00, 08:00, 12:00, 16:00, 20:00 UTC |
| CME futures, `CME_MINI:ES1!` | 18:00 in New York | on the hour | 18:00, 22:00, 02:00, 06:00, 10:00, 14:00 in New York |
| US stocks, regular hours, `NASDAQ:AAPL` | 09:30 in New York | at half past | 09:30, 13:30 in New York |

A trading day that starts at a quarter past moves the smaller grids too. `NSE:NIFTY` opens at 09:15 in Kolkata,
so its 30-minute bars open at :15 and :45, and a window that starts on the hour needs 15 minutes or lower there.

The default sessions are 08:00 – 16:00 in Tokyo, London and New York. None of the four grids of 4-hour bars has a
bar at all three of these moments, and that is why sessions are hidden above 1 hour by default.

## The timeframes used most

The snapshots are `OANDA:EURUSD`, taken on 6 December 2026 with the chart set to Paris time. Every input is at its
default, except *③ Session display → Label*, set to `Name + range`, so that every box says its name and its range.
Friday 4 December is on all of them: on every timeframe that fits, London reads 70.3 pips and New York 60.2.

### 1 minute

![Sessions on a 1-minute chart: London ends and New York starts on the minute](images/timeframe-1m.png)

*EURUSD on 1 minute, scrolled back to Friday afternoon. New York starts at 14:00 and London ends at 17:00 on the
Paris clock.*

Everything is exact. One screen holds about four hours, so a session is usually wider than the screen: its label
sits at the left edge of its box. The second-based timeframes behave the same way.

### 5 minutes

![Sessions on a 5-minute chart: one trading day with the four session boxes](images/timeframe-5m.png)

*EURUSD on 5 minutes. Asia, Frankfurt, London and New York of Friday, then the first bars of the new week.*

Everything is exact. One screen holds a trading day. The pictures of the killzones, of the opening range and of
the initial balance in this documentation are taken on 5 minutes.

### 15 minutes

![Sessions on a 15-minute chart: two and a half days of session boxes](images/timeframe-15m.png)

*EURUSD on 15 minutes. Thursday and Friday, with the end of Wednesday on the left.*

Everything is exact. One screen holds two to three days, enough to compare one session with the same session of
the day before. The session pictures of this documentation are taken on 15 minutes.

### 1 hour

![Sessions on a 1-hour chart: four days of session boxes with the same ranges as on the lower timeframes](images/timeframe-1h.png)

*EURUSD on 1 hour, zoomed in. The ranges are the ones of the lower timeframes: 70.3 and 60.2 pips on Friday.*

The sessions are exact on forex, crypto and futures, where the hourly bars open on the hour. What starts at half
past does not fit:

| Window or time | On a 1-hour chart with bars on the hour |
| ---------------- | ----------------------------------------- |
| Killzone `NY PM KZ`, 13:30 – 16:00 | drawn from 14:00 |
| Opening range, 09:30 – 10:00 | exact levels, and the box is the bar of 09:00: see [below](#ranges-on-bars-that-do-not-fit) |
| Initial balance `NY IB`, 09:30 – 10:30 | exact levels, and the box covers the bars of 09:00 and 10:00 |
| Initial balance `EU IB`, 09:00 – 10:00 | drawn, exact |
| Custom open, 08:30 | exact, and the line starts at the bar of 08:00: see [below](#opening-prices-at-a-time-with-no-bar) |

On a US stock with regular hours it is the other way round. The hourly bars open at half past, so `NY IB` is one
of them, and a session written on the hour starts with the first bar of the day, at 09:30.

### 4 hours

![Sessions on a 4-hour chart with the limit raised: boxes of two bars that do not match the session hours](images/timeframe-4h.png)

*EURUSD on 4 hours, zoomed in, with ① General → Hide sessions above, minutes raised to 240. New York of Friday
reads 26.3 pips here and 60.2 on the timeframes that fit.*

With the default settings a 4-hour chart shows no sessions, only a line in the corner that names the limit: `Sessions
are shown on 1 hour or lower`. The picture shows why: the limit is raised, and every box follows the bars. Asia runs from 11:00 to 19:00 in Tokyo, London from 10:00 to 18:00, New York from 09:00 to
17:00, and Frankfurt has no bar of its own. The New York box of Friday starts after the move of 08:30, so its
range is less than half of the real one.

What a 4-hour chart does show well stays on by default: previous day, week and month levels, the day, week and
month opens, day separators, weekday labels and the dashboard.

## Timeframes that do not fit

45 minutes is below the limit, so sessions are drawn there, and 2, 3 and 4 hours can be switched on by raising the
limit. This is what the four default sessions looked like on `OANDA:EURUSD` on Friday 4 December 2026. Each cell
gives the hours of the box, on the clock of the city of the session, and the range in its label.

| Timeframe | Asia | Frankfurt | London | New York |
| ----------- | ------ | ----------- | -------- | ---------- |
| 1 second to 30 minutes, 1 hour | 08:00 – 16:00, 15.2 p | 08:00 – 09:00, 10.9 p | 08:00 – 16:00, 70.3 p | 08:00 – 16:00, 60.2 p |
| 45 minutes | 08:30 – 16:00, 13.6 p | 08:00 – 09:30, 18.3 p | 08:30 – 16:00, 70.3 p | 08:00 – 16:15, 60.2 p |
| 2 hours | 09:00 – 17:00, 19.3 p | not drawn | 08:00 – 16:00, 70.3 p | 09:00 – 17:00, 26.3 p |
| 3 hours | 10:00 – 16:00, 13.6 p | 08:00 – 11:00, 18.4 p | 10:00 – 16:00, 70.3 p | 08:00 – 17:00, 60.2 p |
| 4 hours | 11:00 – 19:00, 19.4 p | not drawn | 10:00 – 18:00, 70.3 p | 09:00 – 17:00, 26.3 p |

London keeps its 70.3 pips in every row only because the high and the low of that day both fell inside every one
of these boxes. A box that follows the bars can be right by chance. It is not right by design.

Three more things to know:

- **The dashboard reads the same bars.** Its *Range* and *Avg* columns, and the highs and lows that wait to be
  broken, come from the boxes as they are drawn.
- **Another symbol, another grid.** On `CME_MINI:ES1!` the 4-hour bars open at 18:00 in New York, which is 08:00
  in Tokyo in winter: Asia fits there, and London and New York do not.
- **The grid moves with the clocks.** The distance between two cities changes when one of them changes its
  clocks, so a session can fit a 2-hour chart in one week and not in the next.

## Ranges on bars that do not fit

The high and the low of an opening range or of an initial balance are levels to trade against, so they never follow
the bars. On bars that fit the window the range is measured on them. On bars that do not, it is read from the
1-minute bars inside the window, and the levels are the ones a 1-minute chart shows.

On `OANDA:EURUSD` on Friday 4 December 2026, on the New York clock:

| Timeframe | Opening range, 09:30 – 10:00 | Its box | `NY IB`, 09:30 – 10:30 | Its box |
| ----------- | ------------------------------ | --------- | ------------------------ | --------- |
| 30 minutes | 1.08206 – 1.08370, 16.4 p | 09:30 – 10:00 | 1.08206 – 1.08390, 18.4 p | 09:30 – 10:30 |
| 45 minutes | the same | 09:30 – 10:15 | the same | 09:30 – 11:00 |
| 1 hour | the same | 09:00 – 10:00 | the same | 09:00 – 11:00 |
| 4 hours, with the limit raised | the same | 09:00 – 13:00 | the same | 09:00 – 13:00 |

Five things to know:

- **The box covers the bars that hold the window.** A drawing can only start and end where a bar starts. On 1 hour
  the box of 09:30 – 10:00 is the bar of 09:00, and its high and low can lie inside that bar: the first half of it
  does not belong to the range.
- **The lines start at the end of the box**, and they end *Extend for, hours* after the window itself.
- **The range is finished when the window is.** When a window ends inside a bar, the lines, the final size and the
  state in the dashboard are there at once, and the close of that bar can already be a breakout.
- **Past ranges reach as far back as the 1-minute bars**: about 70 trading days on `OANDA:EURUSD` in the check of
  December 2026, and the number depends on your plan. The averages are taken over the ranges that exist.
- **Bar Replay follows its own updates.** A replay that adds whole bars has no 1-minute bars for them, so a replayed
  day has no range there. Set the replay to update every minute, or use bars that fit the window. Steps between a
  minute and a bar are not reliable: a step that crosses the start or the end of the window counts as a whole or not
  at all.

One case stays empty: a window whose pause is shorter than a bar, such as 23 hours and 30 minutes on a 1-hour chart.
A bar would hold the end of one window and the start of the next. Up to version 4.6.0 no range was drawn on bars that
do not fit.

## Opening prices at a time with no bar

*⑦ Opening prices → Midnight open* and the three rows *Custom open* are prices at a time of day, so they do not
follow the bars of the chart the way a session does. On a chart with a bar that opens at that time, the line is at
the open of that bar. On a chart with no such bar, the price is read from the 1-minute bars inside the chart bar
that holds the time, and the line starts at that chart bar.

On `OANDA:EURUSD` on Friday 4 December 2026, with both on the New York clock, every timeframe from 1 second to
4 hours shows `00:00 Open` at 1.08134 and `08:30 Open` at 1.08051. The price jumped in the minutes after 08:30
that day:

| Timeframe | `08:30 Open` | Its line starts at the bar of | Up to version 4.5.0 |
| ----------- | -------------- | ------------------------------- | --------------------- |
| 1 second to 30 minutes | 1.08051 | 08:30 | 1.08051 |
| 1 hour | 1.08051 | 08:00, which holds 08:30 | 1.08354, the open of the 09:00 bar |
| 4 hours | 1.08051 | 05:00, which holds 08:30 | 1.08354, the open of the 09:00 bar |

Three things to know:

- **A market that is closed at that time has no line.** A chart with regular trading hours only has no bar at
  midnight, so the midnight open is not drawn there, and a custom open at 09:00 is not drawn on a US stock that
  opens at 09:30. A price of a later bar is never taken.
- **Past lines reach as far back as the 1-minute bars.** With *⑥ Keep past periods* on, a line whose price comes
  from 1-minute bars exists for the days TradingView hands these bars to an indicator: about 70 trading days on
  `OANDA:EURUSD` in the check of December 2026, and the number depends on your plan. A chart with a bar at that
  time is not limited that way.
- **Bar Replay follows its own updates.** A replay that adds whole bars has no 1-minute bars for them, so on a
  chart with no bar at that time the price of a replayed day is the open of the bar that holds the time. With the
  replay set to update every minute the price is exact.

These opens are shown on intraday charts only: a bar of a day or more has no time of day.

## History on small timeframes

The *Avg* column of the dashboard and the share of the average in the size labels are averages of the completed
sessions found in the bars of the chart. How far back those bars reach depends on the timeframe and on your
TradingView plan.

- With fewer sessions than *⑩ Dashboard → Average length*, the average is taken over the sessions that exist.
- In the check of December 2026 a 30-second chart held eight trading days, a 5-second chart two and a 1-second
  chart one: there `Avg` was the range of the last session.
- On 1 minute the averages already differed a little from those of 5 minutes: 24.2 against 23.9 pips for Asia.

When an average matters, compare it with the same number on a higher timeframe. If the two agree, the chart holds
enough history.

## Which timeframe to choose

| You want | Use |
| ---------- | ----- |
| Sessions and killzones, all exact | 30 minutes or lower |
| The levels of the opening range and of the initial balance | any timeframe up to *① General → Hide sessions above, minutes*; 30 minutes or lower for a box that starts and ends on the minute |
| Sessions on a higher timeframe | 1 hour, when the hours of the sessions are on the hour and the hourly bars of the symbol open on the hour |
| A session or a killzone that starts at half past, such as 09:30 | 30 minutes or lower; on US stocks with regular hours 1 hour fits too, for a window that is a whole hour long |
| Averages over the full *Average length* | a timeframe whose bars reach that many days back: see [above](#history-on-small-timeframes) |
| Levels only: previous day, week and month, the opens | any timeframe lower than the period |
| Sessions on 2 to 4 hours all the same | raise *① General → Hide sessions above, minutes* to `240` and read the boxes as approximate |

## How this was checked

Version 4.5.0, 6 December 2026. `OANDA:EURUSD` with every module on, on 1, 5 and 30 seconds, on 1, 2, 3, 5, 10,
15, 30 and 45 minutes and on 1, 2, 3 and 4 hours. On each timeframe the boxes, the lines, the labels and the
dashboard of the indicator were read from the chart and compared with the 1-minute bars of the same days: the
start, the end, the high and the low of every session, killzone and range, and the price of every level. The same
was done on 30 and 45 minutes and on 1, 2 and 4 hours for `BINANCE:BTCUSDT`, `CME_MINI:ES1!` and `NASDAQ:AAPL`,
without the comparison of prices, and on the daily and the weekly chart of `OANDA:EURUSD` for what stays there. No
timeframe gave a script error. The entry is in the verification log of [TESTING.md](TESTING.md#verification-log).

The two opening prices at a time of day and the `Day` row of the dashboard were changed after that check. They
were checked again on 7 December 2026 on the same symbols, against the 15-minute chart of each: the entry of that
day in the same log.

The ranges on bars that do not fit came after both. They were checked on 26 December 2026 against the 1-minute bars,
from 5 minutes to 4 hours and on five symbols, live and in a Bar Replay: the entry of that day.
