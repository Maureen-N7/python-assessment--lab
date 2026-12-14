
import re
from collections import Counter

# Read the news article from the text file
with open("news_article.txt", "r", encoding="utf-8") as file:
    text = file.read()


# 1. Count occurrences of a specific word
def count_specific_word(text, word):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    search_word = word.lower()

    return words.count(search_word)


# 2. Identify the most common word
def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)
    return word_counts.most_common(1)[0][0]


# 3. Calculate average word length
def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0

    total_length = sum(len(word) for word in words)

    return total_length / len(words)


# 4. Count the number of paragraphs
def count_paragraphs(text):
    paragraphs = [
        paragraph for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    if not paragraphs:
        return 1

    return len(paragraphs)


# 5. Count the number of sentences
def count_sentences(text):
    sentences = re.findall(r"[^.!?]+[.!?]+", text)

    if not text.strip():
        return 1

    return len(sentences)


# Display the analysis results
print("NEWS ARTICLE ANALYSIS")
print("---------------------")

search_word = input("Enter a word you want to search for: ")

print(
    f"'{search_word}' appears "
    f"{count_specific_word(text, search_word)} times."
)

print(
    "Most common word:",
    identify_most_common_word(text)
)

print(
    "Average word length:",
    round(calculate_average_word_length(text), 2)
)

print(
    "Number of paragraphs:",
    count_paragraphs(text)
)

print(
    "Number of sentences:",
    count_sentences(text)
)
