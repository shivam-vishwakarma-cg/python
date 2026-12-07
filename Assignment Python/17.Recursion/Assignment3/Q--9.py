def count_vowels(text: str, index: int = 0):
    if index == len(text):
        return 0
    is_vowel = 1 if text[index] in "aeiou" else 0
    return is_vowel + count_vowels(text, index + 1)


total = count_vowels("qojnfosdjioqubwiheacjo")
print(total)