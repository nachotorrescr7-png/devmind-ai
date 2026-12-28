"""Dependency-free checks for common Python project issues."""

from __future__ import annotations

import ast
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True, order=True)
class Finding:
    path: str
    line: int
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: [{self.code}] {self.message}"


SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "env", "__pycache__",
    ".mypy_cache", ".pytest_cache", "build", "dist", "node_modules",
}


def _python_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        if root.suffix == ".py":
            yield root
        return
    for path in root.rglob("*.py"):
        if not any(part in SKIP_DIRS for part in path.parts):
            yield path


def scan_file(path: Path, display_path: str, max_line_length: int = 100) -> list[Finding]:
    findings: list[Finding] = []
    try:
        source = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [Finding(display_path, 1, "READ", f"Could not read file: {exc}")]

    lines = source.splitlines()
    for number, line in enumerate(lines, start=1):
        if len(line) > max_line_length:
            findings.append(Finding(
                display_path, number, "LONG-LINE",
                f"Line has {len(line)} characters (limit: {max_line_length}).",
            ))
        stripped = line.lstrip()
        if stripped.startswith("#") and any(
            marker in stripped.upper() for marker in ("TODO", "FIXME", "XXX")
        ):
            marker = next(
                item for item in ("TODO", "FIXME", "XXX")
                if item in stripped.upper()
            )
            findings.append(Finding(
                display_path, number, marker,
                stripped.lstrip("# ").strip(),
            ))

    try:
        tree = ast.parse(source, filename=display_path)
    except SyntaxError as exc:
        findings.append(Finding(
            display_path, exc.lineno or 1, "SYNTAX",
            exc.msg,
        ))
        return findings

    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"eval", "exec"}:
                findings.append(Finding(
                    display_path, node.lineno, "DYNAMIC-EXEC",
                    f"Use of {node.func.id}() can execute dynamically supplied code; review carefully.",
                ))
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            findings.append(Finding(
                display_path, node.lineno, "BARE-EXCEPT",
                "Bare except catches nearly every exception; catch specific exceptions where possible.",
            ))

    return findings


def scan_path(path: str | Path, max_line_length: int = 100) -> list[Finding]:
    """Scan a Python file or directory and return sorted findings."""
    root = Path(path).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Path does not exist: {root}")
    if not root.is_file() and not root.is_dir():
        raise ValueError(f"Path is not a regular file or directory: {root}")
    if max_line_length < 1:
        raise ValueError("max_line_length must be greater than zero")

    findings: list[Finding] = []
    for file_path in _python_files(root):
        if root.is_dir():
            display = file_path.relative_to(root).as_posix()
        else:
            display = file_path.name
        findings.extend(scan_file(file_path, display, max_line_length))
    return sorted(findings)
