from stats import word_count, char_count, sort_on, sort_char_dictionary
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if not len(sys.argv) == 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book = sys.argv[1]
        book_text = get_book_text(book)
        w_count = word_count(book_text)
        c_count = char_count(book_text)
        sorted_chars = sort_char_dictionary(c_count)

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book}...")
        print("----------- Word Count ----------")
        print(f"Found {w_count} total words")
        print("--------- Character Count -------")
        for i in range(0,len(sorted_chars)):
            char = sorted_chars[i]["char"]
            num = sorted_chars[i]["num"]
            print(f"{char}: {num}")
        print("============= END ===============")

main()