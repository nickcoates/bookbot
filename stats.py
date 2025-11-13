def word_count(book_text):
    text = book_text.split()
    counter = 0
    for word in text:
        counter += 1
    return counter

def char_count(book_text):
    char_list = list(book_text.lower())
    found_chars = {}
    for char in char_list:
        if char in found_chars:
            found_chars[char] = found_chars[char] + 1
        else:
            found_chars[char] = 1
    return found_chars

def sort_on(items):
    return items["num"]

def sort_char_dictionary(dict):
    sorted_dict = []
    for char in dict:
        if not char.isalpha():
            continue
        sorted_dict.append({"char": char, "num": dict[char]})

    sorted_dict.sort(reverse=True, key=sort_on)    
    return sorted_dict