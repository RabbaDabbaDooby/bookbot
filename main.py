import sys

from stats import count_letters, count_words, sort_letters


def get_book_text(filepath):
    with open(filepath) as f:
        content = f.read()
    return content


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    filepath = sys.argv[1]
    word_count = count_words(book_text)
    letter_count = count_letters(book_text)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    sorted_letters = sort_letters(letter_count)
    for item in sorted_letters:
        # only letters
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")


main()
