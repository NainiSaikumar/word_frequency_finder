"""Word Frequency Finder - Counts how many times each word appears in a paragraph."""

import string

def clean_text(text):
    """Remove punctuation and convert to lowercase."""
    text = text.lower()
    return text.translate(str.maketrans("", "", string.punctuation))

def word_frequency(text):
    """Count frequency of each word."""
    words = text.split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

def display_results(freq_dict):
    """Display word frequencies in a clean format."""
    print("\nWord Frequencies:")
    for word, count in sorted(freq_dict.items()):
        print(f"{word}: {count}")

def main():
    print("=== Word Frequency Finder ===")
    paragraph = input("Enter a paragraph of text:\n")

    cleaned_text = clean_text(paragraph)
    freq_dict = word_frequency(cleaned_text)

    if not freq_dict:
        print("No words found in input.")
        return

    display_results(freq_dict)

    # Optional: Highlight most frequent word
    most_frequent_word = max(freq_dict, key=freq_dict.get)
    print(f"\nMost frequent word: '{most_frequent_word}' ({freq_dict[most_frequent_word]} times)")

if __name__ == "__main__":
    main()
