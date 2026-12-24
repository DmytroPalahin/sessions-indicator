# Contributing

Thank you for helping. This guide tells you how to report a problem, propose an idea and send a change.

Its first sections are for everyone who wants to change the indicator. From
[Python tools and uv](#python-tools-and-uv) on, it is the manual of the repository: how its checks, its rules and
its releases work. It doubles as my own checklist.

**Contents:** [Ways to contribute](#ways-to-contribute) · [Local development](#local-development) ·
[Code style](#code-style) · [Screenshots](#screenshots) · [Commits](#commits) · [Pull requests](#pull-requests) ·
[Python tools and uv](#python-tools-and-uv) · [Pre-commit hooks](#pre-commit-hooks) ·
[Editor settings](#editor-settings) · [Automation](#automation) · [Branch and tag rules](#branch-and-tag-rules) ·
[Security settings](#security-settings) · [Dependencies](#dependencies) ·
[Changelog and releases](#changelog-and-releases) · [Troubleshooting](#troubleshooting) · [License](#license)

## Ways to contribute

| You want to | Do this |
| ------------- | --------- |
| Report a bug | [Open a bug report](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose). Include the symbol, the timeframe and a screenshot. |
| Propose a feature | [Open a feature request](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose). Describe the trading need first, the solution second. |
| Fix or build something | Open an issue first, so the idea is discussed before the work, then send a pull request that closes it. |
| Change the documentation, the tools or CI | [Open a repository task](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose), then send a pull request that closes it. |
| Improve the docs | A typo or a broken link: a pull request is enough. Anything larger: an issue first. |

## Local development

### Prerequisites

- A TradingView account: the free plan is enough. The Pine Editor of TradingView is the only compiler of Pine
  Script.
- [uv](https://docs.astral.sh/uv/) for the Python tools (`brew install uv`). The first `uv run` creates the
  environment in `.venv`, with the Python version of `.python-version` (uv downloads it if it is missing) and the
  package versions of `uv.lock`: there is nothing to install by hand.
- GNU Make for the `make` shortcuts (preinstalled on macOS and on most Linux systems). Each shortcut stands for
  one or a few `uv` commands, listed under [Python tools and uv](#python-tools-and-uv): the repository works
  without make.
- For a pull request: git with a [signing key](#signed-commits). The [GitHub CLI](https://cli.github.com/) (`gh`)
  is optional: the website does the same.

### First run, step by step

Every command, in the order to run it, with what a successful run prints. All of them run from the repository
root.

#### Once

| Step | Command | What it does | What to expect |
| :---: | --- | --- | --- |
| 1 | `git clone https://github.com/DmytroPalahin/sessions-indicator.git`, then `cd sessions-indicator` | copies the repository | the folder `sessions-indicator` |
| 2 | `make help` | lists every command | the list; nothing runs |
| 3 | `uv sync` | creates `.venv`: Python and the packages of `uv.lock`. Optional: the first `make` does the same | `Resolved … packages`, then the packages it installs |
| 4 | `make hooks` | installs the git hooks: before each commit, git checks the files of the commit (see [Pre-commit hooks](#pre-commit-hooks)) | `pre-commit installed at .git/hooks/pre-commit`, then one `Passed` line per hook |

Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) before the first change. It is short and it explains why the code
looks the way it does.

#### After every change of the indicator

| Step | Command | What it does | What to expect |
| :---: | --- | --- | --- |
| 5 | edit [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) | the indicator is this one file | — |
| 6 | `make check` | the static checks of the Pine source and of the documentation | one `ok` line per check, then `All 13 checks passed` |
| 7 | paste the file into the Pine Editor of TradingView, then **Add to chart** | the compiler of TradingView reads it | no errors and no warnings |
| 8 | the relevant rows of [docs/TESTING.md](docs/TESTING.md) | the behaviour on real charts | every row as its *Expected* column says |
| 9 | a branch, `git commit`, `git push`, a pull request ([the six steps](#branch-and-tag-rules)) | publishes the change: the hooks of step 4 check the files of the commit, CI repeats steps 6 and 10 on the pull request | one `Passed` or `Skipped` line per hook, then a green **CI** check on the pull request |

#### After a change of the Python tools (`tools/`, `tests/`)

| Step | Command | What it does | What to expect |
| :---: | --- | --- | --- |
| 10 | `make test` | lint, formatting, types and unit tests; nothing is modified | `All checks passed!` (Ruff), `5 files already formatted`, `All checks passed!` (ty), `80 passed` |
| 11 | `uv run ruff check --fix tools tests` | only if step 10 reports a lint problem: fixes what can be fixed safely | `Found 1 error (1 fixed, 0 remaining).`; what it cannot fix stays listed, to correct by hand |
| 12 | `uv run ruff format tools tests` | only if step 10 reports a file to reformat | `1 file reformatted, 4 files left unchanged` |
| 13 | `make` | once more before the commit: steps 6 and 10 in one command | as in steps 6 and 10 |

#### When needed

| Command | What it does | What to expect |
| --- | --- | --- |
| `make cover` | the unit tests, with the coverage of `tools/` | `80 passed`, and a table with the `Cover` percentage and the `Missing` lines |
| `make clean` | deletes the caches and reports of the tools; `.venv` stays | the two commands it runs |

A check that fails names the file and the line to look at; a missing tool gives a line that starts with `error:`.
[Troubleshooting](#troubleshooting) gives the fix for each message.

## Code style

The file follows the [Pine Script style guide](https://www.tradingview.com/pine-script-docs/writing/style-guide/)
with these project rules.

**Naming**

| Thing | Style | Example |
| ------- | ------- | --------- |
| Constants | `UPPER_SNAKE` | `MS_DAY`, `G_SESSIONS` |
| Inputs | `i_` + camelCase | `i_lookback` |
| Types and enums | `PascalCase` | `Tracker`, `ZoneStyle` |
| Functions, methods, variables | camelCase | `runZones`, `barEnd` |

**Structure**

- Put new code in the region it belongs to. A region may only use what the regions above it define.
- State goes into a type. Drawing goes into a method of the Engine region. Helpers stay pure.
- Every dropdown is an `enum`. Do not compare strings.
- Every input belongs to a group and, when its meaning is not obvious, has a tooltip.
- In an inline row only the first input has a title.
- An input that does nothing while a switch above it is off is greyed out with `active`. It stays available when an
  alert reads it ([ARCHITECTURE.md](docs/ARCHITECTURE.md#17-an-input-that-changes-nothing-is-grey)).
- Every number, text, time window and dropdown has `display = display.none`, which keeps its value out of the status
  line of the chart.
- New modules are off by default.
- Declare a new input after the last one. TradingView stores settings by input position, so an input added in the
  middle shifts the saved settings of everyone who uses the indicator.

**Formatting**

- Four spaces per level, no tabs.
- Do not wrap lines. Pine gives wrapped lines special indentation rules; this project avoids them.
- Document every type and function with `// @type`, `// @function`, `// @param`, `// @returns`.
- A comment says *why*. The code already says *what*.

**Behaviour**

- Never read the future. Higher-timeframe values need a one-bar offset.
- Nothing new may be drawn on a bar outside `inWindow`.
- Respect the timeframe gates: if a module cannot be right on a timeframe, it must draw nothing.
- Count your drawings. The budget is 500 lines, 500 labels and 500 boxes for the whole script.
- Print text in `inkOf(colour)`, not in the colour itself, so it stays readable on light and dark charts.

## Screenshots

The pictures in the READMEs and in `docs/SETTINGS.md` live in [docs/images](docs/images). Retake them when a
change alters what they show.

- Use a chart with this indicator only: no other indicators, no drawings, the light theme.
- Symbol `OANDA:EURUSD`: 15 minutes for the session pictures and the dashboard, 5 minutes for killzones, the
  opening range and the initial balance.
- The five `timeframe-*.png` pictures of [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md) use the same settings on 1, 5
  and 15 minutes, 1 hour and 4 hours: the defaults with *③ Session display → Label* = `Name + range`, and for
  4 hours also *① General → Hide sessions above, minutes* = `240`. The 1-hour and the 4-hour chart are zoomed in
  until the labels do not overlap, and the 1-minute chart is scrolled back to a session. Retake the five
  together, so that the same day is on all of them, and update the numbers the page quotes.
- Keep TradingView's default right margin, so the pictures show what a new user sees.
- Take the picture with TradingView's own snapshot (the camera icon → *Download image*), so the symbol, the
  timeframe and the time are part of it.
- Keep the file names, and name the settings you switched on in the caption.

## Commits

A commit subject is one emoji for the type of the change, then the type with its scope in brackets, then a short
summary in English, in the imperative, lower case, without a full stop. It follows
[Conventional Commits](https://www.conventionalcommits.org/):

```text
🐛 fix(levels): keep the label when a level is faded
```

| Emoji | Type | Use it for | Example |
| :---: | --- | --- | --- |
| ✨ | `feat` | a new module or setting | `✨ feat(range): add the initial balance` |
| 🐛 | `fix` | a bug fix | `🐛 fix(range): merge a label only with a range that still extends` |
| ⚡ | `perf` | the same chart with less work | `⚡ perf(sessions): skip the rows that are off` |
| ♻️ | `refactor` | restructured code, same behaviour | `♻️ refactor(range): run the three ranges on one engine` |
| ✅ | `test` | tests only | `✅ test(workflows): check the promises of the Release job` |
| 📝 | `docs` | documentation only, comments included | `📝 docs(faq): explain the missing history` |
| 🎨 | `style` | formatting, no change of logic | `🎨 style(dashboard): align the comments of the table` |
| 👷 | `build`, `ci` | `build`: the `Makefile`, the hooks, the dependencies; `ci`: the workflow, the check script, Dependabot | `👷 build(make): add a Makefile for the local checks` |
| 🔧 | `chore` | configuration and housekeeping | `🔧 chore(git): update the .gitignore to my default file` |
| 🚀 | `chore(release)` | a release commit | `🚀 chore(release): v4.5.0` |
| ⏪ | `revert` | a revert | `⏪ revert(levels): restore the former label offset` |

| Scope | What it covers |
| --- | --- |
| `sessions`, `killzones`, `levels`, `periods`, `opens`, `range`, `dashboard`, `style`, `alerts` | the modules of the indicator; `range` is the opening range and the initial balance |
| `vwap` | the module that is built but not released |
| `check` | the check script and its tests |
| `readme`, `contributing`, `changelog`, `settings`, `faq`, `timeframes`, `testing`, `publishing`, `architecture`, `security` | the Markdown file of that name, and so on for the other pages; `readme` is the three languages together |
| `github` | the issue forms and the pull request template |
| `make`, `hooks`, `deps`, `git`, `editorconfig` | the `Makefile`, `.pre-commit-config.yaml`, `pyproject.toml` with `uv.lock`, `.gitignore` and `.gitattributes`, `.editorconfig` |
| `workflows`, `rulesets`, `dependabot` | the tests that read the workflow, the files of the rulesets, `dependabot.yml`; a change of the workflow itself needs no scope: `👷 ci: …` |

- One topic per commit: several small commits rather than one large one. A new input, then its own commit for
  the documentation that describes it.
- The same change in the three READMEs goes in one commit.
- One emoji per commit, the same emoji for the same type every time. A breaking change, such as a removed
  setting, adds 💥 after the emoji: `✨💥 feat(sessions): …`.
- The body says why, and what was checked. Its last line links the issue: `Refs #12`, or `Closes #12` in the
  commit that completes it.
- Commits older than this rule, which dates from 27 November 2026, have no emoji, and published history is never
  rewritten to change a message.

## Pull requests

Every change reaches `main` through a pull request, the maintainer's included: see
[Branch and tag rules](#branch-and-tag-rules). A change of the maintainer always starts as an issue; a contributor
may skip the issue for a small fix.

- Branch from `main`. Name the branch `<type>/<what>`, with a type of [Commits](#commits): `feat/…`, `fix/…`,
  `docs/…`, `ci/…`. The branch of a release is the one exception: `release/vX.Y.Z`.
- Keep one topic per pull request, and link its issue in the description: `Closes #12`.
- Update `CHANGELOG.md` under **Unreleased** when the indicator changes. A change of the documentation, the
  tools or CI is not listed there.
- Update `docs/SETTINGS.md` when you add or change an input.
- Change `README.ru.md` and `README.fr.md` together with `README.md`. The check script compares their sections,
  pictures and links with the English file.
- Attach before / after screenshots for anything visible.
- Fill in the pull request template, including the test rows you ran.

## Python tools and uv

The only Python in the repository is [tools/check.py](tools/check.py), the check script of the indicator, and the
tests of [tests/](tests). They form a [uv](https://docs.astral.sh/uv/) project. Four things describe it:

| File | Role | In git |
| --- | --- | :---: |
| `pyproject.toml` | the `dev` tools (Ruff, ty, pytest, pytest-cov, pre-commit, zizmor, shellcheck) and their settings; the check script itself needs no package | yes |
| `uv.lock` | the exact version of every package, written by uv: never edited by hand | yes |
| `.python-version` | the Python version of the environment (3.14) | yes |
| `.venv/` | the environment itself: Python and the installed packages | no |

Every command runs from the repository root. `uv run` first brings `.venv` in line with `uv.lock` (it creates it
the first time), then runs the command in it: there is no environment to activate.

### `make` commands

Each command of `make` is a shortcut for uv commands: day to day, `make` is enough. Only `make hooks` may modify a
file: when a hook repairs one.

| `make` command | What it runs |
| --- | --- |
| `make check` | `uv run tools/check.py` |
| `make test` | `uv run ruff check tools tests`, then `uv run ruff format --check tools tests`, then `uv run ty check`, then `uv run pytest -q` |
| `make` | `make check`, then `make test` |
| `make cover` | `uv run pytest -q --cov` |
| `make hooks` | `uv run pre-commit install`, then `uv run pre-commit run --all-files` |
| `make clean` | deletes `.pytest_cache`, `.ruff_cache`, `.coverage`, `htmlcov` and the `__pycache__` folders |
| `make help` | lists these commands |

### uv commands without a `make` shortcut

These are run directly, when the case in the second column comes up. Those marked **writes** modify files of the
repository.

| Command | When | What to expect |
| --- | --- | --- |
| `uv sync` | first use, or after a pull that changed `uv.lock`. Optional: `uv run` does the same | `Resolved … packages`, then the packages installed, or `Checked … packages` when nothing was missing |
| `uv run ruff check --fix tools tests` | `make test` reports a lint problem | **writes**: `Found 1 error (1 fixed, 0 remaining).`, or `All checks passed!` |
| `uv run ruff format tools tests` | `make test` reports a file to reformat | **writes**: `1 file reformatted, 4 files left unchanged` |
| `uv run ty check` | the types alone | `All checks passed!` |
| `uv run pytest` | the unit tests alone, with one line per test file | `80 passed` |
| `uv run pytest -k rulesets` | only the tests whose name contains `rulesets` | `5 passed, 75 deselected` |
| `python3 tools/check.py` | the check script on a machine without uv: it uses the standard library only | as `make check` |
| `uv run pre-commit run --all-files` | every hook on every file, as CI does | one line per hook: `Passed`, `Failed` or `Skipped`; **writes** when a hook repairs a file |
| `uv run pre-commit uninstall` | git should no longer run the hooks (`make hooks` installs them again) | `pre-commit uninstalled` |
| `uv run python --version` | which Python the environment uses | `Python 3.14.x` |
| `uv tree --depth 1` | the packages of the project and their versions | a tree: `ruff v0.17.6 (group: dev)`... |
| `uv lock --check` | does `uv.lock` still match `pyproject.toml`? | `Resolved … packages` and no error |
| `uv lock --upgrade` | newer versions of every package (`uv lock --upgrade-package ruff`: of one) | **writes** `uv.lock`: one `Updated <package> v… -> v…` line per package |
| `uv add --dev <package>` | a new development tool (`uv remove --dev <package>`: the opposite) | **writes** `pyproject.toml` and `uv.lock` |
| `rm -rf .venv && uv sync` | the environment is broken (import errors that make no sense): see [Rebuilding the environment](#rebuilding-the-environment) | `.venv` is created again from `uv.lock` |

### Rules of the tools

- `ruff check` only reports: `make test` and CI never modify a file. `ruff check --fix` repairs what is safe (the
  `ruff-check` hook runs it that way).
- The settings of Ruff, ty, pytest and coverage are in `pyproject.toml`. Its rules are those of my uv template,
  the same in every Python project of mine and in my editor: they are not adapted here. An exception for one line
  is written on that line, with its reason.
- Types are written out: every function has typed arguments and a typed return (the `ANN` rules of Ruff), and ty
  checks them. A warning of ty fails the check.
- pytest turns every warning into an error.
- The script writes its output with `say()`: the Ruff rules keep `print` for tests.
- A new check comes with tests: one input that passes and one for every problem it can report.
- The tests of [tests/test_rulesets.py](tests/test_rulesets.py) and
  [tests/test_workflows.py](tests/test_workflows.py) read the files of `.github/`: the rulesets and the workflow
  must name the same job, and every action must be pinned to a commit.
- CI runs the same commands on every pull request.

## Pre-commit hooks

```sh
make hooks                           # once per clone: install the hooks, then run them on every file
uv run pre-commit run --all-files    # every hook on every file, as CI does
git commit --no-verify               # one commit without the hooks
uv run pre-commit uninstall          # git no longer runs them
```

[`.pre-commit-config.yaml`](.pre-commit-config.yaml) lists what git runs before each commit, on the files of the
commit:

| Hook | What it checks | Repairs the file |
| --- | --- | :---: |
| `check-yaml`, `check-toml`, `check-json` | the syntax of the workflow, the issue forms, `dependabot.yml`, `pyproject.toml` and the rulesets | no |
| `check-merge-conflict`, `check-case-conflict` | a `<<<<<<<` left in a file; two names that differ only by case (one file on macOS) | no |
| `check-added-large-files` | a new file over 1 MB (the pictures of `docs/images/` weigh up to 330 kB) | no |
| `detect-private-key` | a private key (SSH, TLS) | no |
| `end-of-file-fixer`, `trailing-whitespace` | one newline at the end of a file, no space at the end of a line (in Markdown, two spaces are a line break and stay); never in the Pine source | yes |
| `actionlint` | the workflow, when the commit has it: its syntax, its expressions (`${{ … }}`), the names of the jobs it waits for, and the shell of its `run` steps, read by shellcheck | no |
| `indicator` | the checks of `make check`, when the commit has the Pine source, the check script, a Markdown file or a file of `docs/` | no |
| `ruff-check`, `ruff-format` | lint and formatting of `tools/` and `tests/`, with the Ruff of `uv.lock` | yes |
| `ty` | the types of `tools/` and `tests/`, when the commit has one of their files, `pyproject.toml` or `uv.lock` | no |
| `pytest` | the unit tests, when the commit has a file of `tools/` or `tests/`, a workflow, a ruleset, `README.md` (a test compares its TradingView link with the Release job), `pyproject.toml` or `uv.lock` | no |
| `zizmor` | the security of the workflow, of `dependabot.yml` and of `.pre-commit-config.yaml`: an action called by tag, a token left in `.git/config`, permissions wider than needed, an expression injected into a script | no |

- A hook that repairs a file stops the commit with `Failed` and `files were modified by this hook`: look at the
  change with `git diff`, `git add` the file and commit again.
- No hook modifies the Pine source: the indicator changes by hand only. `end-of-file-fixer` and
  `trailing-whitespace` skip `*.pine`, and the two Ruff hooks only read Python; the `indicator` hook reports a tab,
  a trailing space or a missing final newline, and the fix is made in the editor.
- The general hooks come from the [pre-commit-hooks](https://github.com/pre-commit/pre-commit-hooks) project, at
  the `rev` written in the file: Dependabot proposes a new `rev` twice a month. The check script, Ruff, ty and
  pytest run with `uv run`, so the hooks, `make` and CI use the same versions.
- [actionlint](https://github.com/rhysd/actionlint) has a `rev` of its own: pre-commit builds it with Go at its
  first run, and downloads Go when the machine has none. [zizmor](https://docs.zizmor.sh/) and shellcheck are
  packages of `uv.lock`. actionlint starts through `uv run`, so it finds that shellcheck.
- A finding of zizmor that is accepted keeps a comment on the line it points to, with the reason next to it:
  `# zizmor: ignore[<rule>]`. None is in place today.
- CI runs every hook on every file; the check script, Ruff, ty and pytest there run through `make check` and
  `make test`.
- The first run of the hooks takes a minute or two: pre-commit downloads the two projects above and builds
  actionlint. Later runs take a few seconds.

## Editor settings

[`.editorconfig`](.editorconfig) tells the editor how each kind of file is written, so that a file is already right
when it is saved and the hooks have nothing to repair:

| Files | Indentation |
| --- | --- |
| `Makefile` | a tab |
| `.pine`, `.py`, `.toml` | four spaces |
| `.yml`, `.json`, `.md` | two spaces |

- Every text file is UTF-8 with `LF` line endings, ends with one newline and has no space at the end of a line.
  In Markdown, two spaces at the end of a line are a line break and stay.
- No hook repairs the Pine source, so there the editor is what keeps a tab or a trailing space out of the file.
- The file is my default `.editorconfig`, unchanged, the same in every project of mine. It already knows Pine
  Script, and nothing differs here; a rule that only this repository needs goes under its `project` heading.
- It sets what the Tab key inserts and what the editor does when it saves; it does not re-indent the lines that
  exist. Lines aligned by hand, such as the text of a list item under its first line, stay as they are.
- GitHub, the JetBrains editors and Neovim read it on their own; VS Code needs the
  [EditorConfig extension](https://marketplace.visualstudio.com/items?itemName=EditorConfig.EditorConfig).

## Automation

The automation of the repository runs at four moments. The first three are the checks, each one a safety net for
the one before:

| When | What runs | Configured in |
| --- | --- | --- |
| Before each commit, on the files of the commit | the [pre-commit hooks](#pre-commit-hooks), once `make hooks` has installed them | [`.pre-commit-config.yaml`](.pre-commit-config.yaml) |
| On every pull request, and on every push to `main` | **Indicator**: `make check`; **Tools**: the hooks on every file, then `make test`; **CI**: one result for the whole run, [required to merge](#branch-and-tag-rules) | [`ci.yml`](.github/workflows/ci.yml) |
| On a version tag (`v*.*.*`) | the same jobs and, once they all passed, **Release**: the GitHub release, with the notes of `CHANGELOG.md` and the Pine source | [`ci.yml`](.github/workflows/ci.yml) |
| On the 1st and the 15th of the month | Dependabot: pull requests for the GitHub Actions, the Python tools and the hooks | [`dependabot.yml`](.github/dependabot.yml) |

- The local commands repeat CI: `make check` is the Indicator job, `make hooks` and `make test` are the Tools
  job.
- On GitHub the jobs carry an emoji before their name: `📈 Indicator`, `🐍 Tools`, `🚀 Release`. `CI` has none:
  the ruleset of `main` names it.
- No job compiles the indicator: only TradingView can. The compile check and the chart matrix of
  [docs/TESTING.md](docs/TESTING.md) stay manual, and a release needs both.
- Every action of the workflow is pinned to a commit hash, with its version in a comment
  (`uses: actions/checkout@<hash> # v7.0.1`): a tag can be moved to other code, a commit cannot. `make test` checks
  it, and GitHub refuses a run that calls an action by tag ([Security settings](#security-settings)).
- `make test` also checks what would first show on the day of a release: the Release job waits for every check,
  it is the only job that can write, and it links the page of the indicator that the README links.
- The workflow is checked like the code: actionlint and zizmor are two of the [hooks](#pre-commit-hooks). A
  mistake in the Release job, which only runs on a tag, shows before the tag.
- In CI, zizmor receives the token of the run and asks GitHub two more things: whether an action has a known
  vulnerability, and whether each commit hash belongs to the repository of its action. On a machine, without a
  token, it skips both.
- A run that fails sends an email; the **Actions** tab of GitHub shows the failing step and its output.
- The workflow can also be started by hand from the **Actions** tab.
- The update on TradingView is not automated: TradingView offers no interface for it.
  [docs/PUBLISHING.md](docs/PUBLISHING.md) lists its steps.

## Branch and tag rules

Two [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-other-features-in-your-repository/managing-rulesets/about-rulesets)
of GitHub protect the repository. The files of [`.github/rulesets/`](.github/rulesets) are the reference; GitHub
holds a copy of each.

| Ruleset | Applies to | What it enforces |
| --- | --- | --- |
| [`main.json`](.github/rulesets/main.json) | `main` | a change arrives through a pull request whose **CI** check passed, on a branch up to date with `main`; its commits are [signed](#signed-commits); no force push, no deletion |
| [`release-tags.json`](.github/rulesets/release-tags.json) | the tags `v*` | a release tag is never moved or deleted |

A change therefore takes the same path, whoever makes it:

```sh
gh issue create                          # 1. the issue: what is wrong or missing, and why
git switch -c docs/fix-a-link            # 2. a branch, named <type>/<what>
git commit --all -m "📝 docs(faq): fix a link" -m "Closes #12"
git push -u origin docs/fix-a-link       # 3. the branch on GitHub
gh pr create --fill                      # 4. the pull request, with the text of the commit: CI starts
gh pr merge --merge --delete-branch      # 5. once CI is green: merge, delete the branch
git switch main && git pull              # 6. main, with the merge
```

- `git push` to `main` is refused, for the owner too: a commit made on `main` by mistake moves to a branch with
  `git switch -c <branch>`, and `git branch -f main origin/main` then puts the local `main` back.
- `gh pr create --fill` writes the pull request from the commits; without `--fill` it opens the
  [template](.github/PULL_REQUEST_TEMPLATE.md), to fill in for a change of the indicator.
- **CI** is a job of [`ci.yml`](.github/workflows/ci.yml): it passes when the jobs it waits for, **Indicator** and
  **Tools**, passed, and it is the only required check. The other jobs can be renamed or split freely; the tests
  check that the ruleset and the workflow still name the same job, and that the workflow runs on every pull
  request.
- **CI** must be reported by GitHub Actions (`integration_id` 15368 in the file is its application): a status of
  the same name sent by another tool does not count.
- The branch of a pull request must hold the last commit of `main`, so that **CI** has checked exactly what the
  merge gives. When `main` moved in the meantime, `gh pr update-branch` or the button **Update branch** merges
  `main` into the branch, and CI runs again.
- No approving review is required: the repository has one maintainer, and GitHub does not let the author of a
  pull request approve it. The checks take the place of the review.
- The owner can merge a pull request before its checks pass (bypass "for pull requests only"): for an emergency,
  not as a habit.
- A merge commit keeps the commits of the branch, "Squash and merge" makes one of them. "Rebase and merge" is
  switched off: GitHub cannot sign the commits it rewrites.
- GitHub deletes the branch of a merged pull request (setting **Automatically delete head branches**).
- A release tag that points to the wrong commit is not moved: the fix gets the next `PATCH` version.

To change a rule: edit the file, merge it, then send it to GitHub.

```sh
gh api repos/DmytroPalahin/sessions-indicator/rulesets --jq '.[] | "\(.id) \(.name)"'                    # the id of each ruleset
gh api -X PUT repos/DmytroPalahin/sessions-indicator/rulesets/<id> --input .github/rulesets/main.json  # update one
gh api -X POST repos/DmytroPalahin/sessions-indicator/rulesets --input .github/rulesets/main.json      # create it (a new repository)
```

To check that GitHub still holds the rules of a file (`jq`: `brew install jq`):

```sh
# the copy of GitHub against the file: no output when they agree
gh api repos/DmytroPalahin/sessions-indicator/rulesets/<id> --jq '{name, target, enforcement, conditions, bypass_actors, rules}' | jq -S . | diff - <(jq -S . .github/rulesets/main.json)
```

- GitHub writes every option of a rule in its copy, the ones a file leaves out too, with their default value. The
  files therefore list them all: a line of the comparison is then a real difference.
- The deletion of merged branches is a setting of the repository, kept on GitHub only. So are the merge methods,
  which the ruleset of `main` names as well (`allowed_merge_methods`): change both together.

```sh
gh api repos/DmytroPalahin/sessions-indicator --jq '{allow_merge_commit, allow_squash_merge, allow_rebase_merge, delete_branch_on_merge}'   # read them
gh api -X PATCH repos/DmytroPalahin/sessions-indicator -F allow_rebase_merge=false -F delete_branch_on_merge=true                          # set them
```

### Signed commits

`main` only takes signed commits, which GitHub shows as **Verified**. Anyone can write a name and an email in a
commit; a signature proves that the commit comes from the holder of a key.

```sh
gpg --list-secret-keys --keyid-format=long     # 1. the key: its id follows the "/" of the line "sec"
git config --global user.signingkey <key id>   # 2. git signs with this key
git config --global commit.gpgsign true        # 3. every commit is signed, without -S
gpg --armor --export <key id>                  # 4. the public key, to add on GitHub: Settings > SSH and GPG keys > New GPG key
git log --format='%h %G? %s' -5                # 5. check: G is a valid signature, N is none
```

- Steps 1 to 4 are done once per machine. Without a key yet, GitHub explains how to
  [create one](https://docs.github.com/en/authentication/managing-commit-signature-verification/generating-a-new-gpg-key);
  an SSH key can sign as well (`gpg.format ssh`).
- The email of the key, the `user.email` of git and a verified email of the GitHub account must be the same:
  otherwise GitHub shows **Unverified**, and the pull request cannot be merged.
- GitHub signs the commits it makes itself: the merge commit of a pull request, a "Squash and merge", the commits
  of Dependabot. Step 5 shows `E` for them, since the key of GitHub is not on the machine; on GitHub they are
  **Verified**.
- The release tags are not signed: their ruleset protects them.

## Security settings

Six settings of GitHub complete the rulesets. They are kept on GitHub only, not in a file: this table is their
reference.

| Setting | What it does | Where, in **Settings** |
| --- | --- | --- |
| Secret scanning | GitHub reads the repository, its history included, and opens an alert for each token or key it recognises | **Advanced Security > Secret Protection** |
| Push protection | a `git push` that carries such a secret is refused; the message gives the commit, the file and the line | **Advanced Security > Secret Protection > Push protection** |
| Dependabot security updates | a pull request as soon as a dependency has a known vulnerability, without waiting for the scheduled run | **Advanced Security > Dependabot security updates** |
| Require actions to be pinned to a full-length commit SHA | GitHub refuses a run whose workflow calls an action by tag or by branch | **Actions > General > Actions permissions** |
| Workflow permissions: Read repository contents and packages permissions | the token of a run can only read the repository, unless a job asks for more | **Actions > General > Workflow permissions** |
| Allow GitHub Actions to create and approve pull requests: off | no workflow can open a pull request or approve one | **Actions > General > Workflow permissions** |

- All six are free for a public repository. The security updates need **Dependabot alerts**, on as well.
- **Private vulnerability reporting** is on too: it is how [SECURITY.md](SECURITY.md) asks for security problems
  to be reported.
- A refused push never reached GitHub: remove the secret from the file, `git commit --amend --all` when it is in
  the last commit, then push again. A secret named by an alert is already public: revoke it at its service first,
  then remove it.
- The rule on pinned actions repeats on GitHub what the tests check before the push.
- Each workflow also declares its permissions itself (`permissions: contents: read`, at the top of the file): the
  setting of GitHub is the safety net for a workflow that would not.
- The repository stores no secret: the workflows only use the token of their run, which expires when the job ends.
- A pull request from a fork gets a read-only token, whatever its workflow asks for. The first pull request of a
  new contributor waits for an approval before its workflow runs: the default of GitHub (**Actions > General**).

To read them, and to apply them to a new repository:

```sh
gh api repos/DmytroPalahin/sessions-indicator --jq .security_and_analysis      # secret scanning, push protection, security updates
gh api repos/DmytroPalahin/sessions-indicator/actions/permissions              # sha_pinning_required
gh api repos/DmytroPalahin/sessions-indicator/actions/permissions/workflow     # the token of the workflows, pull requests by GitHub Actions
gh api -X PUT repos/DmytroPalahin/sessions-indicator/vulnerability-alerts      # Dependabot alerts
gh api -X PUT repos/DmytroPalahin/sessions-indicator/automated-security-fixes  # Dependabot security updates
gh api -X PUT repos/DmytroPalahin/sessions-indicator/private-vulnerability-reporting
gh api -X PATCH repos/DmytroPalahin/sessions-indicator -f "security_and_analysis[secret_scanning][status]=enabled" -f "security_and_analysis[secret_scanning_push_protection][status]=enabled"
gh api -X PUT repos/DmytroPalahin/sessions-indicator/actions/permissions -F enabled=true -f allowed_actions=all -F sha_pinning_required=true
gh api -X PUT repos/DmytroPalahin/sessions-indicator/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false
```

## Dependencies

The repository depends on three kinds of things, each pinned and updated in its own place:

| Kind | What | Pinned in | Updated with |
| --- | --- | --- | --- |
| Tools | uv and GNU Make; in CI, also the GitHub CLI (`gh`), which publishes the release | Homebrew on the machine; in CI, `setup-uv` installs the latest uv, and make and `gh` come with the image of the runner | `brew upgrade uv`; GitHub updates the image of the runner |
| Python packages | the `dev` tools: Ruff, ty, pytest, pytest-cov, pre-commit, zizmor, shellcheck. The check script itself needs none | `pyproject.toml` (lowest versions) and `uv.lock` (exact versions) | `uv lock --upgrade`, or Dependabot |
| GitHub Actions and hooks | the actions of the workflow, the general pre-commit hooks, actionlint | the workflow (a commit hash, with the version in a comment), the `rev` of `.pre-commit-config.yaml` | Dependabot; `uv run pre-commit autoupdate` for the hooks |

- The indicator itself has nothing to pin: it imports no library, and TradingView compiles it as the version of
  Pine Script named on its first lines (`//@version=6`).
- Add or remove a development tool with `uv add --dev <package>` or `uv remove --dev <package>`: uv writes
  `pyproject.toml` and `uv.lock`. Never edit `uv.lock` by hand.
- Commit `pyproject.toml`, `uv.lock` and `.python-version` together: a change of one without the others gives a
  different environment on another machine.
- A newer Python is a change of `.python-version` alone. `requires-python = ">=3.12"` and Ruff's
  `target-version = "py312"` stay: they are the lower bound that the editor settings and the global Ruff
  configuration share, so all three check the code the same way.
- CI sets `UV_LOCKED=1`: uv uses exactly the versions of `uv.lock`, and fails when the file no longer matches
  `pyproject.toml` (`uv lock --check` tells the same locally).
- Dependabot opens one pull request per group on the 1st and the 15th of the month, and at once when
  `dependabot.yml` itself changes on `main`. It proposes a version once it is 7 days old (`cooldown`; 3 days
  without the option): a compromised release is usually withdrawn sooner. A dependency with a known vulnerability
  does not wait, for these dates or for that week ([Security settings](#security-settings)). Its commits follow
  the [convention](#commits): `👷 build(deps): bump …`. CI checks it like any other change. Merge it once its
  checks are green.
- To update now, without waiting for Dependabot: `uv lock --upgrade`, then `make`, then commit `uv.lock`
  (`👷 build(deps): upgrade the Python tools`).

## Changelog and releases

[CHANGELOG.md](CHANGELOG.md) lists what changes for someone who uses the indicator: a module, a setting, a
default, what is drawn. Its format is [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

- With each change of the indicator, add a line under `## [Unreleased]`, in the group that fits: `Added`,
  `Changed`, `Fixed` (or `Removed`).
- Write the line for a trader who did not follow the work: what changes on the chart or in the settings, and
  whether saved settings keep applying. The commits keep the details.
- A change that touches no line of the indicator (documentation, tools, CI) is not listed: `[Unreleased]` then
  stays empty.

### Versions

`MAJOR` when a setting is removed or renamed, so saved settings stop applying; `MINOR` for a new module, a new
setting or a changed default; `PATCH` for a fix that adds no setting:

| Version | Kind | Why |
| --- | --- | --- |
| `4.0.0` | MAJOR | the timezone of the whole indicator is removed and the settings change order: settings saved for 3.0.0 do not carry over |
| `4.5.0` | MINOR | a new module, the initial balance |
| `4.3.1` | PATCH | the same chart in about half the time: no setting changes |

The version is written in `VERSION` of the script, in the badge and the status line of each README and in the
heading of `CHANGELOG.md`. `make check` compares the script with the badges, looks for the version among the
headings of the changelog unless `[Unreleased]` is the first of them, and wants a link at the end of the changelog
for every heading; the Release job compares the tag with the script.

### Make a release

```sh
# 1. on a branch, the files that name the version:
#    - src/custom_sessions_indicator.pine: VERSION = "X.Y.Z"
#    - CHANGELOG.md: the entries of "## [Unreleased]" move under "## [X.Y.Z] - YYYY-MM-DD"; at the end of
#      the file, a link for [X.Y.Z], and [Unreleased] compares from vX.Y.Z
#    - README.md, README.ru.md, README.fr.md: the version badge and the status line
#    - docs/TESTING.md: the full matrix is run on that file, with a line in the verification log
#    - docs/PUBLISHING.md: the rows "Code" and "Last update" of its first table
git switch -c release/vX.Y.Z
make
git commit --all -m "🚀 chore(release): vX.Y.Z"
git push -u origin release/vX.Y.Z
# 2. the pull request; once CI is green, merge it
gh pr create --fill
gh pr merge --merge --delete-branch
# 3. tag the merge commit on main and push the tag
git switch main && git pull
git tag -a vX.Y.Z -m "vX.Y.Z"
git push origin vX.Y.Z
# -> GitHub Actions runs the checks again and publishes the release
# 4. update the script on TradingView: docs/PUBLISHING.md
```

- The Release job stops when the tag is not the `VERSION` of the script at the tagged commit: a tag `v4.6.0` on a
  script that declares `4.5.0` publishes nothing.
- The notes of the release are the section of `CHANGELOG.md` for that version (`## [4.6.0] - …` for the tag
  `v4.6.0`: the heading has no `v`), then the link to the page on TradingView and the link that compares the tag
  with the release before it. Without such a section, the release only links to the file.
- The Release job publishes with `gh release create`, the GitHub CLI of the runner: no third-party action runs in
  the only job that can write. It stops when the tag is not on GitHub; it uploads the file to a draft, then
  publishes it, so a failed upload leaves no release. A release that exists is not overwritten.
- The release holds `custom_sessions_indicator.pine`, the script of that version: the file to paste into the Pine
  Editor.
- A release tag cannot be moved or deleted afterwards ([ruleset](#branch-and-tag-rules)): check `git log -1`
  before `git tag`.
- GitHub first, TradingView the same day: the release notes of the update on TradingView are the same section of
  the changelog, in plain text and without links.
- Retake the [screenshots](#screenshots) on the release branch if the release changes how the chart looks.

## Troubleshooting

A check that fails names the file and the line to look at, and `make` ends with a line such as
`make: *** [check] Error 1`. For the indicator on a chart, see [docs/FAQ.md](docs/FAQ.md).

### The indicator and its checks

| Symptom | Cause and fix |
| --- | --- |
| `FAIL  whitespace: …` or `FAIL  indentation: …`, in `make check` | a tab, a space at the end of a line, a wrapped line or an indent that is not a multiple of four in the Pine source. The lines under the message give the line numbers: correct them in the editor, since no hook repairs the Pine source |
| `FAIL  names: …` | two functions or methods share a name, or one has the name of a built-in method. TradingView would compile it as an overload, which cannot read global variables (error `CE10182`): rename it |
| `FAIL  plots: …` | the script has more than 64 plot-like calls, the limit of TradingView: draw with lines, labels or boxes instead |
| `FAIL  version: …` | `VERSION` in the script, the badge of a README and the headings of `CHANGELOG.md` do not name the same version, or a heading of the changelog has no link at the end of the file: a release changes them together ([Make a release](#make-a-release)) |
| `FAIL  docs: …`, with `link target not found` | a link or a picture of a Markdown file points to a file that does not exist, often after a rename: correct the link on the line named |
| `FAIL  docs: …`, with `no heading for the anchor` | a link points to a heading that does not exist, often after a section was renamed. The anchor is the heading in lower case, with hyphens for spaces and without punctuation |
| `FAIL  translations: …` | `README.ru.md` or `README.fr.md` has other sections, pictures or local links than `README.md`: change the three files together |
| `error: 'uv' not found` | uv is not installed: [Prerequisites](#prerequisites) |
| `make check` passes, and the Pine Editor shows an error | the check script reads the text, it does not compile: only TradingView does. The message of the editor gives the line; [docs/TESTING.md](docs/TESTING.md) describes the compile check |

### Python, the hooks and the editor

| Symptom | Cause and fix |
| --- | --- |
| Ruff lists a problem, in `make test` | `uv run ruff check --fix tools tests` fixes what is safe, `uv run ruff format tools tests` the formatting ([steps 11 and 12](#after-a-change-of-the-python-tools-tools-tests)) |
| `Failed` and `files were modified by this hook`, on `git commit` | a hook repaired the file: look at the change (`git diff`), `git add` the file and commit again |
| `indicator … Failed`, on `git commit` | the check script found a problem in the Pine source or in a Markdown file: the lines under it are those of `make check`, see the table above |
| `actionlint … Failed`, on `git commit` | a mistake in the workflow: each message gives the file, the line and the column, and ends with its rule in brackets (`[expression]`, `[job-needs]`, `[shellcheck]`). A code such as `SC2086` is a rule of shellcheck: `https://www.shellcheck.net/wiki/SC2086` explains it |
| `zizmor … Failed`, on `git commit` | a security finding in the workflow, `dependabot.yml` or `.pre-commit-config.yaml`: the message gives the rule in brackets, the line, and a link to the page of the rule. Fix it, or accept it with `# zizmor: ignore[<rule>]` and the reason, on the line it points to |
| The editor sorts the imports in another order than `make test` (`I001` comes back after each save) | the editor runs Ruff with its own settings instead of `pyproject.toml` (in VS Code: `"ruff.configurationPreference": "editorOnly"`). Give both the same `src` list, `["scripts", "src", "tests"]`. The terminal, the hooks and CI are the reference |
| The Tab key inserts the wrong indentation (spaces in the `Makefile`, four spaces in a workflow) | the editor does not read [`.editorconfig`](.editorconfig): in VS Code, install the EditorConfig extension ([Editor settings](#editor-settings)) |
| `The lockfile at uv.lock needs to be updated`, in CI | `pyproject.toml` changed without `uv.lock`: run `uv lock` and commit both files |
| `ModuleNotFoundError`, or import errors that make no sense | the environment is out of date or damaged: `uv sync`; if that is not enough, [rebuild it](#rebuilding-the-environment) |
| `Failed to uninstall package … due to missing RECORD file` | files of `.venv` were changed by something other than uv, often the sync of a cloud folder: [rebuild the environment](#rebuilding-the-environment) |

### GitHub

| Symptom | Cause and fix |
| --- | --- |
| `git push` is refused: `GH013: Repository rule violations found for refs/heads/main` | `main` only changes through a pull request ([Branch and tag rules](#branch-and-tag-rules)). `git switch -c <branch>` takes the commits along; push that branch and open the pull request |
| `git push` is refused, and the message names a secret with its `commit` and its `path` | push protection found a token or a key in the commits ([Security settings](#security-settings)); nothing reached GitHub. Remove it from the file, then `git commit --amend --all` when it is in the last commit, and push again |
| A pull request waits on `CI`: "Expected — Waiting for status to be reported" | no job named `CI` reported: `ci.yml` did not run on the pull request (a `paths` filter under `pull_request`), or the job was renamed. `uv run pytest -k rulesets` names the problem |
| `make test` fails: `… is pinned to 'v8', not to a commit hash` | an action was added or updated by tag: write its commit hash and keep the version in a comment. `gh api repos/<owner>/<action>/commits/<tag> --jq .sha` gives the hash. On GitHub, a run with such an action is refused ([Security settings](#security-settings)) |
| A pull request cannot be merged: "This branch is out-of-date with the base branch" | `main` received a commit after the branch was created: `gh pr update-branch` (or the button **Update branch**), then wait for `CI` again. With several pull requests of Dependabot open, merge one, update the next, and so on |
| A pull request cannot be merged: "Commits must have verified signatures" | a commit of the branch is not signed, or GitHub does not know its key ([Signed commits](#signed-commits)): sign the commits again (`git rebase --exec 'git commit --amend --no-edit -S' main`, then `git push --force-with-lease`), or use "Squash and merge", which GitHub signs |
| The **Release** job failed at "Check that the tag names the version of the script" | the tag is on a commit whose script declares another `VERSION`: nothing was published. The tag cannot be moved or deleted; make the release again under the next `PATCH` version, with the script, the changelog and the tag in agreement |
| The **Release** job failed later: the tag is on GitHub, without a release | after a network error, **Re-run failed jobs** is enough. Otherwise publish by hand from the tagged commit: `git switch --detach vX.Y.Z`, write the notes in `notes.md`, then `gh release create vX.Y.Z src/custom_sessions_indicator.pine --title vX.Y.Z --notes-file notes.md --verify-tag`. A fix of the workflow does not reach the tag: the run of a tag reads the workflow of its commit |
| A release only says "See CHANGELOG.md" | no section of `CHANGELOG.md` matches the tag: the heading must be `## [X.Y.Z] - …`, the tag without its `v`. Copy the section into the notes of the release on GitHub (**Edit release**) |
| Dependabot opened no pull request on the 1st or the 15th | no new version is 7 days old yet, or its last pull request is still open. **Insights > Dependency graph > Dependabot** shows the last run of each ecosystem and its log |
| A shared link of the repository still shows the former preview | the site keeps its own copy for days: Telegram refreshes it through `@WebpageBot`, LinkedIn through its [Post Inspector](https://www.linkedin.com/post-inspector/) |

### Rebuilding the environment

`.venv/` holds nothing of yours: uv creates it again from `uv.lock`, with the same versions. From the repository
root:

```sh
rm -rf .venv   # 1. delete the environment
uv sync        # 2. create it again from uv.lock
```

The hooks keep working: `make hooks` installed them for `.venv/bin/python`, which `uv sync` puts back. If the
editor loses the interpreter, select `.venv/bin/python` again.

## License

By contributing you agree that your contribution is licensed under the
[Mozilla Public License 2.0](LICENSE).
