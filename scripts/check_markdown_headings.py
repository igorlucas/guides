#!/usr/bin/env python3

from pathlib import Path
import re
import sys


HEADING_PATTERN = re.compile(r"^(#{1,6})\s+\S")
FENCE_PATTERN = re.compile(r"^\s*(`{3,}|~{3,})")


def check_file(path: Path) -> list[str]:
    headings: list[tuple[int, int, str]] = []
    in_fence = False

    for line_number, line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        if FENCE_PATTERN.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        match = HEADING_PATTERN.match(line)
        if match:
            headings.append((len(match.group(1)), line_number, line))

    errors: list[str] = []
    h1_count = sum(level == 1 for level, _, _ in headings)
    if h1_count != 1:
        errors.append(f"{path}: esperado 1 título H1, encontrado {h1_count}")

    if headings and headings[0][0] != 1:
        errors.append(
            f"{path}:{headings[0][1]}: o primeiro título deve ser H1"
        )

    for (previous_level, _, _), (level, line_number, _) in zip(
        headings, headings[1:]
    ):
        if level > previous_level + 1:
            errors.append(
                f"{path}:{line_number}: salto de H{previous_level} para H{level}"
            )

    return errors


def main() -> int:
    markdown_files = sorted(
        path
        for path in Path(".").rglob("*.md")
        if ".git" not in path.parts
    )
    errors = [
        error
        for path in markdown_files
        for error in check_file(path)
    ]

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(f"Hierarquia de títulos válida em {len(markdown_files)} documentos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
