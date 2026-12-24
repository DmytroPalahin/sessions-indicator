#!/usr/bin/env python3
"""Static checks for the indicator source.

Pine Script can only be compiled by TradingView, so this script cannot prove that the code compiles.
It catches what can be caught offline: the mistakes that are cheap to make and that TradingView
reports as errors or warnings, plus the conventions of this repository.

Usage:
    python3 tools/check.py
    uv run tools/check.py

Exit code 0 means every check passed. Only the Python standard library is used.
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "src" / "custom_sessions_indicator.pine"
# README.md comes first: the translations are compared with it.
README_FILES = (ROOT / "README.md", ROOT / "README.ru.md", ROOT / "README.fr.md")
CHANGELOG = ROOT / "CHANGELOG.md"
DOC_GLOBS = ("*.md", "docs/*.md", ".github/*.md")
# A Markdown link or picture, or an HTML src / href attribute.
DOC_LINK = re.compile(r"\]\(([^)\s]+)\)|\b(?:src|href)=\"([^\"]+)\"")
# A Markdown heading, and a fenced code block: there "#" starts a comment, not a heading.
DOC_HEADING = re.compile(r"^#{1,6} +(.+?) *$", flags=re.MULTILINE)
DOC_CODE_BLOCK = re.compile(r"^```.*?^```", flags=re.MULTILINE | re.DOTALL)
# a link definition at the end of the changelog: [4.5.0]: https://…
CHANGELOG_LINK = re.compile(r"^\[([^\]]+)\]: (\S+)$", flags=re.MULTILINE)

LICENSE_LINE = (
    "// This Pine Script® code is subject to the terms of the Mozilla Public License 2.0 "
    "at https://mozilla.org/MPL/2.0/"
)
TITLE_MAX = 64  # the longest title a TradingView publication takes
SHORT_TITLE_MAX = 10  # TradingView warns above this (SHORT_TITLE_TOO_LONG)
PLOT_LIMIT = 64  # maximum number of plot-like outputs of one script
PROBLEMS_SHOWN = 20  # a failed check prints this many problems, then a count
PLOT_CALLS = (
    "plot",
    "bgcolor",
    "plotshape",
    "plotchar",
    "plotarrow",
    "hline",
    "fill",
    "barcolor",
    "alertcondition",
)

BRACKETS = {"(": ")", "[": "]", "{": "}"}

# Names of built-in Pine methods. A user function with one of these names is an overload of the built-in.
BUILTIN_METHODS = frozenset(
    [
        "abs",
        "avg",
        "binary_search",
        "clear",
        "concat",
        "contains",
        "copy",
        "covariance",
        "delete",
        "every",
        "fill",
        "first",
        "get",
        "includes",
        "indexof",
        "insert",
        "join",
        "keys",
        "last",
        "lastindexof",
        "max",
        "median",
        "min",
        "mode",
        "percentrank",
        "pop",
        "push",
        "put",
        "put_all",
        "range",
        "remove",
        "reverse",
        "set",
        "shift",
        "size",
        "slice",
        "some",
        "sort",
        "sort_indices",
        "standardize",
        "stdev",
        "sum",
        "unshift",
        "values",
        "variance",
    ]
)


def say(text: str = "") -> None:
    """Writes one line to standard output."""
    sys.stdout.write(text + "\n")


class Report:
    """Collects failures and prints one line per check."""

    def __init__(self) -> None:
        self.failures: list[str] = []
        self.passed = 0

    def check(self, name: str, problems: list[str]) -> None:
        if problems:
            say(f"FAIL  {name}")
            for problem in problems[:PROBLEMS_SHOWN]:
                say(f"        {problem}")
            if len(problems) > PROBLEMS_SHOWN:
                say(f"        ... and {len(problems) - PROBLEMS_SHOWN} more")
            self.failures.append(name)
        else:
            say(f"ok    {name}")
            self.passed += 1


def strip_code(line: str) -> str:
    """Returns the line with string contents blanked and the trailing comment removed."""
    out: list[str] = []
    quote = ""
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\":
                out.append("  ")
                i += 2
                continue
            if ch == quote:
                quote = ""
                out.append(ch)
            else:
                out.append(" ")
        elif ch in "\"'":
            quote = ch
            out.append(ch)
        elif line.startswith("//", i):
            break
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def check_header(lines: list[str]) -> list[str]:
    problems = []
    if not lines or lines[0] != LICENSE_LINE:
        problems.append("line 1 must be the MPL-2.0 license notice")
    if not lines[1:] or not lines[1].startswith("// ©"):
        problems.append("line 2 must be the copyright notice (// © ...)")
    version_at = next(
        (n for n, text in enumerate(lines) if text.startswith("//@version=")), None
    )
    indicator_at = next(
        (n for n, text in enumerate(lines) if text.startswith("indicator(")), None
    )
    if version_at is None or lines[version_at] != "//@version=6":
        problems.append("the script must declare //@version=6")
    if indicator_at is None:
        problems.append("the script must call indicator()")
    elif version_at is not None and indicator_at < version_at:
        problems.append("//@version=6 must come before indicator()")
    return problems


def check_titles(lines: list[str]) -> list[str]:
    problems = []
    call = next((text for text in lines if text.startswith("indicator(")), "")
    strings = re.findall(r'"([^"]*)"', call)
    if not strings[1:]:
        return ["indicator() must have a title and a short title"]
    title, short_title = strings[0], strings[1]
    if len(title) > TITLE_MAX:
        problems.append(
            f'title "{title}" is {len(title)} characters, the limit is {TITLE_MAX}'
        )
    if not title.isascii():
        problems.append(f'title "{title}" must be plain ASCII')
    if len(short_title) > SHORT_TITLE_MAX:
        problems.append(
            f'short title "{short_title}" is {len(short_title)} characters, the limit is {SHORT_TITLE_MAX}'
        )
    return problems


def check_whitespace(raw: str, lines: list[str]) -> list[str]:
    problems = []
    if "\r" in raw:
        problems.append("the file must use LF line endings")
    if not raw.endswith("\n"):
        problems.append("the file must end with a newline")
    for number, text in enumerate(lines, 1):
        if "\t" in text:
            problems.append(f"line {number}: tab character")
        if text != text.rstrip():
            problems.append(f"line {number}: trailing whitespace")
    return problems


def check_indentation(lines: list[str]) -> list[str]:
    problems = []
    for number, text in enumerate(lines, 1):
        if not text.strip():
            continue
        indent = len(text) - len(text.lstrip(" "))
        if indent % 4:
            problems.append(
                f"line {number}: indentation of {indent} spaces (use multiples of 4, do not wrap lines)"
            )
    return problems


def check_brackets(lines: list[str]) -> list[str]:
    problems = []
    for number, text in enumerate(lines, 1):
        stack: list[str] = []
        for ch in strip_code(text):
            if ch in BRACKETS:
                stack.append(BRACKETS[ch])
            elif ch in BRACKETS.values() and (not stack or stack.pop() != ch):
                problems.append(f"line {number}: unexpected '{ch}'")
                stack = []
                break
        if stack:
            problems.append(
                f"line {number}: missing '{stack[-1]}' (lines are not wrapped in this project)"
            )
    return problems


def check_regions(lines: list[str]) -> list[str]:
    problems = []
    open_at = 0
    for number, text in enumerate(lines, 1):
        if text.startswith("//#region"):
            if open_at:
                problems.append(
                    f"line {number}: region opened inside the region of line {open_at}"
                )
            open_at = number
        elif text.startswith("//#endregion"):
            if not open_at:
                problems.append(f"line {number}: //#endregion without //#region")
            open_at = 0
    if open_at:
        problems.append(f"line {open_at}: region is never closed")
    return problems


def check_inline_inputs(lines: list[str]) -> list[str]:
    """In an inline row only the first input may have a title (TradingView warning CW10026)."""
    rows: dict[tuple[str, str], list[tuple[int, str]]] = defaultdict(list)
    pattern = re.compile(r"=\s*input\.\w+\(\s*[^,]+,\s*\"([^\"]*)\"")
    for number, text in enumerate(lines, 1):
        code = text.split("//")[0] if text.lstrip().startswith("//") else text
        match = pattern.search(code)
        inline = re.search(r'inline\s*=\s*"([^"]*)"', code)
        group = re.search(r"group\s*=\s*(\w+)", code)
        if match and inline:
            rows[(group.group(1) if group else "", inline.group(1))].append(
                (number, match.group(1))
            )
    problems = []
    for (_group, inline), members in rows.items():
        for number, title in members[1:]:
            if title:
                problems.append(
                    f'line {number}: input "{title}" is not first in inline row "{inline}" and must have an empty title'
                )
    return problems


def check_input_display(lines: list[str]) -> list[str]:
    """TradingView prints the value of an input after the name of the indicator unless the input says no.

    Switches and colours are never printed, so they need nothing.
    """
    problems = []
    for number, text in enumerate(lines, 1):
        match = re.match(r"\w+\s+(\w+)\s*=\s*input\.(\w+)\(", text)
        if not match or match.group(2) in {"bool", "color"}:
            continue
        if not re.search(r"\bdisplay\s*=\s*display\.none\b", strip_code(text)):
            problems.append(
                f"line {number}: input '{match.group(1)}' prints its value in the status line (add display = display.none)"
            )
    return problems


def check_unique_names(lines: list[str]) -> list[str]:
    """An overloaded function may not read global variables (TradingView error CE10182)."""
    seen: dict[str, int] = {}
    problems = []
    for number, text in enumerate(lines, 1):
        match = re.match(r"(?:method\s+)?(\w+)\(.*\)\s*=>", text)
        if not match:
            continue
        name = match.group(1)
        if name in seen:
            problems.append(
                f"line {number}: '{name}' is already defined on line {seen[name]} (overloads cannot read globals)"
            )
        elif name in BUILTIN_METHODS:
            problems.append(
                f"line {number}: '{name}' is the name of a built-in method, which makes this an overload"
            )
        seen.setdefault(name, number)
    return problems


def check_plot_budget(lines: list[str]) -> list[str]:
    count = 0
    for text in lines:
        code = strip_code(text).lstrip()
        if any(code.startswith(name + "(") for name in PLOT_CALLS):
            count += 1
    if count > PLOT_LIMIT:
        return [f"{count} plot-like calls, the limit is {PLOT_LIMIT}"]
    return []


def changelog_link_problems(text: str, headings: list[str]) -> list[str]:
    """Headings of the changelog without a link, and an [Unreleased] link that starts at an older version."""
    links = dict(CHANGELOG_LINK.findall(text))
    problems = [
        f"CHANGELOG.md: the heading [{name}] has no link at the end of the file"
        for name in headings
        if name not in links
    ]
    released = [name for name in headings if name != "Unreleased"]
    unreleased = links.get("Unreleased")
    if unreleased and released and not unreleased.endswith(f"/v{released[0]}...HEAD"):
        problems.append(
            f"CHANGELOG.md: the link of [Unreleased] must compare v{released[0]} with HEAD"
        )
    return problems


def check_version(lines: list[str]) -> list[str]:
    problems = []
    declared = next(
        (
            re.search(r'"(\d+\.\d+\.\d+)"', text)
            for text in lines
            if text.startswith("const string VERSION")
        ),
        None,
    )
    if not declared:
        return ['the script must declare: const string VERSION = "X.Y.Z"']
    version = declared.group(1)
    problems.extend(
        f"{readme.name}: the version badge does not show {version}"
        for readme in README_FILES
        if readme.exists()
        and f"version-{version}-" not in readme.read_text(encoding="utf-8")
    )
    if CHANGELOG.exists():
        changelog = CHANGELOG.read_text(encoding="utf-8")
        headings = re.findall(r"^## \[([^\]]+)\]", changelog, flags=re.MULTILINE)
        if not headings:
            problems.append("CHANGELOG.md has no version headings")
        elif version not in headings and headings[0] != "Unreleased":
            problems.append(f"CHANGELOG.md has no entry for {version}")
        problems.extend(changelog_link_problems(changelog, headings))
    else:
        problems.append("CHANGELOG.md is missing")
    return problems


def heading_anchor(heading: str) -> str:
    """Anchor GitHub gives a heading: lower case, hyphens for spaces, no punctuation.

    A circled number counts as punctuation: '## ⑩ Dashboard' is '#-dashboard'.
    """
    text = re.sub(r"\]\([^)]*\)", "]", heading.lower())  # a link keeps its text only
    kept = (
        char
        for char in text
        if char in " -_"
        or unicodedata.category(char)[0] in "LM"
        or unicodedata.category(char) == "Nd"
    )
    return "".join(kept).replace(" ", "-")


def doc_anchors(text: str) -> set[str]:
    """Anchors of the headings of a Markdown text; a repeated heading gets -1, -2..."""
    found: set[str] = set()
    for heading in DOC_HEADING.findall(DOC_CODE_BLOCK.sub("", text)):
        base = heading_anchor(heading)
        name = base
        number = 0
        while name in found:
            number += 1
            name = f"{base}-{number}"
        found.add(name)
    return found


def check_doc_links() -> list[str]:
    """Every relative link and picture in the Markdown files must point at a file of the repository,
    and a link to a heading of a Markdown file must find that heading."""
    problems = []
    anchors: dict[Path, set[str]] = {}
    for pattern in DOC_GLOBS:
        for doc in sorted(ROOT.glob(pattern)):
            text = doc.read_text(encoding="utf-8")
            for match in DOC_LINK.finditer(text):
                target = match.group(1) or match.group(2)
                if re.match(r"[a-z][a-z0-9+.-]*:", target):
                    continue  # an absolute URL
                path, _, fragment = target.partition("#")
                file = doc.parent / path if path else doc
                line = text.count("\n", 0, match.start()) + 1
                where = f"{doc.relative_to(ROOT)}:{line}"
                if not file.exists():
                    problems.append(f"{where}: link target not found: {target}")
                elif fragment and file.suffix == ".md":
                    if file not in anchors:
                        anchors[file] = doc_anchors(file.read_text(encoding="utf-8"))
                    if unquote(fragment) not in anchors[file]:
                        problems.append(f"{where}: no heading for the anchor: {target}")
    return problems


def readme_outline(text: str) -> tuple[int, set[str]]:
    """Number of sections of a README and its local link targets, without the links between READMEs."""
    sections = len(re.findall(r"^## ", text, flags=re.MULTILINE))
    targets = {
        (match.group(1) or match.group(2)).split("#", 1)[0]
        for match in DOC_LINK.finditer(text)
    }
    local = {
        target
        for target in targets
        if target
        and not re.match(r"[a-z][a-z0-9+.-]*:", target)
        and not re.fullmatch(r"README(\.\w+)?\.md", target)
    }
    return sections, local


def check_translations() -> list[str]:
    """Every translated README must have the sections, pictures and local links of README.md."""
    base = README_FILES[0]
    if not base.exists():
        return [f"{base.name} is missing"]
    sections, targets = readme_outline(base.read_text(encoding="utf-8"))
    problems = []
    for readme in README_FILES[1:]:
        if not readme.exists():
            problems.append(f"{readme.name} is missing")
            continue
        own_sections, own_targets = readme_outline(readme.read_text(encoding="utf-8"))
        if own_sections != sections:
            problems.append(
                f"{readme.name}: {own_sections} sections, {base.name} has {sections}"
            )
        problems.extend(
            f"{readme.name}: no link to {target}, which {base.name} has"
            for target in sorted(targets - own_targets)
        )
        problems.extend(
            f"{readme.name}: links to {target}, which {base.name} does not"
            for target in sorted(own_targets - targets)
        )
    return problems


def main() -> int:
    if not SOURCE.exists():
        say(f"FAIL  source file not found: {SOURCE}")
        return 1
    raw = SOURCE.read_bytes().decode("utf-8")
    lines = raw.split("\n")
    if lines and lines[-1] == "":
        lines.pop()

    report = Report()
    report.check(
        "header: license, copyright, //@version=6, indicator()", check_header(lines)
    )
    report.check(
        "titles: title and short title within the TradingView limits",
        check_titles(lines),
    )
    report.check(
        "whitespace: LF endings, no tabs, no trailing spaces",
        check_whitespace(raw, lines),
    )
    report.check(
        "indentation: multiples of four, no wrapped lines", check_indentation(lines)
    )
    report.check("brackets: balanced on every line", check_brackets(lines))
    report.check("regions: every //#region is closed", check_regions(lines))
    report.check("inputs: inline rows have one title", check_inline_inputs(lines))
    report.check(
        "inputs: no value is printed in the status line", check_input_display(lines)
    )
    report.check(
        "names: every function and method has its own name", check_unique_names(lines)
    )
    report.check("plots: within the limit of plot-like calls", check_plot_budget(lines))
    report.check(
        "version: script, README badges and changelog agree", check_version(lines)
    )
    report.check(
        "docs: local links, pictures and links to headings resolve", check_doc_links()
    )
    report.check(
        "translations: every README has the sections and links of README.md",
        check_translations(),
    )

    say()
    if report.failures:
        say(f"{len(report.failures)} check(s) failed, {report.passed} passed.")
        return 1
    say(f"All {report.passed} checks passed ({len(lines)} lines).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
