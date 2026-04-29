from pathlib import Path
from docx import Document

SOURCE = Path(r"c:\ОЛЬГА документы\2 JAVA\подготовка к боссу\extracted_names.txt")
OUT_DIR = Path(r"c:\ОЛЬГА документы\2 JAVA\подготовка к боссу")


def read_lines(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def between(lines: list[str], start: str, end: str) -> list[str]:
    started = False
    result: list[str] = []
    for line in lines:
        if not started and start in line:
            started = True
        if started:
            if end in line:
                break
            result.append(line)
    return result


def write_docx(filename: str, title: str, body_lines: list[str]) -> None:
    doc = Document()
    doc.add_heading(title, level=1)
    for line in body_lines:
        doc.add_paragraph(line.replace('\\"', '"'))
    doc.save(OUT_DIR / filename)


lines = read_lines(SOURCE)

interview_1 = between(
    lines,
    "Сценарий технического собеседования (40 минут)",
    "Мы получили запрос:",
)

interview_2 = between(
    lines,
    "Часть 2 (второе интервью)",
    "Часть 3 (третье интервью)",
)

interview_3 = between(
    lines,
    "Часть 3 (третье интервью)",
    "Часть 4 (четвертое интервью)",
)

interview_4 = between(
    lines,
    "Часть 4 (четвертое интервью)",
    "Часть 5 (пятое интервью)",
)

interview_5 = between(
    lines,
    "Часть 5 (пятое интервью)",
    "Рекомендация",
)

write_docx("interview_1.docx", "Интервью 1", interview_1)
write_docx("interview_2.docx", "Интервью 2", interview_2)
write_docx("interview_3.docx", "Интервью 3", interview_3)
write_docx("interview_4.docx", "Интервью 4", interview_4)
write_docx("interview_5.docx", "Интервью 5", interview_5)

print("Created 5 DOCX files.")
