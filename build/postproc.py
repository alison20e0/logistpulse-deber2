import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = Document(sys.argv[1])
for s in d.sections:
    s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2.2)
st = d.styles
byname = {x.name.lower(): x for x in st}
for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
    if name.lower() in byname:
        byname[name.lower()].font.name = "Calibri"; byname[name.lower()].font.size = Pt(11)
for name, size, color in (("Heading 1", 16, "1F3A5F"), ("Heading 2", 13, "1F5FA0"), ("Title", 22, "102943"), ("Subtitle", 13, "1F5FA0")):
    if name.lower() in byname:
        x = byname[name.lower()]; x.font.size = Pt(size); x.font.color.rgb = RGBColor.from_string(color); x.font.name = "Calibri"
for t in d.tables:
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "A6B4C4"); b.append(e)
    tblPr.append(b)
    ncols = len(t.columns)
    size = Pt(8) if ncols >= 8 else Pt(9.5)
    for i, row in enumerate(t.rows):
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1)
                for r in p.runs:
                    r.font.size = size
                    if i == 0: r.bold = True
            if i == 0:
                shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), "E8EEF5")
                c._tc.get_or_add_tcPr().append(shd)
d.save(sys.argv[1])
d = Document(sys.argv[1])
for x in d.styles:
    if x.name.lower() in ("source code", "verbatim char"):
        x.font.size = Pt(8.5)
d.save(sys.argv[1])
