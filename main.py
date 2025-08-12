from stats import get_book_text, get_num_words, get_num_character, chars_dict_to_sorted_list
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    book_path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")

    book_text = get_book_text(book_path)

    # Word count
    print("----------- Word Count ----------")
    word_count = get_num_words(book_text)
    print(f"Found {word_count} total words")

    # Character count
    print("--------- Character Count -------")
    char_counts_dict = get_num_character(book_text)
    sorted_char_list = chars_dict_to_sorted_list(char_counts_dict)
    for entry in sorted_char_list:
        print(f"{entry['char']}: {entry['num']}")

    print("============= END ===============")

if __name__ == "__main__":
    main()
