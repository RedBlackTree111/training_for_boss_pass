from pathlib import Path
import re
from docx import Document
from docx.shared import Pt, RGBColor

BASE_DIR = Path(r"c:\ОЛЬГА документы\2 JAVA\подготовка к боссу")
FILES = [BASE_DIR / f"interview_{i}.docx" for i in range(1, 6)]


def set_run_font(run, size=11, bold=False, color=None):
    run.bold = bold
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor(*color)


def clear_paragraph(paragraph):
    element = paragraph._element
    for child in list(element):
        element.remove(child)


def style_paragraph(paragraph, text: str):
    text = text.strip()
    if not text:
        paragraph.style = "Normal"
        return

    # Main section heading
    if re.match(r"^\d+\.\s", text):
        paragraph.style = "Heading 2"
        run = paragraph.add_run(text)
        set_run_font(run, size=12, bold=True, color=(21, 67, 96))
        return

    # Time line
    if text.startswith("Время:"):
        paragraph.style = "Intense Quote"
        run = paragraph.add_run(text)
        set_run_font(run, size=10, bold=True, color=(70, 70, 70))
        return

    # Answer block title
    if text.startswith("Ответ"):
        paragraph.style = "Heading 3"
        run = paragraph.add_run(text)
        set_run_font(run, size=11, bold=True, color=(45, 45, 45))
        return

    # Intro / outro labels
    if text.startswith("Вступление") or text.startswith("Заключение"):
        paragraph.style = "Heading 3"
        run = paragraph.add_run(text)
        set_run_font(run, size=11, bold=True, color=(123, 36, 28))
        return

    # Interviewer line emphasis
    if text.startswith("Интервьюер:"):
        paragraph.style = "Quote"
        run = paragraph.add_run(text)
        set_run_font(run, size=11, bold=False, color=(66, 73, 73))
        return

    # Bullets and short enumerations
    if text.startswith("- ") or text.startswith("– ") or text.startswith("• "):
        paragraph.style = "List Bullet"
        run = paragraph.add_run(text.lstrip("-–• ").strip())
        set_run_font(run, size=11)
        return

    paragraph.style = "Normal"
    run = paragraph.add_run(text)
    set_run_font(run, size=11)


def beautify_one(path: Path):
    doc = Document(path)
    if not doc.paragraphs:
        return

    # Improve title appearance
    first = doc.paragraphs[0]
    first.style = "Title"
    if first.runs:
        for run in first.runs:
            set_run_font(run, size=18, bold=True, color=(26, 82, 118))

    for p in doc.paragraphs[1:]:
        raw = p.text
        clear_paragraph(p)
        style_paragraph(p, raw)

    doc.save(path)


def main():
    for file_path in FILES:
        if file_path.exists():
            beautify_one(file_path)
            print(f"Beautified: {file_path.name}")
        else:
            print(f"Skipped (not found): {file_path.name}")


if __name__ == "__main__":
    main()
