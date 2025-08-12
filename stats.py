def get_book_text(filepath):
    with open(filepath, encoding="utf-8") as f:
        return f.read()

def get_num_words(book_text):
    words = book_text.split()
    return len(words)

def get_num_character(book_text):
    num_character = {}
    for ch in book_text:
        lower_char = ch.lower()
        if lower_char not in num_character:
            num_character[lower_char] = 1
        else:
            num_character[lower_char] += 1
    return num_character

def chars_dict_to_sorted_list(char_dict):
    char_list = [
        {"char": char, "num": count}
        for char, count in char_dict.items()
        if char.isalpha()
    ]
    char_list.sort(key=lambda x: x["num"], reverse=True)
    return char_list
