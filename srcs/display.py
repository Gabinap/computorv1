"""Verbose mode: intermediate steps, with ANSI colors on a terminal."""
from .poly import format_number

CODES = {
    "title": "1;35",
    "label": "36",
    "value": "33",
    "ok": "1;32",
    "dim": "2",
    "bold": "1",
}


class Mode:
    verbose = False
    color = False


def paint(text: str, kind: str) -> str:
    """Wrap `text` in the ANSI code of `kind` when colors are enabled."""
    if not Mode.color:
        return text
    return f"\033[{CODES[kind]}m{text}\033[0m"


def val(x: float) -> str:
    """A number, formatted and highlighted."""
    return paint(format_number(x, True), "value")


def sign(x: float) -> str:
    return paint("+" if x > 0 else "-", "bold")


def section(title: str) -> None:
    if Mode.verbose:
        print(paint(f"── {title}", "title"))


def step(label: str, detail: str = "") -> None:
    if Mode.verbose:
        print(f"   {paint(label, 'label')} {detail}".rstrip())


def note(text: str) -> None:
    if Mode.verbose:
        print("   " + paint(text, "dim"))
