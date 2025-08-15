def count_words(book_contents):
    count = 0
    word_list = book_contents.split()
    for word in word_list:
        count += 1
    return count

def count_chars(book_contents):
    char_dict = {}
    for word in book_contents:
        for letter in word:
            low_letter = letter.lower()
            if low_letter in char_dict:
                char_dict[low_letter] += 1
            else:
                char_dict[low_letter] = 1
    return char_dict

def sort_dict(char_dict):
    dict_list = []
    for key in char_dict:
        dict_list.append({"char":key, "num":char_dict[key]})
    
    def sort_on(items):
        return items["num"]
    
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list