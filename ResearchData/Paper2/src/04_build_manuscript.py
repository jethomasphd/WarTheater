#!/usr/bin/env python3
"""
Step 4 — build the manuscript from the analysis outputs, so the text cannot
drift from the results.

  manuscript/paper2_manuscript.template.md   (the prose; numbers are {{keys}})
    + output/numbers/*.json                  (every number, as an exact string)
    + output/tables/*.csv                    (every table)
    = manuscript/paper2_manuscript.md        (the paper, Markdown)
    = manuscript/paper2_manuscript.docx      (the paper, Word; needs pandoc)

The build fails if a {{key}} has no value, a key is defined twice, or a
table is missing. It also prints any computed number the text does not use,
as a completeness check.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd

from common import MANUSCRIPT, NUM_DIR, PAPER_DIR, TAB_DIR

TEMPLATE = MANUSCRIPT.with_name("paper2_manuscript.template.md")
DOCX = MANUSCRIPT.with_suffix(".docx")
TOKEN = re.compile(r"\{\{([A-Za-z0-9_:]+)\}\}")


def load_numbers() -> dict:
    numbers = {}
    for f in sorted(NUM_DIR.glob("*.json")):
        for k, v in json.loads(f.read_text()).items():
            if k in numbers:
                raise SystemExit(f"number key '{k}' defined twice ({f.name})")
            numbers[k] = v
    return numbers


def md_table(name: str) -> str:
    """CSV -> pipe table. Dash counts set relative column widths in Word."""
    path = TAB_DIR / f"{name}.csv"
    if not path.exists():
        raise SystemExit(f"table {name} not found — run the analysis scripts first")
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    esc = lambda s: str(s).replace("|", "\\|")
    # width ~ longest cell or longest header word, clipped so short columns
    # (days, numbers) never wrap and long text columns do not dominate
    widths = [max(10, min(34, max(max(len(t) for t in c.split()),
                                 *(len(x) for x in df[c])))) for c in df.columns]
    numeric = [bool(df[c].str.match(r"^[−+\-]?[\d,.]+%?$|^[\d,]+ \(").all())
               for c in df.columns]
    head = "| " + " | ".join(esc(c) for c in df.columns) + " |"
    rule = "|" + "|".join(("-" * (w - 1) + ":") if num else ("-" * w)
                          for w, num in zip(widths, numeric)) + "|"
    body = ["| " + " | ".join(esc(x) for x in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join([head, rule, *body])


def word_count(md: str) -> int:
    """Main text: Introduction through Conclusion, excluding tables, table
    notes, figure lines and headings."""
    start, end = md.index("# 1. Introduction"), md.index("# Declarations")
    words = 0
    for line in md[start:end].splitlines():
        s = line.strip()
        if not s or s.startswith(("|", "#", "![", "*Note.", "**Table")):
            continue
        words += len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,:%–\-]*", s))
    return words


def render() -> str:
    numbers = load_numbers()
    text = TEMPLATE.read_text()
    used = set()

    def sub(m):
        key = m.group(1)
        if key.startswith("TABLE:"):
            return md_table(key.split(":", 1)[1])
        if key == "WORDCOUNT":
            return "{{WORDCOUNT}}"
        if key not in numbers:
            raise SystemExit(f"manuscript uses {{{{{key}}}}} but no script computes it")
        used.add(key)
        return numbers[key]

    out = TOKEN.sub(sub, text)
    out = out.replace("{{WORDCOUNT}}", f"{word_count(out):,}")
    assert "{{" not in out, "unresolved placeholder"
    unused = sorted(set(numbers) - used)
    print(f"  {len(used)} numbers inserted into the text; "
          f"{len(unused)} computed but not quoted: {', '.join(unused) or '-'}")
    header = ("<!-- GENERATED FILE — do not edit. Edit paper2_manuscript.template.md "
              "and run `bash run_all.sh`. -->\n")
    return out + "\n" + header


def build_docx() -> None:
    if shutil.which("pandoc") is None:
        print("  pandoc not found — skipped .docx (the .md is complete)")
        return
    tmp = tempfile.mkdtemp()
    ref = Path(tmp) / "reference.docx"       # style sheet, rebuilt each run
    subprocess.run(["python3", "make_reference_docx.py", str(ref)],
                   cwd=PAPER_DIR / "src", check=True)
    subprocess.run(["pandoc", MANUSCRIPT.name, "-o", DOCX.name,
                    "--reference-doc", str(ref), "--resource-path", ".",
                    "--from", "markdown+pipe_tables+superscript",
                    "--columns", "60"],
                   cwd=MANUSCRIPT.parent, check=True)
    subprocess.run(["python3", "polish_docx.py", str(DOCX)],
                   cwd=PAPER_DIR / "src", check=True)
    shutil.rmtree(tmp)
    print(f"  wrote manuscript/{DOCX.name}")
    build_pdf()


def build_pdf() -> None:
    """SSRN takes PDF uploads. Render the .docx with LibreOffice if present.
    (The PDF embeds a creation date, so unlike the other outputs it is not
    byte-identical between runs; its content is.)"""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if soffice is None:
        print("  LibreOffice not found — skipped .pdf (open the .docx and save as PDF)")
        return
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir",
                    str(MANUSCRIPT.parent), str(DOCX)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"  wrote manuscript/{DOCX.with_suffix('.pdf').name}")


def write_ssrn_form(md: str) -> None:
    """docs/SSRN_FORM.md: the plain-text fields the SSRN upload form asks for,
    cut from the rendered manuscript so they always match the paper."""
    title = re.search(r'^title: "(.*)"$', md, re.M).group(1)
    ab = md[md.index("# Abstract") + len("# Abstract"):md.index("**Keywords:**")]
    ab = re.sub(r"\*\*(.+?)\*\*", r"\1", ab).strip()
    kw = re.search(r"\*\*Keywords:\*\* (.*)", md).group(1)
    jel = re.search(r"\*\*JEL classification:\*\* (.*)", md).group(1)
    form = f"""# SSRN submission form — copy and paste

Generated by `bash run_all.sh` from the manuscript; do not edit by hand.

**Title**

{title}

**Authors (in order) and affiliation**

1. Eugene Osei Mensah, BSN, RN — IranWar.ai Working Group
2. Prakhar Sharma, PhD — IranWar.ai Working Group
3. Aigerim Alpysbekova, MPH, PhD(c) — IranWar.ai Working Group
4. Jacob E. Thomas, MA, PhD — IranWar.ai Working Group (senior and corresponding author)

**Abstract** ({len(ab):,} characters)

{ab}

**Keywords**

{kw.rstrip('.')}

**JEL classification**

{jel.rstrip('.')} — F51 International Conflicts; H56 National Security and War;
I18 Government Policy, Regulation and Public Health; D83 Search, Learning, Information
and Knowledge.

**Upload file**

`manuscript/paper2_manuscript.pdf`

**Suggested SSRN networks / eJournals**

Health Economics Network; Political Science Network (international relations / conflict);
Information Systems and eBusiness Network (information integrity, AI).
"""
    (PAPER_DIR / "docs" / "SSRN_FORM.md").write_text(form)
    print("  wrote docs/SSRN_FORM.md")


def main() -> None:
    md = render()
    MANUSCRIPT.write_text(md)
    print(f"  wrote manuscript/{MANUSCRIPT.name} ({word_count(md):,} words of main text)")
    write_ssrn_form(md)
    if "--no-docx" not in sys.argv:
        build_docx()


if __name__ == "__main__":
    main()
