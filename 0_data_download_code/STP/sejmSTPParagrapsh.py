import os
import re
from docx import Document

def get_bold_list(para):
    bold_list = []
    for run in para.runs:
        bold_list.append(run.bold)
    return bold_list

def search_and_extract(folder_path):
  results = {}
  for filename in os.listdir(folder_path):
    print(filename)
    if filename.split(".")[1] == "docx":
        doc = Document(folder_path + "/" + filename)
        fullText = []
        for para in doc.paragraphs:
            # fullText.append(para.text)
            # print("-"*50)
            bolds = get_bold_list(para)
            if any(bolds) is True:
                if results.get(para.text) is None:
                    results[para.text] = 1
                else:
                    results[para.text] = results.get(para.text) + 1
  return results

# Replace with your actual folder path and word
folder_path = "../../1_datasets/STP/BAS/docx"

results = search_and_extract(folder_path)
results = dict(sorted(results.items(), key=lambda item: item[1]))

import re

def normalize_key(key):
    normalized_key = re.sub(r'[^\w\s]', '', key.strip())
    normalized_key = re.sub(r'^[IVXLCDM]+\s', '', normalized_key)
    normalized_key = ' '.join(normalized_key.split())
    return normalized_key

def combine_keys_occurrences(key_value_pairs):
    normalized_key_value_pairs = {}
    for key, value in key_value_pairs.items():
        normalized_key = normalize_key(key)
        if normalized_key in normalized_key_value_pairs:
            normalized_key_value_pairs[normalized_key] += value
        else:
            normalized_key_value_pairs[normalized_key] = value
    return normalized_key_value_pairs

normalized_key_value_pairs = combine_keys_occurrences(results)
normalized_key_value_pairs = dict(sorted(normalized_key_value_pairs.items(), key=lambda item: item[1]))

for key, val in normalized_key_value_pairs.items():
    print(f"{key} : {val}")