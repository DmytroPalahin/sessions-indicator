## What changes

<!-- One or two sentences. Link the issue: "Closes #12". -->

## Why

<!-- The problem this solves. For the indicator: in terms of what a trader sees on the chart. -->

## How it was tested

- [ ] `make check` passes
- [ ] `make test` passes, if `tools/`, `tests/` or `.github/` changed

If the indicator changed:

- [ ] The Pine Editor shows no errors and no warnings, and **Add to chart** compiles
- [ ] Rows of `docs/TESTING.md` I ran: <!-- for example 1, 5, 6, 17 -->
- Symbols and timeframes: <!-- for example FX:EURUSD 15m, BINANCE:BTCUSDT 1m -->

## Screenshots

<!-- Before and after, for anything visible on the chart. -->

## Checklist

- [ ] The commits are signed, and their subjects follow `CONTRIBUTING.md`: emoji, type, scope
- [ ] `CHANGELOG.md` is updated under **Unreleased**, if the indicator changed
- [ ] `docs/SETTINGS.md` is updated if an input was added or changed
- [ ] `README.ru.md` and `README.fr.md` are changed together with `README.md`
- [ ] New modules are off by default
- [ ] No value from the future is used (higher-timeframe data has a one-bar offset)
