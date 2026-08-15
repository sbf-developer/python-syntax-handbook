from __future__ import annotations

import html
import textwrap
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Flowable,
    HRFlowable,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

from handbook_content import CHAPTERS, FRONT_MATTER


OUT = Path("output/pdf/python_syntax_and_language_handbook.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

PAGE_W, PAGE_H = A4
LEFT = 18 * mm
RIGHT = 18 * mm
TOP = 18 * mm
BOTTOM = 16 * mm
CONTENT_W = PAGE_W - LEFT - RIGHT

NAVY = colors.HexColor("#12243A")
INK = colors.HexColor("#1F2937")
MUTED = colors.HexColor("#627083")
ORANGE = colors.HexColor("#E9682B")
ORANGE_DARK = colors.HexColor("#B9481A")
BLUE = colors.HexColor("#2878A8")
PALE_BLUE = colors.HexColor("#EAF4FA")
PALE_ORANGE = colors.HexColor("#FFF2EA")
PALE_GREEN = colors.HexColor("#EBF7F0")
PALE_GREY = colors.HexColor("#F4F6F8")
CODE_BG = colors.HexColor("#17212D")
CODE_FG = colors.HexColor("#F5F7FA")
RULE = colors.HexColor("#D7DEE6")


def esc(value: str) -> str:
    return html.escape(value, quote=False)


class CoverFlowable(Flowable):
    def wrap(self, avail_width, avail_height):
        self.width = avail_width
        self.height = avail_height
        return avail_width, avail_height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        c.saveState()
        c.setFillColor(NAVY)
        c.rect(0, 0, w, h, fill=1, stroke=0)
        c.setFillColor(ORANGE)
        c.rect(0, h - 10, w, 10, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#2B4866"))
        c.circle(w - 95, h - 85, 86, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#1B344F"))
        c.circle(w - 92, 92, 92, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(0, h - 66, "PYTHON / LANGUAGE HANDBOOK")
        c.setStrokeColor(ORANGE)
        c.setLineWidth(2)
        c.line(0, h - 84, 62, h - 84)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 31)
        c.drawString(0, h - 170, "Python Syntax")
        c.drawString(0, h - 207, "and the Language")
        c.setFillColor(colors.HexColor("#D9E4EF"))
        c.setFont("Helvetica", 13)
        c.drawString(0, h - 252, "A visual, practical guide from the first character")
        c.drawString(0, h - 272, "to advanced Python programs.")
        c.setFillColor(ORANGE)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(0, 72, "SCOTT BRODIE FORSYTH")
        c.setFillColor(colors.HexColor("#B5C6D6"))
        c.setFont("Helvetica", 9)
        c.drawString(0, 54, "Modern Python 3.x | Syntax, semantics, patterns, and practice")
        c.restoreState()


class HandbookDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(
            LEFT,
            BOTTOM,
            CONTENT_W,
            PAGE_H - TOP - BOTTOM,
            id="normal",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=self.draw_page)])

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        style_name = flowable.style.name
        if style_name not in {"ChapterTitle", "SectionTitle", "SubsectionTitle"}:
            return
        level = {"ChapterTitle": 0, "SectionTitle": 1, "SubsectionTitle": 2}[style_name]
        text = flowable.getPlainText()
        key = f"{style_name}-{self.page}-{abs(hash(text))}"
        self.canv.bookmarkPage(key)
        try:
            self.canv.addOutlineEntry(text, key, level=level, closed=False)
        except ValueError:
            # A front-matter section can appear before the first level-0 entry.
            # The TableOfContents notification below still records it cleanly.
            pass
        self.notify("TOCEntry", (level, text, self.page, key))

    @staticmethod
    def draw_page(canvas, doc):
        canvas.saveState()
        if doc.page == 1:
            canvas.restoreState()
            return
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.5)
        canvas.line(LEFT, PAGE_H - 11 * mm, PAGE_W - RIGHT, PAGE_H - 11 * mm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica-Bold", 7.5)
        canvas.drawString(LEFT, PAGE_H - 8 * mm, "PYTHON SYNTAX AND THE LANGUAGE")
        canvas.setFont("Helvetica", 7.5)
        canvas.drawRightString(PAGE_W - RIGHT, PAGE_H - 8 * mm, "Scott Brodie Forsyth")
        canvas.setStrokeColor(RULE)
        canvas.line(LEFT, 10 * mm, PAGE_W - RIGHT, 10 * mm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 7.5)
        canvas.drawString(LEFT, 6.5 * mm, "Learn the grammar. Trace the objects. Build the program.")
        canvas.drawRightString(PAGE_W - RIGHT, 6.5 * mm, str(doc.page))
        canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="BodyTextCustom", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=9.4, leading=13.1, textColor=INK, spaceAfter=5.2, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="Lead", parent=styles["BodyTextCustom"], fontSize=11.2, leading=16,
    textColor=NAVY, spaceAfter=10,
))
styles.add(ParagraphStyle(
    name="ChapterTitle", parent=styles["Heading1"], fontName="Helvetica-Bold",
    fontSize=21, leading=25, textColor=NAVY, spaceBefore=0, spaceAfter=5,
    keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="ChapterKicker", parent=styles["BodyTextCustom"], fontName="Helvetica-Bold",
    fontSize=8.5, leading=10, textColor=ORANGE_DARK, spaceAfter=8, tracking=1.0,
))
styles.add(ParagraphStyle(
    name="SectionTitle", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=13.2, leading=16, textColor=ORANGE_DARK, spaceBefore=9, spaceAfter=4,
    keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="SubsectionTitle", parent=styles["Heading3"], fontName="Helvetica-Bold",
    fontSize=10.5, leading=13, textColor=BLUE, spaceBefore=6, spaceAfter=3,
    keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="Small", parent=styles["BodyTextCustom"], fontSize=8.1, leading=10.5,
    textColor=MUTED,
))
styles.add(ParagraphStyle(
    name="TableText", parent=styles["BodyTextCustom"], fontSize=8.05,
    leading=10.2, spaceAfter=0,
))
styles.add(ParagraphStyle(
    name="TableHead", parent=styles["TableText"], fontName="Helvetica-Bold",
    textColor=colors.white,
))
styles.add(ParagraphStyle(
    name="CodeBlock", fontName="Courier", fontSize=7.8, leading=10.2,
    textColor=CODE_FG, leftIndent=0, rightIndent=0, spaceAfter=0,
))
styles.add(ParagraphStyle(
    name="CalloutTitle", parent=styles["BodyTextCustom"], fontName="Helvetica-Bold",
    fontSize=8.2, leading=10, textColor=ORANGE_DARK, spaceAfter=2,
))
styles.add(ParagraphStyle(
    name="CalloutBody", parent=styles["BodyTextCustom"], fontSize=8.7,
    leading=12.2, spaceAfter=0,
))
styles.add(ParagraphStyle(
    name="TOCHeading", parent=styles["Heading1"], fontName="Helvetica-Bold",
    fontSize=19, leading=23, textColor=NAVY, spaceAfter=10,
))
styles.add(ParagraphStyle(
    name="TOC0", fontName="Helvetica-Bold", fontSize=9.3, leading=14,
    textColor=NAVY, leftIndent=0, firstLineIndent=0,
))
styles.add(ParagraphStyle(
    name="TOC1", fontName="Helvetica", fontSize=8.7, leading=12,
    textColor=INK, leftIndent=12, firstLineIndent=0,
))
styles.add(ParagraphStyle(
    name="TOC2", fontName="Helvetica", fontSize=8.1, leading=11,
    textColor=MUTED, leftIndent=24, firstLineIndent=0,
))


def add_paragraph(story, text, style="BodyTextCustom"):
    story.append(Paragraph(text, styles[style]))


def add_code(story, code, label=None):
    lines = code.strip("\n").splitlines()
    wrapped = []
    for line in lines:
        if not line:
            wrapped.append("")
            continue
        wrapped.extend(textwrap.wrap(
            line, width=91, subsequent_indent="    ", replace_whitespace=False,
            drop_whitespace=False,
        ) or [""])
    pre = Preformatted("\n".join(wrapped), styles["CodeBlock"])
    rows = []
    if label:
        rows.append([Paragraph(esc(label).upper(), styles["CalloutTitle"])])
    rows.append([pre])
    table = Table(rows, colWidths=[CONTENT_W], hAlign="LEFT")
    commands = [
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#25384B")),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]
    if label:
        commands.extend([
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#FFB38F")),
            ("TOPPADDING", (0, 0), (-1, 0), 6),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ])
    table.setStyle(TableStyle(commands))
    story.extend([table, Spacer(1, 7)])


def add_note(story, title, text, kind="tip"):
    palette = {
        "tip": (PALE_BLUE, BLUE),
        "warning": (PALE_ORANGE, ORANGE_DARK),
        "remember": (PALE_GREEN, colors.HexColor("#1D6B45")),
    }
    bg, accent = palette.get(kind, palette["tip"])
    title_style = ParagraphStyle(f"note-title-{kind}", parent=styles["CalloutTitle"], textColor=accent)
    body_style = ParagraphStyle(f"note-body-{kind}", parent=styles["CalloutBody"], textColor=INK)
    table = Table(
        [[Paragraph(esc(title).upper(), title_style)], [Paragraph(text, body_style)]],
        colWidths=[CONTENT_W], hAlign="LEFT",
    )
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.2, accent),
        ("BOX", (0, 0), (-1, -1), 0.4, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
    ]))
    story.extend([table, Spacer(1, 8)])


def add_table(story, rows, widths=None, header=True, compact=False):
    converted = []
    for row_index, row in enumerate(rows):
        converted.append([
            Paragraph(str(cell), styles["TableHead" if header and row_index == 0 else "TableText"])
            for cell in row
        ])
    table = Table(converted, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5 if compact else 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5 if compact else 6),
    ]
    if header:
        commands.extend([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ])
        for row_index in range(1, len(rows)):
            if row_index % 2 == 0:
                commands.append(("BACKGROUND", (0, row_index), (-1, row_index), PALE_GREY))
    table.setStyle(TableStyle(commands))
    story.extend([table, Spacer(1, 8)])


def add_bullets(story, items):
    for item in items:
        add_paragraph(story, f'<font color="#E9682B">-</font> {item}')


def add_summary(story, items):
    text = "<br/>".join(f"<b>{i + 1}.</b> {item}" for i, item in enumerate(items))
    add_note(story, "Chapter summary", text, "remember")


def render_block(story, block):
    kind = block[0]
    if kind == "chapter":
        _, number, title, kicker = block
        story.append(PageBreak())
        add_paragraph(story, kicker.upper(), "ChapterKicker")
        story.append(Paragraph(f"{number}. {title}", styles["ChapterTitle"]))
        story.append(HRFlowable(width="100%", thickness=1.2, color=ORANGE, spaceBefore=0, spaceAfter=9))
    elif kind == "h2":
        story.append(Paragraph(block[1], styles["SectionTitle"]))
    elif kind == "h3":
        story.append(Paragraph(block[1], styles["SubsectionTitle"]))
    elif kind == "p":
        add_paragraph(story, block[1], block[2] if len(block) > 2 else "BodyTextCustom")
    elif kind == "code":
        add_code(story, block[1], block[2] if len(block) > 2 else None)
    elif kind == "note":
        add_note(story, block[1], block[2], block[3] if len(block) > 3 else "tip")
    elif kind == "table":
        add_table(story, block[1], block[2] if len(block) > 2 else None, block[3] if len(block) > 3 else True, block[4] if len(block) > 4 else False)
    elif kind == "bullets":
        add_bullets(story, block[1])
    elif kind == "summary":
        add_summary(story, block[1])
    elif kind == "pagebreak":
        story.append(PageBreak())
    else:
        raise ValueError(f"Unknown block type: {kind}")


def build_story():
    story = [CoverFlowable(), PageBreak()]
    for block in FRONT_MATTER:
        render_block(story, block)
    story.append(PageBreak())
    story.append(Paragraph("Contents", styles["TOCHeading"]))
    toc = TableOfContents()
    toc.levelStyles = [styles["TOC0"], styles["TOC1"], styles["TOC2"]]
    story.append(toc)
    for block in CHAPTERS:
        render_block(story, block)
    return story


def make_pdf():
    doc = HandbookDocTemplate(
        str(OUT), pagesize=A4, leftMargin=LEFT, rightMargin=RIGHT,
        topMargin=TOP, bottomMargin=BOTTOM,
        title="Python Syntax and the Language",
        author="Scott Brodie Forsyth",
        subject="A comprehensive educational guide to Python syntax and core language concepts",
        creator="ReportLab",
    )
    doc.multiBuild(build_story())
    print(OUT.resolve())


if __name__ == "__main__":
    make_pdf()
