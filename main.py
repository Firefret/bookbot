from stats import count_words, count_chars, chars_to_sorted
import sys

def get_book_text(path: str):
    with open(path, 'r') as f:
        file_contents :str = f.read()
        return file_contents

def main():
    try:
        if len(sys.argv) < 2 or len(sys.argv) > 2 or type(sys.argv[1]) != str:
            print("Usage: python3 main.py <path_to_book>")
            sys.exit(1)
        book_path: str = sys.argv[1]
        book_text :str = get_book_text(book_path)
        word_count :int = count_words(book_text)
        char_count :dict = count_chars(book_text)
        sorted_chars :list = chars_to_sorted(char_count)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_path}...")
        print("----------- Word Count ----------")
        print(f"Found {word_count} total words")
        print("--------- Character Count -------")
        for char in sorted_chars:
            print(f"{char["character"]}: {char["count"]}")
        print("============= END ===============")
    except Exception as e:
        print(e)

main()