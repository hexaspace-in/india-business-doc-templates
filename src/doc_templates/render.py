"""Fill {placeholder} templates and convert to HTML."""
import re
from importlib import resources
from typing import Dict, List

PH_RE = re.compile(r"\{([a-z_]+)\}")


class MissingFields(KeyError):
    """Raised when values are missing; .fields lists them."""
    def __init__(self, fields: List[str]):
        super().__init__(", ".join(fields))
        self.fields = fields


def list_templates() -> List[str]:
    return sorted(p.name[:-3] for p in resources.files(__package__).joinpath("templates").iterdir() if p.name.endswith(".md"))


def load(name: str) -> str:
    return resources.files(__package__).joinpath("templates", f"{name}.md").read_text(encoding="utf-8")


def placeholders(text: str) -> List[str]:
    """Placeholders in order of first appearance."""
    seen: List[str] = []
    for m in PH_RE.finditer(text):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    return seen


def fill(text: str, values: Dict[str, object], strict: bool = True, blank: str = "________") -> str:
    """Replace {name} with values. strict=True raises MissingFields; otherwise gaps become a blank line to fill by hand."""
    missing = [p for p in placeholders(text) if values.get(p) in (None, "")]
    if missing and strict:
        raise MissingFields(missing)
    return PH_RE.sub(lambda m: str(values.get(m.group(1))) if values.get(m.group(1)) not in (None, "") else blank, text)


def render(name: str, values: Dict[str, object], strict: bool = True) -> str:
    return fill(load(name), values, strict=strict)


def to_html(markdown_text: str, title: str = "") -> str:
    """Minimal Markdown to printable HTML (headings, bold, tables, lists, paragraphs). Use a full Markdown library for more."""
    import html
    out, table, lst = [], [], False

    def inline(s: str) -> str:
        return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(s))

    def flush_table():
        nonlocal table
        if table:
            rows = [r for r in table if not re.fullmatch(r"\|[\s\-|:]+\|", r)]
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
            out.append("<table>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in cells) + "</table>")
            table = []

    for line in markdown_text.splitlines():
        if line.startswith("|"):
            table.append(line)
            continue
        flush_table()
        if lst and not line.startswith("- "):
            out.append("</ul>"); lst = False
        if line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("- "):
            if not lst:
                out.append("<ul>"); lst = True
            out.append(f"<li>{inline(line[2:])}</li>")
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
    flush_table()
    if lst:
        out.append("</ul>")
    css = "body{font-family:system-ui,sans-serif;max-width:760px;margin:40px auto;line-height:1.5}table{border-collapse:collapse}td{border:1px solid #ccc;padding:4px 8px}"
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title><style>{css}</style></head><body>{''.join(out)}</body></html>"
