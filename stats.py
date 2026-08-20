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

# def sort_on(dictio: tuple[str, int]) -> int:
#     return dictio["num"]
def sort_on(dictio: tuple[str, int]) -> int:
    return dictio[1]

def chars_dict_to_sorted_list(char_counts: dict[str, int]) -> list[tuple[str, int]]:
    tlist = []
    for key in char_counts:
        tlist.append((key, char_counts[key]))
    # tlist.sorted(reverse=True, key=sort_on)
    return sorted(tlist, reverse=True, key=sort_on)

def sorted_dict(dictio: dict[str, int]) -> list[tuple[str, int]]:
    holder = []
    for key in dictio:
        holder.append({"char": key, "num": dictio[key]})
    holder.sort(reverse=True, key=sort_on)
    return holder