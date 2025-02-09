import os
from datasets import load_from_disk
import matplotlib.pyplot as plt
import pandas as pd
from collections import Counter
import numpy as np
import re
import asyncio

from googletrans import Translator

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

script_dir = os.path.abspath('')
dataset_folder = os.path.join(script_dir, "../../1_datasets/STP")
annotations_folder = os.path.join(script_dir, "../../1_datasets/STP")
output_folder = os.path.join(script_dir, "../../1_datasets/STP")
dataset = load_from_disk(annotations_folder)
df = pd.DataFrame(dataset)
df['text_length'] = df['output_text'].apply(len)
text_length_stats = df['text_length'].describe()

def count_sentences(text):
    sentences = re.split(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s', text)
    return len(sentences)

df['sentence_count'] = df['output_text'].apply(count_sentences)
sentence_count_stats = df['sentence_count'].describe()

def count_unique_words(text):
    words = text.split()
    unique_words = set(words)
    return len(unique_words)

df['unique_word_count'] = df['output_text'].apply(count_unique_words)
unique_word_count_stats = df['unique_word_count'].describe()

async def translate_text():
    # Przygotowanie danych i filtracja słów
    from collections import Counter
    import nltk

    # Tokenizacja i filtracja słów nieznaczących
    df['tokens'] = df['input_text'].apply(lambda x: [word for word in nltk.word_tokenize(x.lower()) if word.isalpha() and word not in stop_words])

    # Zliczanie częstości występowania słów
    word_counts_input = Counter(word for tokens in df['tokens'] for word in tokens)

    # Wyświetlenie 10 najczęściej występujących słów
    print(word_counts_input.most_common(10))
    top_words_input = word_counts_input.most_common(20)

    # Rozpakowanie listy krotek do dwóch list: słów i ich częstości
    words_input, counts_input = zip(*top_words_input)
    df['tokens'] = df['output_text'].apply(lambda x: [word for word in nltk.word_tokenize(x.lower()) if word.isalpha() and word not in stop_words])
    word_counts = Counter(word for tokens in df['tokens'] for word in tokens)
    top_words = word_counts.most_common(20)
    words, counts = zip(*top_words)

    plt.figure(figsize=(12, 8))
    bar_width = 0.4
    index = np.arange(len(words))
    en_words = []
    # async with Translator() as translator:
    #     for word in words:
    #         key_en = await translator.translate(word, src='pl', dest='en')
    #         key_en.text = key_en.text[0].upper() + key_en.text[1:]
    #         en_words.append(key_en.text)



    bar1 = plt.bar(index, counts, bar_width, color='blue', label='Word rate (output)')
    bar2 = plt.bar(index + bar_width, counts_input, bar_width, color='green', label='Word rate (input)')

    plt.xlabel('Word')
    plt.ylabel('Number of word used')
    # plt.title('20 najczęściej używanych słów')
    plt.xticks(index + bar_width / 2, words, rotation=45)
    plt.legend()

    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(linestyle=':')
    ax.ticklabel_format(axis='y', style='sci', scilimits=(0, 0))
    plt.savefig("plot.png", dpi=300, bbox_inches="tight")
    plt.show()
asyncio.run(translate_text())