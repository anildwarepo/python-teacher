"""Module 4 practice 2: Message detective"""

from collections import Counter

TEXT = """The dragon slept in the castle. A knight came to the castle, looking for
adventure! "Dragon," said the knight, "is this your castle?" The dragon smiled. No dragon
had ever had a visitor before."""


def get_words(text):
    """Return the words in lowercase, without punctuation around them."""
    words = [word.strip('.,!?;:"').lower() for word in text.split()]
    return [word for word in words if word]       # drop anything that is now empty


def main():
    words = get_words(TEXT)
    print("Words:", len(words))
    print("Different words:", len(set(words)))
    print("Longest word:", max(words, key=len))

    print("Most common:")
    long_words = [word for word in words if len(word) > 3]
    for word, count in Counter(long_words).most_common(3):
        print(f"  {word}: {count}")


if __name__ == "__main__":
    main()
