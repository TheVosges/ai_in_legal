import concurrent
import os
import PyPDF2
import json
from tqdm import tqdm
import datasets
import warnings
from concurrent.futures import ThreadPoolExecutor

warnings.filterwarnings("ignore")

# Config
script_dir = os.path.dirname(__file__)
dataset_folder_bez_popraw = os.path.join(script_dir, "../../1_datasets/PPO2/bez_poprawek")
dataset_folder_z_popraw = os.path.join(script_dir, "../../1_datasets/PPO2/z_poprawkami")
annotations_folder = os.path.join(script_dir, "../../1_datasets/PPO2")
output_folder = os.path.join(script_dir, "../../1_datasets/PPO2")
output_csv = os.path.join(output_folder, "tokenized_data.csv")
extracted_texts = []
extracted_texts = []
labels_list = []
ids = []
annotations = {}

with open(annotations_folder + "/anns.json") as json_file:
    annotations = json.load(json_file)

data = {"text": [], "label": []}

total_files_z_popraw = sum(1 for filename in os.listdir(dataset_folder_z_popraw) if filename.endswith(".pdf"))
total_files_bez_popraw = sum(1 for filename in os.listdir(dataset_folder_bez_popraw) if filename.endswith(".pdf"))

def extract_text_from_pdf_and_label(pdf_path, annotations):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page_num in range(len(reader.pages)):
            text += reader.pages[page_num].extract_text()
            page_text = text.encode('utf-8', 'ignore').decode('utf-8')
        return page_text

# 1 - z poprawkami
# 0 - bez poprawek
def process_pdf(filename, dataset_folder, label):
    pdf_path = os.path.join(dataset_folder, filename)
    if filename.endswith(".pdf"):
        text = extract_text_from_pdf_and_label(pdf_path, annotations)
        return text, label

def process_pdfs_in_parallel(dataset_folder, label):
    with ThreadPoolExecutor() as executor:
        futures = [executor.submit(process_pdf, filename, dataset_folder, label) for filename in os.listdir(dataset_folder)]
        for future in tqdm(concurrent.futures.as_completed(futures), total=len(futures), desc="Processing PDFs"):
            try:
                text, label = future.result()
                extracted_texts.append(text)
                labels_list.append(label)
            except Exception as e:
                print(f"An error occurred: {e}")

process_pdfs_in_parallel(dataset_folder_bez_popraw, 0)
process_pdfs_in_parallel(dataset_folder_z_popraw, 1)

data["text"] = extracted_texts
data["label"] = labels_list

dataset = datasets.Dataset.from_dict(data)
dataset.save_to_disk(output_folder)