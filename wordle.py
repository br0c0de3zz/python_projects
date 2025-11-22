import random as r
def word_list():
    with open("5letterword.txt", "r") as fle:
        words = fle.read().split()
    return words
def random_word(list1):
    word1 = r.choice(list1)
    return word1
def is_real_word(guess, list89):
    return guess in list89
def check_guess(guess, word):
    result = ["_"] * 5
    letter_count = {}
    for ch in word:
        letter_count[ch] = letter_count.get(ch, 0) + 1

    for i in range(5):
        if guess[i] == word[i]:
            result[i] = "X"
            letter_count[guess[i]] -= 1

    for i in range(5):
        if result[i] == "X":
            continue
        if guess[i] in letter_count and letter_count[guess[i]] > 0:
            result[i] = "O"
            letter_count[guess[i]] -= 1

    return "".join(result)
def next_guess(list7):
    while True:
        guess = input("choose a word: ").lower()
        if guess in list7:
           return guess
        print("the word is not in the list")
def play():
    words = word_list()
    goal = random_word(words)
    for i in range(6):
        guess = next_guess(words)
        feedb = check_guess(guess, goal)
        print(feedb)
        if guess == goal:
            print("you won!")
            return
    print("you lost!")
    print("the word was:", goal)
play()






