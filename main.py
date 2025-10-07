from stats import word_count, char_count, sorted_list
import sys

def main():
    def get_book_text(path_to_book):
        with open(path_to_book) as f:
            return f.read()
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:

        text = get_book_text(sys.argv[1])
        characters = char_count(text)
        sorted_characters = sorted_list(characters)

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(f"Found {word_count(text)} total words")
        print("--------- Character Count -------")
        for item in sorted_characters:
            print(f"{item['char']}: {item['num']}")
        print("============= END ===============")
main()

    
