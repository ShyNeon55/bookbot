import sys

def get_book_text (path_to_file):
    with open(path_to_file) as f:
        return f.read()

from stats import word_count, character_count, sort_on, sort_char


    
def main ():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    num_words = word_count(book_text)
    char_count = character_count(book_text)
    sorted_result = sort_char(char_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sorted_result:
        print(f'{i["char"]}: {i["num"]}')
    print("============= END ===============")
main()
 
        
