def count_words(book_text):
    words = book_text.split()
    return len(words)


def count_letters(book_text):
    letters = {}
    for char in book_text.lower():
        if char in letters:
            letters[char] += 1
        else:
            letters[char] = 1
    return letters


def sort_on(items):
    return items["num"]


def sort_letters(letters):
    sorted = []
    for letter in letters:
        sorted.append({"char": letter, "num": letters[letter]})
    sorted.sort(reverse=True, key=sort_on)
    return sorted
