# /// script
# requires-python = ">=3.11"
# dependencies = ["python-docx", "openpyxl", "reportlab"]
# ///

import pathlib, re
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib import colors

BASE = pathlib.Path(__file__).parent

# ── 1. announcement.docx ──────────────────────────────────────────────────────

announcement_text = BASE / "announcement.md"
lines = announcement_text.read_text(encoding="utf-8").splitlines()

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin    = int(2.54 * 914400 / 100)
    section.bottom_margin = int(2.54 * 914400 / 100)
    section.left_margin   = int(3.0  * 914400 / 100)
    section.right_margin  = int(3.0  * 914400 / 100)

# Remove default empty paragraph
if doc.paragraphs:
    p = doc.paragraphs[0]._element
    p.getparent().remove(p)

def strip_md(text):
    """Strip basic markdown bold/italic markers."""
    return re.sub(r'\*\*(.+?)\*\*', r'\1', re.sub(r'\*(.+?)\*', r'\1', text))

def add_bold_run(para, text):
    """Add runs with **bold** handled inline."""
    parts = re.split(r'(\*\*[^*]+\*\*)', text)
    for part in parts:
        m = re.match(r'\*\*([^*]+)\*\*', part)
        if m:
            run = para.add_run(m.group(1))
            run.bold = True
        else:
            para.add_run(part)

for line in lines:
    line = line.rstrip()
    if not line:
        doc.add_paragraph()
        continue
    if line.startswith("# "):
        h = doc.add_heading(line[2:], level=1)
        h.runs[0].font.color.rgb = RGBColor(0x1C, 0x19, 0x17)
    elif line.startswith("## "):
        doc.add_heading(line[3:], level=2)
    elif re.match(r'^\[.+\]\(.+\)$', line):
        # standalone link line
        m = re.match(r'^\[(.+)\]\((.+)\)$', line)
        p = doc.add_paragraph()
        run = p.add_run(m.group(1))
        run.font.color.rgb = RGBColor(0xE0, 0x5A, 0x22)
        run.underline = True
    else:
        p = doc.add_paragraph()
        add_bold_run(p, line)

doc.save(BASE / "announcement.docx")
print("OK announcement.docx")

# ── 2. announcement.pdf ───────────────────────────────────────────────────────

pdf_path = str(BASE / "announcement.pdf")
doc_pdf = SimpleDocTemplate(
    pdf_path,
    pagesize=A4,
    topMargin=2.5*cm, bottomMargin=2.5*cm,
    leftMargin=3*cm, rightMargin=3*cm,
)

styles = getSampleStyleSheet()
style_h1 = ParagraphStyle(
    "H1", parent=styles["Heading1"],
    fontSize=22, leading=28, spaceAfter=12,
    textColor=colors.HexColor("#1C1917"),
)
style_body = ParagraphStyle(
    "Body", parent=styles["Normal"],
    fontSize=11, leading=17, spaceAfter=6,
)
style_link = ParagraphStyle(
    "Link", parent=styles["Normal"],
    fontSize=11, leading=17, spaceAfter=6,
    textColor=colors.HexColor("#E05A22"),
)

story = []
for line in lines:
    line = line.rstrip()
    if not line:
        story.append(Spacer(1, 0.3*cm))
        continue
    # Convert **bold** to <b> tags for reportlab
    rl_line = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', line)
    if line.startswith("# "):
        story.append(Paragraph(line[2:], style_h1))
    elif re.match(r'^\[.+\]\(.+\)$', line):
        m = re.match(r'^\[(.+)\]\((.+)\)$', line)
        story.append(Paragraph(f'<u>{m.group(1)}</u>', style_link))
    else:
        story.append(Paragraph(rl_line, style_body))

doc_pdf.build(story)
print("OK announcement.pdf")

# ── 3. event-details.xlsx ─────────────────────────────────────────────────────

CORAL  = "E05A22"
SAND   = "EDE3D8"
CREAM  = "FAF7F2"
DARK   = "1C1917"
WHITE  = "FFFFFF"

def hfill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def border_thin():
    s = Side(style="thin", color="D9CBBF")
    return Border(left=s, right=s, top=s, bottom=s)

wb = openpyxl.Workbook()

# ── Sheet 1: Key Facts ──
ws1 = wb.active
ws1.title = "Key Facts"
ws1.column_dimensions["A"].width = 22
ws1.column_dimensions["B"].width = 52

# Header row
for col, val in enumerate(["Field", "Value"], 1):
    c = ws1.cell(row=1, column=col, value=val)
    c.font = Font(bold=True, color=WHITE, size=11)
    c.fill = hfill(DARK)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = border_thin()
ws1.row_dimensions[1].height = 22

facts = [
    ("Name",     "Central London | LON9 CCCL — Claude Code Kata"),
    ("Date",     "Monday, 29 June 2026"),
    ("Time",     "6:00 PM – 8:30 PM"),
    ("Venue",    "Vonage office, Shoreditch, London\n(exact address shared with approved guests only)"),
    ("Capacity", "Full — waitlist open"),
    ("Cost",     "Free"),
    ("Host",     "Vikram Pawar (Claude Community Events)"),
    ("RSVP",     "https://luma.com/cccl.lon9"),
]

for i, (field, value) in enumerate(facts, 2):
    fill = hfill(CREAM) if i % 2 == 0 else hfill(SAND)
    a = ws1.cell(row=i, column=1, value=field)
    a.font = Font(bold=True, color=DARK, size=10)
    a.fill = fill
    a.alignment = Alignment(vertical="center", wrap_text=True)
    a.border = border_thin()

    b = ws1.cell(row=i, column=2, value=value)
    b.font = Font(color=DARK, size=10)
    b.fill = fill
    b.alignment = Alignment(vertical="center", wrap_text=True)
    b.border = border_thin()
    ws1.row_dimensions[i].height = 32

# Coral accent on first data row field cells
for row in ws1.iter_rows(min_row=2, max_row=2, min_col=1, max_col=1):
    for c in row:
        c.font = Font(bold=True, color=CORAL, size=10)

# ── Sheet 2: Agenda ──
ws2 = wb.create_sheet("Agenda")
ws2.column_dimensions["A"].width = 24
ws2.column_dimensions["B"].width = 40

for col, val in enumerate(["Time", "Item"], 1):
    c = ws2.cell(row=1, column=col, value=val)
    c.font = Font(bold=True, color=WHITE, size=11)
    c.fill = hfill(CORAL)
    c.alignment = Alignment(horizontal="left", vertical="center")
    c.border = border_thin()
ws2.row_dimensions[1].height = 22

agenda = [
    ("6:00 PM",          "Doors open"),
    ("6:30 PM",          "Workshop begins"),
    ("7:30 PM – 7:45 PM","Break"),
    ("8:15 PM",          "Wrap-up"),
    ("8:30 PM",          "Doors close"),
]

for i, (time, item) in enumerate(agenda, 2):
    fill = hfill(CREAM) if i % 2 == 0 else hfill(SAND)
    t = ws2.cell(row=i, column=1, value=time)
    t.font = Font(bold=True, color=DARK, size=10)
    t.fill = fill
    t.alignment = Alignment(vertical="center")
    t.border = border_thin()

    it = ws2.cell(row=i, column=2, value=item)
    it.font = Font(color=DARK, size=10)
    it.fill = fill
    it.alignment = Alignment(vertical="center")
    it.border = border_thin()
    ws2.row_dimensions[i].height = 22

wb.save(BASE / "event-details.xlsx")
print("OK event-details.xlsx")

print("All three files created successfully.")
