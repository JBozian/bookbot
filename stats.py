def get_word_count(full_text):
    words = full_text.split()
    return len(words)

def every_letter_count(entire_text):
    every_symbol = dict()
    every_character = list(entire_text.lower())
    for i in every_character:
        if i in every_symbol.keys():
            every_symbol[i] += 1
        else:
            every_symbol[i] = 1
    return every_symbol

def sort_descending(random_dict):
    return random_dict["num"]

def set_only_alpha(random_dict):
    new_list = []

    for key, value in random_dict.items():
        if key.isalpha():
            new_list.append({"char": key, "num": value})
        new_list.sort(key=sort_descending, reverse=True)
    return new_list
