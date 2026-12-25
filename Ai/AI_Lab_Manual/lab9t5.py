"""Lab 9, Task #05: Define count_vowels() and count vowels in a sample string."""


def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)


sample_text = "Saad Bin Riaz"
vowel_count = count_vowels(sample_text)
print(f"Number of vowels in '{sample_text}': {vowel_count}")
