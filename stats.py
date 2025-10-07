def word_count(text):
    words = text.split()
    return len(words)
def char_count(text):
    character_count = {}
    lowercase_book = text.lower()
    for char in lowercase_book:
        if char in character_count:
            character_count[char] = character_count[char] + 1
        else: 
            character_count[char] = 1
    return character_count
def sorted_list(character_count):
    items = []
    for ch, count in character_count.items():
        if ch.isalpha():
            items.append({"char" : ch,  "num" : count})
    def sort_item(item):
        return item["num"]
    items.sort(key=sort_item, reverse=True)
    return items