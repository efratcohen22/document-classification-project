from pathlib import Path

import pandas as pd
import pytest
from docx import Document

from document_classifier import DocumentClassifier

SAMPLES = Path(__file__).parent.parent / "documents"


@pytest.fixture
def classifier():
    return DocumentClassifier()


def write_pdf(path, text):
    """Write a minimal one-page PDF that contains the given text."""
    stream = f"BT /F1 12 Tf 72 720 Td ({text}) Tj ET".encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R"
        b" /Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    data, offsets = b"%PDF-1.4\n", []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(data))
        data += b"%d 0 obj\n%s\nendobj\n" % (number, body)
    xref = len(data)
    data += b"xref\n0 6\n0000000000 65535 f \n"
    data += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
    data += b"trailer << /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF" % xref
    path.write_bytes(data)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Reset your password today", "Sensitive"),
        ("Team meeting about the budget", "Internal"),
        ("Press release for our website", "Public"),
        ("Nothing that matches a rule", "Internal"),
    ],
)
def test_text_is_classified_by_keyword(classifier, tmp_path, text, expected):
    file = tmp_path / "note.txt"
    file.write_text(text, encoding="utf-8")

    assert classifier.classify_document(str(file))[0] == expected


def test_sensitive_wins_over_lower_levels(classifier, tmp_path):
    file = tmp_path / "mixed.txt"
    file.write_text("Press release for staff: CONFIDENTIAL", encoding="utf-8")

    assert classifier.classify_document(str(file))[0] == "Sensitive"


def test_reads_pdf_text(classifier, tmp_path):
    file = tmp_path / "report.pdf"
    write_pdf(file, "Confidential report")

    assert classifier.classify_document(str(file))[0] == "Sensitive"


def test_reads_docx_text(classifier, tmp_path):
    file = tmp_path / "notes.docx"
    document = Document()
    document.add_paragraph("Notes from the employee meeting")
    document.save(str(file))

    assert classifier.classify_document(str(file))[0] == "Internal"


@pytest.mark.parametrize("name", ["empty.txt", "broken.pdf", "broken.docx", "image.png"])
def test_unreadable_files_are_unknown(classifier, tmp_path, name):
    file = tmp_path / name
    file.write_bytes(b"")

    assert classifier.classify_document(str(file))[0] == "Unknown"


def test_sample_folder_results_are_saved_to_csv(classifier, tmp_path):
    output = tmp_path / "results.csv"

    classifier.save_results(classifier.process_folder(str(SAMPLES)), str(output))

    saved = pd.read_csv(output).set_index("filename")["classification"].to_dict()
    assert saved == {
        "confidential_report.txt": "Sensitive",
        "press_release.txt": "Public",
        "team_meeting.txt": "Internal",
    }
