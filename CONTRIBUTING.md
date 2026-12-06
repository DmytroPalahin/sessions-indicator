# Contributing

Thank you for helping. This guide tells you how to report a problem, propose an idea and send a change.

## Ways to contribute

| You want to | Do this |
| ------------- | --------- |
| Report a bug | [Open a bug report](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose). Include the symbol, the timeframe and a screenshot. |
| Propose a feature | [Open a feature request](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose). Describe the trading need first, the solution second. |
| Fix or build something | Open an issue first if the change is larger than a small fix, then send a pull request. |
| Improve the docs | Send a pull request directly. |

## Development setup

You need a TradingView account (the free plan is enough) and [uv](https://docs.astral.sh/uv/) for the tools.

```bash
git clone https://github.com/DmytroPalahin/sessions-indicator.git
```

```bash
cd sessions-indicator
```

```bash
uv sync
```

`uv sync` installs the Python version named in `.python-version` (3.12) and the tools pinned in `uv.lock` into
`.venv`.
Then:

```bash
uv run tools/check.py
```

The check script uses the standard library only, so `python3 tools/check.py` works without uv as well.

The loop while developing:

1. Edit [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) in your editor.
2. Run `uv run tools/check.py`.
3. Paste the file into the TradingView Pine Editor and press **Add to chart**.
4. Walk through the relevant rows of [docs/TESTING.md](docs/TESTING.md).

Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) before the first change. It is short and it explains why the code
looks the way it does.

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

## Python tools

The only Python in the repository is [tools/check.py](tools/check.py) and its tests in
[tests/test_check.py](tests/test_check.py). When you change either, run:

```bash
uv run ruff check tools tests
```

```bash
uv run ruff format tools tests
```

```bash
uv run ty check
```

```bash
uv run pytest
```

- The settings of Ruff, ty, pytest and coverage are in `pyproject.toml`. Its rules are those of my uv template,
  the same in every Python project of mine and in my editor: they are not adapted here. An exception for one line
  is written on that line, with its reason.
- Types are written out: every function has typed arguments and a typed return (the `ANN` rules of Ruff), and ty
  checks them. A warning of ty fails the check.
- pytest turns every warning into an error. `uv run pytest --cov` adds the coverage of `tools/`, with the lines
  that no test runs.
- The script writes its output with `say()`: the Ruff rules keep `print` for tests.
- A new check comes with tests: one input that passes and one for every problem it can report.
- CI runs the same commands on every pull request.

[Dependabot](.github/dependabot.yml) looks for new versions on the first day of each month: of the GitHub Actions
in the workflow and of the tools pinned in `uv.lock`. It opens one pull request for the actions and one for the
tools, CI runs on each, and a maintainer merges it.

## Screenshots

The pictures in the READMEs and in `docs/SETTINGS.md` live in [docs/images](docs/images). Retake them when a
change alters what they show.

- Use a chart with this indicator only: no other indicators, no drawings, the light theme.
- Symbol `OANDA:EURUSD`: 15 minutes for the session pictures and the dashboard, 5 minutes for killzones, the
  opening range and the initial balance.
- Keep TradingView's default right margin, so the pictures show what a new user sees.
- Take the picture with TradingView's own snapshot (the camera icon → *Download image*), so the symbol, the
  timeframe and the time are part of it.
- Keep the file names, and name the settings you switched on in the caption.

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
<emoji> <type>(<scope>): <summary in the imperative, lower case, no full stop>
```

Every commit starts with the emoji of its type, so the history can be read at a glance:

| Emoji | Type | Use it for |
| ------- | ------ | ----------- |
| ✨ | `feat` | a new module or setting |
| 🐛 | `fix` | a bug fix |
| ⚡ | `perf` | the same result with less work |
| ♻️ | `refactor` | a change that neither fixes a bug nor adds a feature |
| 📝 | `docs` | documentation only |
| ✅ | `test` | tests only |
| 👷 | `ci`, `build` | the workflow or the check script; `build` is a new version of a pinned tool |
| 🔧 | `chore` | repository housekeeping |
| 🚀 | `chore(release)` | a release commit |

One emoji per commit; a breaking change adds 💥 after it. Commits made before 2026-11-27 have none, and the
history is not rewritten for it.

Scopes are the modules: `sessions`, `killzones`, `levels`, `periods`, `opens`, `range`, `vwap`, `dashboard`,
`alerts`, `style`.

Examples: `✨ feat(killzones): add a sixth slot`, `🐛 fix(levels): keep the label when a level is faded`.

## Pull requests

Every change, the maintainer's included, starts as an issue and reaches `main` through a pull request: see
[Branch and tag rules](#branch-and-tag-rules).

- Branch from `main`. Name the branch `<type>/<what>`, with a type of [Commits](#commits): `feat/…`, `fix/…`,
  `docs/…`, `ci/…`.
- Keep one topic per pull request, and link its issue in the description: `Closes #12`.
- Update `CHANGELOG.md` under **Unreleased**.
- Update `docs/SETTINGS.md` when you add or change an input.
- Change `README.ru.md` and `README.fr.md` together with `README.md`. The check script compares their sections,
  pictures and links with the English file.
- Attach before / after screenshots for anything visible.
- Fill in the pull request template, including the test rows you ran.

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
git commit -m "📝 docs(faq): fix a link"
git push -u origin docs/fix-a-link       # 3. the branch on GitHub
gh pr create --fill                      # 4. the pull request ("Closes #12" in its text): CI starts
gh pr merge --merge --delete-branch      # 5. once CI is green: merge, delete the branch
git switch main && git pull              # 6. main, with the merge
```

- `git push` to `main` is refused, for the owner too: a commit made on `main` by mistake moves to a branch with
  `git switch -c <branch>`.
- **CI** is the last job of [`ci.yml`](.github/workflows/ci.yml): it passes when every other job of the run passed,
  and it is the only required check. The other jobs can be renamed or split freely; the tests check that the
  ruleset and the workflow still name the same job, and that the workflow runs on every pull request.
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
- The merge methods and the deletion of merged branches are settings of the repository, kept on GitHub only:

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

## Releases (maintainers)

1. Move the **Unreleased** entries of `CHANGELOG.md` under a new version heading with today's date.
2. Set `VERSION` in the script, and the version badge and the status line in every README (`README.md`,
   `README.ru.md`, `README.fr.md`).
3. Run the full matrix of [docs/TESTING.md](docs/TESTING.md) and add a line to its verification log.
4. Commit as `🚀 chore(release): vX.Y.Z`, tag `vX.Y.Z`, push with tags.
5. Create the GitHub release from the tag with the changelog section as notes.
6. Update the script on TradingView as described in [docs/PUBLISHING.md](docs/PUBLISHING.md).
7. Retake the screenshots if the release changes how the chart looks.

## License

By contributing you agree that your contribution is licensed under the
[Mozilla Public License 2.0](LICENSE).
