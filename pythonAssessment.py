
import re
from collections import Counter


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

    total_length = 0

    for word in words:
        total_length += len(word)

    return total_length / len(words)


# 4. Count paragraphs
def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len(paragraphs)


# 5. Count sentences
def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r"[^.!?]+[.!?]+", text)

    return len(sentences)


# Main program
def main():

    # Read the news article
    with open("news_article.txt", "r", encoding="utf-8") as file:
        text = file.read()

    print("NEWS ARTICLE ANALYSIS")
    print("---------------------")

    # While loop: allow multiple word searches
    search_again = "yes"

    while search_again.lower() == "yes":

        search_word = input("Enter a word you want to search for: ")

        # If/else: check the search word
        if search_word.strip():
            count = count_specific_word(text, search_word)
            print(f"'{search_word}' appears {count} times.")
        else:
            print("You did not enter a word.")

        search_again = input(
            "Would you like to search for another word? (yes/no): "
        )

    # For loop: display analysis results
    results = [
        ("Most common word", identify_most_common_word(text)),
        ("Average word length", round(calculate_average_word_length(text), 2)),
        ("Number of paragraphs", count_paragraphs(text)),
        ("Number of sentences", count_sentences(text))
    ]

    print("\nARTICLE ANALYSIS RESULTS")
    print("------------------------")

    for result_name, result_value in results:
        print(f"{result_name}: {result_value}")


# Run the main program only when this file is executed directly
if __name__ == "__main__":
    main()

