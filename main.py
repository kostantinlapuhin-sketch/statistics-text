def count_words(text):
    words = text.split()
    return len(words)

def find_longest_word(text):
    words = text.split()
    if not words:
        return ""
    return max(words, key=len)
