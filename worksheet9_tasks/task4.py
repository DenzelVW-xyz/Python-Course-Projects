correct_strings = False

filename = "words.txt"


def letter_check(word):
    for letter in word:
        if letter.isalpha():
            pass
        else:
            return False
    return True


while correct_strings != True:
    word1, word2, word3 = (input("Enter your words: ").strip() for _ in range(3))
    if letter_check(word1) and letter_check(word2) and letter_check(word3):
        correct_strings = True
    else:
        print("Make sure words only contain letters!")

with open(filename, "w") as file:
    file.write(f"{word1}\n{word2}\n{word3}")
