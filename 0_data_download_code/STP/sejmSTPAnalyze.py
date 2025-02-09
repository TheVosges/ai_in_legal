import os
from docx import Document

def count_word_in_docx(file_path, word):
    doc = Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    doc_text = "\n".join(full_text)
    return doc_text.lower().count(word.lower())

def count_word_in_directory(directory, word):
    count = 0
    for filename in os.listdir(directory):
        if filename.endswith('.docx'):
            file_path = os.path.join(directory, filename)
            count += count_word_in_docx(file_path, word)
    return count

directory_path = "../../1_datasets/STP/BAS/docx"
word_to_search = "streszczenie"

word_count = count_word_in_directory(directory_path, word_to_search)
print(f"Number of .docx files containing the word '{word_to_search}': {word_count}")