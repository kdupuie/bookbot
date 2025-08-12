def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents
def main():
    book_path = get_book_text("books/frankenstein.txt")
    num_words = count_words(book_path)
    print (f"{num_words} words found in the document")

def count_words(book_text):
    text = book_text.split()
    num_words = len(text)
    return num_words



main()
