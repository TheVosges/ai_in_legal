import os
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import nltk
from collections import Counter
from datasets import load_from_disk

# Upewnij się, że tokenizator NLTK jest dostępny
nltk.download('punkt')

# Lista słów nieznaczących (stop words)
stop_words = set([
    "a", "aby", "ach", "acz", "aczkolwiek", "aj", "albo", "ale", "alez", "ależ", "ani", "aż", "bardziej",
    "bardzo", "będą", "bedzie", "bez", "będę", "będzie", "bo", "bowiem", "by", "być", "był", "była", "było",
    "były", "bynajmniej", "cała", "cały", "ci", "cię", "ciebie", "co", "cokolwiek", "coś", "czasami", "czasem",
    "czemu", "czy", "czyli", "daleko", "dla", "dlaczego", "dlatego", "do", "dobrze", "dokąd", "dość", "dużo",
    "dwa", "dwaj", "dwie", "dwoje", "dziś", "gdy", "gdyby", "gdyż", "gdzie", "gdziekolwiek", "gdzieś", "go", "i",
    "ich", "ile", "im", "inna", "inne", "inny", "innych", "iż", "ja", "jak", "jakaś", "jakby", "jaki", "jakichś",
    "jakie", "jakiś", "jakiż", "jakkolwiek", "jako", "jakoś", "ją", "je", "jeden", "jedna", "jednak", "jednakże",
    "jedno", "jego", "jej", "jemu", "jeśli", "jeżeli", "już", "każdy", "kiedy", "kilka", "kimś", "kto", "ktokolwiek",
    "która", "które", "którego", "której", "który", "których", "którym", "którzy", "ku", "lat", "lecz", "lub", "ma",
    "mają", "mało", "mam", "mi", "między", "mimo", "mną", "mnie", "mogą", "moi", "moim", "mój", "moja", "moje",
    "może", "możliwe", "można", "mu", "musi", "my", "na", "nad", "nam", "nami", "nas", "nasi", "nasz", "nasza",
    "nasze", "naszego", "naszych", "natomiast", "natychmiast", "nawet", "nią", "nic", "nich", "nie", "niech", "niego",
    "niej", "niemu", "nigdy", "nim", "nimi", "niż", "no", "o", "obok", "od", "około", "on", "ona", "one", "oni", "ono",
    "oraz", "oto", "owszem", "pan", "pana", "pani", "po", "pod", "podczas", "pomimo", "ponad", "ponieważ", "powinien",
    "powinna", "powinni", "powinno", "poza", "prawie", "przecież", "przed", "przede", "przedtem", "przez", "przy",
    "roku", "również", "sam", "sama", "są", "się", "skąd", "sobą", "sobie", "sposób", "swoje", "ta", "tak", "taka",
    "taki", "takie", "także", "tam", "te", "tego", "tej", "ten", "teraz", "też", "to", "tobą", "tobie", "toteż", "trzeba",
    "tu", "tutaj", "twoi", "twoim", "twój", "twoja", "twoje", "ty", "tych", "tylko", "tym", "u", "w", "wam", "wami",
    "was", "wasz", "wasza", "wasze", "we", "według", "wiele", "wielu", "więc", "więcej", "właśnie", "wszyscy",
    "wszystkich", "wszystkie", "wszystkim", "wszystko", "wtedy", "wy", "z", "za", "żaden", "żadna", "żadne", "żadnych",
    "zapewne", "zawsze", "że", "żeby"
])

# Funkcje pomocnicze
def count_sentences(text):
    sentences = re.split(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s', text)
    return len(sentences)

def count_unique_words(text):
    words = text.split()
    unique_words = set(words)
    return len(unique_words)

# -----------------------
# Ładowanie zbiorów danych
# -----------------------

script_dir = os.path.abspath('')
std_annotations_folder = r"F:\PRACA MAGISTERSKA\datasets\STD"
poop_annotations_folder = r"F:\PRACA MAGISTERSKA\datasets\POOP2"

# Zbiór STP
dataset_std = load_from_disk(std_annotations_folder)
df_std = pd.DataFrame(dataset_std)
df_std['text_length'] = df_std['output_text'].apply(len)
df_std['sentence_count'] = df_std['output_text'].apply(count_sentences)
df_std['unique_word_count'] = df_std['output_text'].apply(count_unique_words)

# Zbiór PPO2
dataset_poop = load_from_disk(poop_annotations_folder)
df_poop = pd.DataFrame(dataset_poop)
df_poop['text_length'] = df_poop['text'].apply(len)
df_poop['sentence_count'] = df_poop['text'].apply(count_sentences)
df_poop['unique_word_count'] = df_poop['text'].apply(count_unique_words)

# -----------------------
# Tworzenie wykresów w subplots
# -----------------------

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))

# --- Subplot 1: Zbiór STP (porównanie słów z input_text i output_text) ---

# Tokenizacja kolumny input_text
df_std['input_tokens'] = df_std['input_text'].apply(
    lambda x: [word for word in nltk.word_tokenize(x.lower())
               if word.isalpha() and word not in stop_words]
)
word_counts_input = Counter(word for tokens in df_std['input_tokens'] for word in tokens)
top_words_input = word_counts_input.most_common(20)
words_input, counts_input = zip(*top_words_input) if top_words_input else ([], [])

# Tokenizacja kolumny output_text
df_std['output_tokens'] = df_std['output_text'].apply(
    lambda x: [word for word in nltk.word_tokenize(x.lower())
               if word.isalpha() and word not in stop_words]
)
word_counts_output = Counter(word for tokens in df_std['output_tokens'] for word in tokens)
top_words_output = word_counts_output.most_common(20)
words_output, counts_output = zip(*top_words_output) if top_words_output else ([], [])

# Wykres słupkowy – wykres grupowany
index = np.arange(len(words_output))
bar_width = 0.4

ax1.bar(index, counts_output, bar_width, color='blue', label='Word rate (output)')
ax1.bar(index + bar_width, counts_input, bar_width, color='green', label='Word rate (input)')
ax1.set_xlabel('Word')
ax1.set_ylabel('Liczba wystąpień')
ax1.set_xticks(index + bar_width / 2)
ax1.set_xticklabels(words_output, rotation=45)
ax1.legend()
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.grid(linestyle=':')
ax1.ticklabel_format(axis='y', style='sci', scilimits=(0, 0))

# --- Subplot 2: Zbiór PPO2 (słowa z kolumny text) ---

# Tokenizacja kolumny text
df_poop['tokens'] = df_poop['text'].apply(
    lambda x: [word for word in nltk.word_tokenize(x.lower())
               if word.isalpha() and word not in stop_words]
)
word_counts_poop = Counter(word for tokens in df_poop['tokens'] for word in tokens)
top_words_poop = word_counts_poop.most_common(20)
words_poop, counts_poop = zip(*top_words_poop) if top_words_poop else ([], [])

# Wykres słupkowy dla PPO2
ax2.bar(range(len(words_poop)), counts_poop, color='blue')
ax2.set_xlabel('Word')
ax2.set_ylabel('Liczba wystąpień')
ax2.set_xticks(range(len(words_poop)))
ax2.set_xticklabels(words_poop, rotation=45)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.grid(linestyle=':')
ax2.ticklabel_format(axis='y', style='sci', scilimits=(0, 0))

plt.tight_layout()
plt.savefig("combined_plot.png", dpi=300, bbox_inches="tight")
plt.show()
