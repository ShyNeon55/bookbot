def word_count (text):
    words = text.split()
    total_words = len(words)
    return total_words



def character_count(text):
    chars = {}
    text = text.lower()
    for char in text:
        if char.isalpha():
            if char in chars:
                chars[char] += 1
            else: chars[char] = 1
    
    return chars


def sort_on(items):
    return items["num"]

def sort_char(chars_dict):
    new_chars = [{"char": a, "num": b} for a, b in chars_dict.items()]
    sorted_chars = sorted(new_chars, key=sort_on, reverse=True)
    return sorted_chars
    



