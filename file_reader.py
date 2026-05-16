from pypdf import PdfReader
from docx import Document
from pptx import Presentation
import os

def extract_text(file):

    if file is None:
        return ""

    filepath = file.name

    ext = os.path.splitext(filepath)[1].lower()

    text = ""

    try:

        # ================= PDF =================

        if ext == ".pdf":

            reader = PdfReader(filepath)

            for page in reader.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"

        # ================= TXT =================

        elif ext == ".txt":

            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()

    

        elif ext == ".docx":

            doc = Document(filepath)

            for para in doc.paragraphs:
                text += para.text + "\n"

    

        elif ext == ".pptx":

            prs = Presentation(filepath)

            for slide in prs.slides:

                for shape in slide.shapes:

                    if hasattr(shape, "text"):
                        text += shape.text + "\n"

        return text[:20000]

    except Exception as e:

        return f"Error reading file: {e}"