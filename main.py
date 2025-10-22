from stats import *
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        book_contents = f.read()
        return book_contents
    
def print_all(path_to_book, word_count, letter_count):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_book}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for i in letter_count:
        print(f"{i['char']}: {i['num']}")
    print("============= END ===============")
    

def main():
    sys_args = sys.argv
    if len(sys_args) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_book = sys_args[1]
    book_text = get_book_text(path_to_book)
    word_count = get_word_count(book_text)
    letter_count = set_only_alpha(every_letter_count(book_text))
    print_all(path_to_book, word_count, letter_count)


main()