# Security policy

## Scope

This repository contains a TradingView indicator and a small check script. The indicator runs inside TradingView's
sandbox: it cannot read files, reach the network, place orders or see your account. It handles no credentials.

Things that still count as security problems here:

- code in this repository that could run something unexpected on a contributor's machine or in CI;
- a workflow change that could leak repository secrets;
- an indicator behaviour that misleads on purpose, such as using future data to look better than it is.

## Supported versions

Only the latest release receives fixes.

## Reporting

Please do not open a public issue for a security problem. Use
[private vulnerability reporting](https://github.com/DmytroPalahin/sessions-indicator/security/advisories/new)
instead. You can expect a first answer within a week.

## How the repository is protected

- `main` only changes through a pull request whose commits are signed, and its checks have to pass first: only
  the owner can merge before they do, for an emergency. Release tags can be neither moved nor deleted.
- The workflow runs with a read-only token, and every action it calls is pinned to a commit. Only the job that
  publishes a release can write, and it calls no third-party action.
- GitHub scans the repository for secrets and refuses a push that carries one. The repository stores none.
- Dependabot proposes updates of the actions, the Python tools and the git hooks, and security updates at once.

[CONTRIBUTING.md](CONTRIBUTING.md#branch-and-tag-rules) describes each rule and setting, with the command that
reads it.

## A note on copies

The only official sources of this indicator are this repository and the
[TradingView publication](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) by `dmitry_plhn`.
Be careful with copies from elsewhere, and never give your TradingView password or broker access to anyone offering
a "premium" version.
