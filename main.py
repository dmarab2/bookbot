import sys
from stats import count_words, count_chars, sort_dict

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        contents = f.read()
    return contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_string = sys.argv[1]
    book_text = get_book_text(path_string)
    count = count_words(book_text)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_string}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    chara_dict = count_chars(book_text)
    sorted_list = sort_dict(chara_dict)
    print("--------- Character Count -------")
    for dict in sorted_list:
        if dict["char"].isalpha():
            print(f"{dict["char"]}: {dict["num"]}")
    print("============= END ===============")
main()