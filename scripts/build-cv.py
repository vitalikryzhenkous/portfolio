# /// script
# requires-python = ">=3.12"
# dependencies = ["reportlab==5.1.0"]
# ///
"""Build the three CV PDFs from the same data as the /cv page.

    uv run scripts/build-cv.py

Sources: src/data/cv.json (experience, education, languages), src/data/stack.json (professional skills),
src/data/profile.json (name, contacts, certifications), src/data/cv-variants.json (headline, summary, order).
Output: one PDF per variant (Applied AI / FDE, Full-Stack, Frontend), all in public/cv/ (on the site).
Only email, LinkedIn and city — no phone, no address.
Prints the page count of each PDF and exits 1 unless every one is exactly 2 pages and no experience
group heading is the last line of a page.
"""

import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, ListFlowable, ListItem, Paragraph, SimpleDocTemplate

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"

# Liberation Sans: metric-compatible with Helvetica/Arial, but with Polish glyphs (Poznań). The built-in
# Helvetica has no "ń". Installed with the system fonts on the server (fonts-liberation).
FONT_DIR = Path("/usr/share/fonts/truetype/liberation")
pdfmetrics.registerFont(TTFont("Sans", str(FONT_DIR / "LiberationSans-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Sans-Bold", str(FONT_DIR / "LiberationSans-Bold.ttf")))
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans", boldItalic="Sans-Bold")

BLUE = HexColor("#24548f")
INK = HexColor("#111111")
GREY = HexColor("#5a5a5a")


def load(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def styles() -> dict[str, ParagraphStyle]:
    base = dict(fontName="Sans", fontSize=9.4, leading=12.2, textColor=INK, alignment=TA_LEFT)
    return {
        "name": ParagraphStyle("name", **{**base, "fontName": "Sans-Bold", "fontSize": 20, "leading": 23}),
        "headline": ParagraphStyle("headline", **{**base, "fontName": "Sans-Bold", "fontSize": 11, "leading": 13.5, "textColor": BLUE}),
        "contact": ParagraphStyle("contact", **{**base, "fontSize": 9, "textColor": GREY, "spaceBefore": 2}),
        "h2": ParagraphStyle("h2", **{**base, "keepWithNext": 1, "fontName": "Sans-Bold", "fontSize": 12, "leading": 15, "textColor": BLUE, "spaceBefore": 9, "spaceAfter": 3}),
        "job": ParagraphStyle("job", **{**base, "keepWithNext": 1, "fontName": "Sans-Bold", "fontSize": 10.2, "leading": 13, "spaceBefore": 5}),
        "period": ParagraphStyle("period", **{**base, "keepWithNext": 1, "fontSize": 8.8, "textColor": GREY, "spaceAfter": 2}),
        "h4": ParagraphStyle("h4", **{**base, "keepWithNext": 1, "fontName": "Sans-Bold", "fontSize": 9.4, "spaceBefore": 3, "spaceAfter": 1}),
        "body": ParagraphStyle("body", **base),
        "earlier": ParagraphStyle("earlier", **{**base, "spaceBefore": 5}),
        "bullet": ParagraphStyle("bullet", **base),
    }


def bullets(items: list[str], st: ParagraphStyle) -> ListFlowable:
    return ListFlowable(
        [ListItem(Paragraph(escape(t), st), leftIndent=10, value="•") for t in items],
        bulletType="bullet", start="•", leftIndent=10, bulletFontSize=8, bulletOffsetY=-1,
    )


class CvDoc(SimpleDocTemplate):
    """Collects group headings (style h4) that end a page: the next thing drawn is on another page."""

    def build(self, flowables, **kwargs):
        self.orphans: list[str] = []
        self._heading: tuple[int, str] | None = None
        super().build(flowables, **kwargs)
        if self._heading:
            self.orphans.append(self._heading[1])

    def afterFlowable(self, flowable):
        if self._heading:
            page, text = self._heading
            if self.page != page:
                self.orphans.append(text)
            self._heading = None
        if isinstance(flowable, Paragraph) and flowable.style.name == "h4":
            self._heading = (self.page, flowable.getPlainText())


def build(variant_id: str) -> tuple[Path, int, list[str]]:
    cv, stack, profile, variants = load("cv.json"), load("stack.json"), load("profile.json"), load("cv-variants.json")
    v = variants[variant_id]
    st = styles()
    out = ROOT / v["file"]
    out.parent.mkdir(parents=True, exist_ok=True)

    linkedin, portfolio = profile["links"]["linkedin"], profile["links"]["portfolio"]
    contact = (
        f'{escape(profile["location"])} · <a href="mailto:{profile["email"]}">{escape(profile["email"])}</a>'
        f' · <a href="{linkedin}">{escape(linkedin.replace("https://www.", ""))}</a>'
        f' · <a href="{portfolio}">{escape(portfolio.removeprefix("https://").rstrip("/"))}</a>'
    )
    flow = [
        Paragraph(escape(profile["name"]), st["name"]),
        Paragraph(escape(v["headline"]), st["headline"]),
        Paragraph(contact, st["contact"]),
        Paragraph("Summary", st["h2"]),
        Paragraph(escape(v["summary"]), st["body"]),
        Paragraph("Technical Skills", st["h2"]),
    ]
    groups = {g["name"]: g["items"] for g in stack["professional"]["groups"]}
    flow.append(bullets([f"{n}: " + ", ".join(groups[n]) for n in v["skills"]], st["bullet"]))
    # bold the skill group names
    flow[-1] = ListFlowable(
        [ListItem(Paragraph(f"<b>{escape(n)}:</b> {escape(', '.join(groups[n]))}", st["bullet"]), leftIndent=10, value="•") for n in v["skills"]],
        bulletType="bullet", start="•", leftIndent=10, bulletFontSize=8, bulletOffsetY=-1,
    )

    flow.append(Paragraph("Experience", st["h2"]))
    for i, job in enumerate(cv["experience"]):
        head = [
            Paragraph(f'{escape(job["company"])} — {escape(job["role"])}', st["job"]),
            Paragraph(escape(job["period"] + (f' · {job["context"]}' if job.get("context") else "")), st["period"]),
        ]
        named = {g["name"]: g["items"] for g in job["groups"]}
        order = v["groups"] if i == 0 else [g["name"] for g in job["groups"]]
        flow.extend(head)
        for name in order:
            if not name:
                flow.append(bullets(named[name], st["bullet"]))
                continue
            # a group heading must never be the last line of a page: keep it with its first bullet
            first, rest = named[name][:1], named[name][1:]
            flow.append(KeepTogether([Paragraph(escape(name), st["h4"]), bullets(first, st["bullet"])]))
            if rest:
                flow.append(bullets(rest, st["bullet"]))
    flow.append(Paragraph(f'<b>Earlier</b> — {escape(cv["earlier"])}', st["earlier"]))

    # short form: DeepLearning.AI courses by name, Anthropic Academy as a count that links to the list on /cv
    dl = "; ".join(c["name"] for c in profile["certifications"] if c["issuer"] == "DeepLearning.AI")
    academy = sum(c["issuer"] == "Anthropic Academy" for c in profile["certifications"])
    certs = (
        f'DeepLearning.AI: {escape(dl)} · Anthropic Academy: '
        f'<a href="{portfolio.rstrip("/")}/cv/#certifications">{academy} courses</a>'
    )
    for title, text in (("Education", escape(cv["education"])), ("Certifications", certs), ("Languages", escape(cv["languages"]))):
        flow.append(KeepTogether([Paragraph(title, st["h2"]), Paragraph(text, st["body"])]))

    doc = CvDoc(
        str(out), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=15 * mm,
        title=f'{profile["name"]} — CV', author=profile["name"], subject=v["headline"], creator="", producer="",
    )
    doc.build(flow)
    return out, doc.page, doc.orphans


if __name__ == "__main__":
    wrong = []
    for vid in ("applied-ai", "full-stack", "frontend"):
        out, pages, orphans = build(vid)
        print(f"built {out.relative_to(ROOT)} ({vid}): {pages} pages")
        if pages != 2:
            wrong.append(f"{vid}: {pages} pages, expected 2")
        wrong += [f"{vid}: heading '{h}' ends a page" for h in orphans]
    if wrong:
        sys.exit("FAIL: " + "; ".join(wrong))
