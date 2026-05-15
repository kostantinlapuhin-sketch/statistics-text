def count_letter_frequency(text):
    frequency = {}
    for char in text.lower():
        if char.isalpha():
            frequency[char] = frequency.get(char, 0) + 1
    return frequency

def main():
    text = input("Введіть текст: ")
    print(f"Кількість слів: {count_words(text)}")
    print(f"Найдовше слово: {find_longest_word(text)}")
    freq = count_letter_frequency(text)
    for letter, count in sorted(freq.items(), key=lambda x: x[1], reverse=True):
        print(f"  '{letter}': {count}")

if __name__ == "__main__":
    main()
