import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt

data = pd.read_excel("przyjeteUstawyCategoires.xlsx")

flat_data = []

keywords_column = data["Keywords"].tolist()
for item in keywords_column:
    itemList = eval(item)
    for i in itemList:
        flat_data.append(i)

keyword_counts = Counter(flat_data)
unique_keywords = list(set(flat_data))

count = len(unique_keywords)
print(f"Unikatowe wartości {count}")
print("Ilość wystąpień każdej wartości:")
for keyword, count in keyword_counts.items():
    print(keyword, ":", count)

top_20_keywords = keyword_counts.most_common(30)
labels, counts = zip(*top_20_keywords)
plt.figure(figsize=(10, 6))
plt.bar(labels, counts, color='skyblue')
plt.xlabel('Wartość')
plt.ylabel('Ilość wystąpień')
plt.title('Histogram 20 najczęściej występujących wartości')
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()