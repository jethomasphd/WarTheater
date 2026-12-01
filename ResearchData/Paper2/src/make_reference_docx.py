#!/usr/bin/env python3
"""
Create the Word style sheet (reference.docx) that pandoc uses for the
manuscript: Times New Roman 11 pt body at 1.5 line spacing, sans-serif
headings, A4/Letter-neutral 2.5 cm margins. Run by 04_build_manuscript.py.

usage: python3 make_reference_docx.py OUT.docx
"""
import subprocess
import sys

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.shared import Cm, Pt, RGBColor

out = sys.argv[1]
subprocess.run(["pandoc", "-o", out, "--print-default-data-file", "reference.docx"],
               check=True)

doc = Document(out)
INK = RGBColor(0x1F, 0x1F, 0x1F)
ACCENT = RGBColor(0x1A, 0x3D, 0x5C)


def style(name, font="Times New Roman", size=11, bold=None, italic=None,
          color=INK, before=0, after=6, spacing=1.5, keep_next=None):
    st = next(x for x in doc.styles if x.name == name)
    st.font.name = font
    rpr = st.element.get_or_add_rPr()
    rfonts = rpr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts")
    if rfonts is not None:
        for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(f"{{http://schemas.openxmlformats.org/wordprocessingml/2006/main}}{attr}", font)
    st.font.size = Pt(size)
    st.font.color.rgb = color
    if bold is not None:
        st.font.bold = bold
    if italic is not None:
        st.font.italic = italic
    pf = st.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = spacing
    if keep_next is not None:
        pf.keep_with_next = keep_next
    return st


for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
    style(name)
style("Compact", after=2)
style("Title", font="Arial", size=16, bold=True, color=ACCENT, after=12, spacing=1.15)
style("Heading 1", font="Arial", size=13, bold=True, color=ACCENT, before=18, after=6,
      spacing=1.15, keep_next=True)
style("Heading 2", font="Arial", size=11.5, bold=True, color=ACCENT, before=12, after=4,
      spacing=1.15, keep_next=True)
style("Heading 3", font="Arial", size=11, bold=True, italic=False, color=INK, before=8,
      after=3, spacing=1.15, keep_next=True)
style("Block Text", font="Arial", size=10, after=4, spacing=1.25)
style("Image Caption", font="Arial", size=9, italic=False, after=12, spacing=1.2)
style("Captioned Figure", spacing=1.0, after=2, keep_next=True)

for section in doc.sections:
    section.top_margin = section.bottom_margin = Cm(2.5)
    section.left_margin = section.right_margin = Cm(2.5)

doc.save(out)
