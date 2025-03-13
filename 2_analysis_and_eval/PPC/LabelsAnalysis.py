import json
import os
from collections import Counter
import matplotlib.pyplot as plt
import ast
from googletrans import Translator
import asyncio

script_dir = os.path.dirname(__file__)
annotations_folder_2025 = os.path.join(script_dir, "../../1_datasets/PPC/2025")
annotations_folder = os.path.join(script_dir, "../../1_datasets/PPC")
annotations = {}
annotations_2025 = {}
translator = Translator()


def merge_dicts(dict1, dict2):
    duplicates = set(dict1.keys()) & set(dict2.keys())
    if duplicates:
        print(f"Warning: Duplicate keys found - {duplicates}")

    merged_dict = {**dict1, **dict2}  # Merging with second dict overriding first if keys overlap
    return merged_dict

with open(annotations_folder + "/anns.json") as json_file:
    annotations = json.load(json_file)

with open(annotations_folder_2025 + "/anns.json") as json_file:
    annotations_2025 = json.load(json_file)

annotations = merge_dicts(annotations, annotations_2025)

all_labels = [label for sublist in annotations.values() for label in ast.literal_eval(sublist)]
label_counts = Counter(all_labels)
label_counts = {label: count for label, count in label_counts.items() if count >= 20}
label_counts = Counter(label_counts)

print(label_counts.keys())
print(len(label_counts.keys()))

top_20_keywords = label_counts.most_common(20)
async def translate_text():
    translated_keywords = []
    async with Translator() as translator:
        for key, value in top_20_keywords:
            key_en = await translator.translate(key, src='pl', dest='en')
            key_en.text = key_en.text[0].upper() + key_en.text[1:]
            translated_keywords.append((key_en.text, value))

    print(translated_keywords)
    labels, counts = zip(*translated_keywords)

    plt.figure(figsize=(10, 6))
    plt.bar(labels, counts, color='skyblue')
    plt.xlabel('Label')
    plt.ylabel('Number of occurrences')
    plt.xticks(rotation=90)
    plt.tight_layout()

    # Pobierz aktualne "Axes" i wyłącz wybrane spines
    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(linestyle=':')
    plt.savefig("plot.png", dpi=300, bbox_inches="tight")
    plt.show()
asyncio.run(translate_text())

