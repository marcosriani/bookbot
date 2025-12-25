
def get_num_words(text):
  count = 0
  for _ in text.split():
    count += 1

  return count

def get_characters_count(text):
  characters_count = {}

  for char in text.lower().replace(" ", ""):
    if char in characters_count:
      characters_count[char] += 1
    else:
      characters_count[char] = 1

  return characters_count


def sorted_list(dict_to_sort):
  list_of_char = []

  def short_on(items):
    return items["num"]

  for item in dict_to_sort:
    new_dict = {}
    new_dict['char'] = item
    new_dict['num'] = dict_to_sort[item]
    list_of_char.append(new_dict)

  list_of_char.sort(reverse=True, key=short_on)

  return list_of_char



