import string

def largest_word(sentence):
    largest = ""
    for word in sentence.split():
        word = word.strip(string.punctuation)
        if len(word) > len(largest):
            largest = word
    return largest
