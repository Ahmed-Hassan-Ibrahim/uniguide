from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table


def extract_document(path):
    document = Document(path)
    items = []
    current_section = "General"

    for block in document.iter_inner_content():
        if isinstance(block, Paragraph):
            text = block.text.strip()
            if not text:
                continue

            style_name = getattr(block.style, "name", "")
            if style_name and style_name.startswith("Heading"):
                current_section = text

            items.append({"text": text, "section": current_section})

        elif isinstance(block, Table):
            for row in block.rows:
                cells = [cell.text.strip().replace("\\n", " ") for cell in row.cells]
                row_text = " | ".join(cell for cell in cells if cell)
                if row_text:
                    items.append({"text": row_text, "section": current_section})

    return items