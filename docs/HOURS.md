# Session hours and daylight saving time

> [!NOTE]
> **The sessions are already in the right place on your chart.** There are no hours to convert to your timezone, and
> nothing to change when the clocks go forward in spring or back in autumn.

Boxes that sit an hour off are one of the most common complaints about session indicators. This page shows where that
hour comes from, how the indicator avoids it, and how to check it on your own chart.

## Where the wrong hour comes from

Cities do not change their clocks together, and some never change them:

| City | Forward in 2027 | Back in 2027 |
| ------ | ----------------- | -------------- |
| New York | 14 March | 7 November |
| London, Frankfurt, Paris | 28 March | 31 October |
| Sydney | 3 October | 4 April |
| Tokyo | never | never |

From 14 to 28 March and from 31 October to 7 November, New York is four hours behind London instead of five. A session that is
written down on any other clock than its own is wrong in those weeks, or for half of the year:

- **All sessions on one clock.** London typed as 03:00 New York time is right for most of the year. On 17 March 2027 it
  starts at 07:00 in London, an hour before the city does.
- **A fixed offset such as UTC+1.** It is right in winter and an hour late or early all summer.
- **The hours of your own chart.** They follow the clock changes of your city and not those of the market.

## How it is solved here

Every row in *② Sessions* has its own hours and its own city: `0800-1600` `London`, `0800-1600` `New York`,
`0800-1600` `Tokyo`. For each bar of the chart the indicator asks one question per row: what time is it in that city
now, and is that inside the window? The rules of the clock changes come with the city, for past years as well as for
the coming ones, so the script has no dates to maintain and you have nothing to switch.

The timezone of your chart does not matter for this. It only changes the numbers you read on the time axis under the
box.

![Four trading days around the clock change in Europe: after it the New York box starts an hour earlier on the chart](images/clock-change.png)

*EURUSD on 15 minutes around Sunday 25 October 2026, when Europe set its clocks back; the chart is set to Paris time, ③ Label
is `Name` and the Frankfurt row is off. London starts at 09:00 on every day. New York changes its clocks a week later, so
its box starts at 14:00 on Friday the 23rd and at 13:00 on Monday the 26th. Asia moves from 01:00 to 00:00, because Tokyo
never changes its clocks.*

The same on five days of 2027, with no setting touched:

| Day | London, 08:00 there | New York, 08:00 there | Asia, 08:00 in Tokyo | What has changed |
| ----- | ------------------- | ----------------------- | ---------------------- | ------------------ |
| 10 March | 09:00 in Paris, 03:00 in New York | 14:00 in Paris | 00:00 in Paris | nothing yet |
| 17 March | 09:00 in Paris, **04:00** in New York | **13:00** in Paris | 00:00 in Paris | New York |
| 31 March | 09:00 in Paris, 03:00 in New York | 14:00 in Paris | **01:00** in Paris | Europe as well |
| 3 November | 09:00 in Paris, **04:00** in New York | **13:00** in Paris | 00:00 in Paris | Europe is back on winter time |
| 10 November | 09:00 in Paris, 03:00 in New York | 14:00 in Paris | 00:00 in Paris | New York as well |

So a box that moves by an hour in those weeks is not a mistake: the market does open at another time on your clock then.

## Which clock each part uses

| Part | Its hours are written in |
| ------ | -------------------------- |
| ② Sessions | the city of the row |
| ⑤ Killzones | one *Clock* for all rows, `New York` |
| ⑦ Midnight open and the first custom open | one clock for both, `New York` |
| ⑦ Custom open 2 and 3 | a city of their own each |
| ⑧ Opening range | its own *Clock*, `New York` |
| ⑧ Initial balance | the city of the row |
| ⑨ Day separators and weekday labels | their own clock, `New York` |
| ⑥ Previous day, week and month, ⑦ day, week and month open | the trading day of the exchange, not a clock |

Killzones are usually quoted in New York time, so that is where their clock stands. London KZ is therefore 02:00 – 05:00 in
New York and moves against London in the weeks above. If you want it to follow London, use a session row with the city
`London` for it.

## Check it on your chart

1. Open EURUSD on 15 minutes and set the timezone of the chart to London: the clock in the bottom right corner.
2. Look at the green box on a day in January and on a day in July. It starts at 08:00 on both. *① History, days* = `0`
   draws the older boxes.
3. Set the chart to New York and look at the orange box: 08:00 on both days.

## When a session can still be off

- *Hours are local* is unticked, or the city of the row is `My time`: the hours are then read on your own clock, as you
  asked, and follow the clock changes of your city.
- The row has another city than the one you mean: `Frankfurt` and `London` are an hour apart.
- The bars do not start where the session does: a session at 09:30 on 1 hour begins with the bar of 10:00. See
  [TIMEFRAMES.md](TIMEFRAMES.md).
- The market is closed at that time, so there are no bars to draw on.

To read the hours of every session on your own clock, tick *⑩ Dashboard → Hours on my clock*. For everything else, see the
[FAQ](FAQ.md).
