def num_words(string):
    divided_text = string.split()
    return len(divided_text)

def char_counts(data):
    char_dict = {}
    for i in range(len(data)):
        char = data[i].lower()
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def sort_on(dictio):
    return dictio["num"]

def sorted_dict(dictio):
    holder = []
    for key in dictio:
        holder.append({"char": key, "num": dictio[key]})
    holder.sort(reverse=True, key=sort_on)
    return holder