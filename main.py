from stats import get_num_words, get_characters_count, sorted_list
import sys

def get_book_text(file_path):
  with open(file_path) as f:
    file_contents = f.read()
    return file_contents


def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

  book_path = sys.argv[1]

  book_text = get_num_words(get_book_text(book_path))
  characters_count = get_characters_count(get_book_text(book_path))
  sorted_results = sorted_list(characters_count)

  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {book_path}...")
  print("----------- Word Count ----------")
  print(f"Found {book_text} total words")
  print("--------- Character Count -------")
  for item in sorted_results:
    if item['char'].isalpha():
      print(f"{item['char']}: {item["num"]}")
  print("============= END ===============")








main()