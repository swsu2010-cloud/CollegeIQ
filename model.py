"""Local, fictional demo data and offline helpers."""
import io
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile

from pypdf import PdfReader

DATA = Path(__file__).parent / ".local" / "demo.json"
PROJECT = "Teach a model to spot a soccer ball"
SCHOOLS = {
    "Cedar Bay University": ("California", "Computer Science", "Undergraduate computer vision project course", "Choose a major when applying"),
    "Lakeview Institute": ("Illinois", "Data Science", "Explore computing before declaring a major", "Vision lab restricted to graduate students"),
    "Harbor Ridge College": ("Massachusetts", "Artificial Intelligence", "Team robotics and applied AI studio", "Studio starts in sophomore year"),
    "Juniper State University": ("Colorado", "Engineering", "First-year engineering design teams", "Confirm access to machine learning electives"),
}


def load():
    return json.loads(DATA.read_text()) if DATA.exists() else None


def save(data):
    DATA.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile(mode="w", dir=DATA.parent, delete=False) as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    Path(file.name).replace(DATA)


def pdf_lines(blob):
    reader = PdfReader(io.BytesIO(blob))
    if reader.is_encrypted or len(reader.pages) > 10:
        raise ValueError("Use an unencrypted PDF of up to ten pages.")
    return [s.strip() for page in reader.pages for s in (page.extract_text() or "").splitlines() if s.strip()]


def transcript(lines, grade):
    rows = []
    for line in lines:
        if re.search(r"(?i)\b(id|dob|birth|student|name|address|phone|email)\b|\d{5}|@", line):
            continue
        parts = [v.strip() for v in line.split("|")]
        if len(parts) == 5 and parts[0] in ("9", "10", "11", "12"):
            year, term, course, level, result = parts
        else:
            match = re.fullmatch(r"([A-Za-z][\w .,()&/'-]{1,80})\s+([ABCDF][+-]?|100|\d{2})", line)
            if not match:
                continue
            year, term, level = grade, "Full year", "Standard"
            course, result = match.groups()
        rows.append(dict(year=int(year), term=term, course=course, level=level, result=result))
    return rows


def identity(row):
    return (row["year"], row["term"].strip().casefold(), " ".join(row["course"].lower().split()))


def math_status(d):
    years = {r["year"] for r in d["courses"]
             if re.search("algebra|geometry|calculus|statistics|math", r["course"], re.I)
             and re.fullmatch("[ABCD][+-]?", r["result"].upper()) and r["term"] == "Full year"}
    return f"{len(years)} of 4 math years recorded. " + (
        "Eligibility unverified." if len(years) >= 4 else "Requirements pending.")


def suggestion(d):
    if {"AI", "Soccer"} <= set(d["interests"]):
        if d["activities"]:
            return "Test the classifier in different lighting", "Compare the errors indoors and outdoors. Record one limitation."
        return PROJECT, "Try a free image classifier with soccer balls and cones. Does changing the background fool it?"
    subject = next(iter(d["interests"]), "a new subject")
    return f"Explore {subject}", f"Find a free introductory lesson on {subject} and write down one question."


def report(title, sections):
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.utils import simpleSplit
    out = io.BytesIO()
    c = Canvas(out, pagesize=(612, 792))
    c.setTitle(title)
    y = 0
    for heading, lines in sections:
        for text, bold in [(heading, True)] + [(s, False) for s in lines]:
            font, size = ("Helvetica-Bold", 14) if bold else ("Helvetica", 11)
            for line in simpleSplit(text, font, size, 500):
                if y < 65:
                    if y:
                        c.showPage()
                    c.setFillColorRGB(.07,.16,.32)
                    c.rect(0,690,612,102,fill=1,stroke=0)
                    c.setFillColorRGB(.5,.9,.85)
                    c.setFont("Helvetica-Bold",10)
                    c.drawString(48,758,"COLLEGEIQ     /     FICTIONAL STUDENT")
                    c.setFillColorRGB(1,1,1)
                    c.setFont("Helvetica-Bold",20)
                    c.drawString(48,720,title[:48])
                    y = 650
                c.setFont(font,size)
                c.setFillColorRGB(.04,.39,.42) if bold else c.setFillColorRGB(.11,.19,.3)
                c.drawString(48,y,line)
                y -= 23 if bold else 18
        y -= 14
    c.save()
    return out.getvalue()


def next_step(data):
    """Return one headline, context, action label and destination."""
    active = next((g for g in data["goals"] if g["status"] == "Active"), None)
    if active:
        return active["title"], "Current goal", "Mark complete", "complete"
    if not data["goals"] and not data["activities"]:
        title, _ = suggestion(data)
        return title, "Project idea · 1 hour", "Add to roadmap", "add"
    if not data["activities"]:
        return "Capture an experience", "Activities & achievements", "Add an activity", 4
    if not any(row["year"] == data["grade"] for row in data["courses"]):
        return f"Add your grade {data['grade']} courses", "Academic profile", "Open academics", 3
    if len(data["favorites"]) < 2:
        headline = "Find a second college to compare" if data["favorites"] else "Find a college that fits your interests"
        return headline, "College discovery", "Explore colleges", 6
    if not any(name in data["reasons"] for name in data["favorites"]):
        return "What draws you to your top choices?", "College fit", "Compare colleges", 7
    return "Your college summary is ready", "Readiness report", "Review summary", 9
