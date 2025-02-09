import os
from datasets import Dataset
import warnings
from PyPDF2 import PdfReader
from docx import Document

warnings.filterwarnings("ignore")

# Config
script_dir = os.path.dirname(__file__)
pdf_dir = os.path.join(script_dir, "../../1_datasets/STD/input")
docx_dir = os.path.join(script_dir, "../../1_datasets/STD/BAS/docx")
output_folder = os.path.join(script_dir, "../../1_datasets/STD")



def extract_pdf_text(pdf_path):
    """Extract text from a PDF using PyPDF2."""
    reader = PdfReader(pdf_path)
    all_text = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text is not None:
            all_text.append(page_text)
    # Handle encoding errors by replacing problematic characters
    return "\n".join(all_text).encode('utf-8', errors='replace').decode('utf-8')

def extract_docx_text(docx_path):
    doc = Document(docx_path)
    paragraphs = [paragraph.text for paragraph in doc.paragraphs]
    # Handle encoding errors by replacing problematic characters
    return "\n".join(paragraphs).encode('utf-8', errors='replace').decode('utf-8')

def document_generator(pdf_dir, docx_dir):
    for pdf_filename in os.listdir(pdf_dir):
        if pdf_filename.endswith(".pdf"):
            docx_filename = pdf_filename.replace(".pdf", ".docx")
            pdf_path = os.path.join(pdf_dir, pdf_filename)
            docx_path = os.path.join(docx_dir, docx_filename)

            if os.path.exists(docx_path):
                pdf_text = extract_pdf_text(pdf_path)
                docx_text = extract_docx_text(docx_path)
                yield {"input_text": pdf_text, "output_text": docx_text}

# Build the dataset
dataset = Dataset.from_generator(document_generator, gen_kwargs={"pdf_dir": pdf_dir, "docx_dir": docx_dir})
dataset.save_to_disk(output_folder)