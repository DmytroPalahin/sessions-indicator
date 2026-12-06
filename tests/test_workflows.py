"""The workflows of .github/workflows/ keep promises that no run of CI checks.

An action called by tag runs whatever commit the tag points to that day: every action
is pinned to a commit, with its version in a comment for the reader and for Dependabot.

The Release job only runs on a version tag, so a mistake in it would first show on the
day of a release: it must wait for every check, be the only job that can write, and
link the page of the indicator that the README links.
"""

from pathlib import Path
import re

ROOT: Path = Path(__file__).resolve().parent.parent
WORKFLOWS: list[Path] = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
CI: Path = ROOT / ".github" / "workflows" / "ci.yml"
USES: re.Pattern[str] = re.compile(
    r"\s*(?:- )?uses: (?P<action>\S+)@(?P<ref>\S+?)(?: # (?P<version>\S+))?"
)


def actions_of(workflow: Path) -> list[re.Match[str]]:
    """Each `uses:` line of a workflow: the action, what it is pinned to, its comment."""
    lines: list[str] = workflow.read_text(encoding="utf-8").splitlines()
    called: list[str] = [line for line in lines if re.match(r"\s*(- )?uses:", line)]
    found: list[re.Match[str]] = [
        match for line in called if (match := USES.fullmatch(line))
    ]
    assert len(found) == len(called), f"{workflow.name}: a `uses:` line was not read"
    return found


def job(name: str) -> str:
    """The lines of one job of ci.yml, without the line of its name."""
    found: re.Match[str] | None = re.search(
        rf"^  {name}:\n((?:    .*\n|\n)+)",
        CI.read_text(encoding="utf-8"),
        flags=re.MULTILINE,
    )
    assert found, f"ci.yml has no job '{name}'"
    return found.group(1)


def needs(name: str) -> list[str]:
    """The jobs a job of ci.yml waits for."""
    found: re.Match[str] | None = re.search(
        r"^    needs: \[([^\]]*)\]", job(name), flags=re.MULTILINE
    )
    assert found, f"the job '{name}' of ci.yml has no `needs: [...]` line"
    return sorted(part.strip() for part in found.group(1).split(","))


def test_every_action_is_pinned_to_a_commit() -> None:
    assert WORKFLOWS, "no workflow found in .github/workflows/"
    for workflow in WORKFLOWS:
        actions: list[re.Match[str]] = actions_of(workflow)
        assert actions, f"{workflow.name} calls no action"
        for used in actions:
            where: str = f"{workflow.name}: {used['action']}"
            assert re.fullmatch(r"[0-9a-f]{40}", used["ref"]), (
                f"{where} is pinned to '{used['ref']}', not to a commit hash"
            )
            assert re.fullmatch(r"v?\d+(\.\d+)*", used["version"] or ""), (
                f"{where} has no version in a comment after its hash"
            )


def test_the_release_waits_for_every_job_that_ci_waits_for() -> None:
    assert needs("ci"), "the CI job waits for no job"
    assert needs("release") == needs("ci")
    assert "if: startsWith(github.ref, 'refs/tags/v')" in job("release")


def test_only_the_release_job_can_write() -> None:
    text: str = CI.read_text(encoding="utf-8")
    assert re.search(r"^permissions:\n  contents: read\n", text, flags=re.MULTILINE), (
        "ci.yml must start from `permissions: contents: read`"
    )
    assert text.count(": write") == 1, "one job only may ask for a write permission"
    assert "      contents: write" in job("release")


def test_the_release_links_the_page_that_the_readme_links() -> None:
    found: re.Match[str] | None = re.search(
        r"^      TRADINGVIEW: (\S+)$", job("release"), flags=re.MULTILINE
    )
    assert found, "the Release job has no TRADINGVIEW line"
    readme: str = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"]({found.group(1)})" in readme, (
        "README.md does not link the TradingView page of the Release job"
    )
