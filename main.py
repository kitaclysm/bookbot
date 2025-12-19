from stats import num_words, char_counts, sorted_dict
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    arguments = sys.argv
    if len(arguments) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        filepath = sys.argv[1]
        book_data = get_book_text(filepath)
        # num_separated = num_words(book_data)
        # print(f"Found {num_separated} total words")
        sorted_chars = sorted_dict(char_counts(book_data))
        # print(sorted_dict(char_counts(book_data)))
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {filepath}...")
        print("----------- Word Count ----------")
        print(f"Found {num_words(book_data)} total words")
        for i in range(len(sorted_chars)):
            entry = sorted_chars[i]
            if entry["char"].isalpha():
                print(f"{entry["char"]}: {entry["num"]}")
    return

main()