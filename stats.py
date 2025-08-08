def count_words(text: str):
    return len(text.split())

def count_chars(text: str):
    char_list = list(text)
    counter: dict = {}
    for char in char_list:
        char = char.lower()
        if char in counter and char != " " and char != "\n":
            counter[char] += 1
        else:
            counter[char] = 1
    return counter

def chars_to_sorted(counter: dict):
    char_list: list = []
    for char in counter:
        character = {"character": char, "count": counter[char]}
        char_list.append(character)
    char_list.sort(reverse=True, key=lambda ele: ele["count"])
    return char_list