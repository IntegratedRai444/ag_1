# Practical 7(a)

sentence = input("Enter a string: ")
words = sentence.split()  # Split sentence into words

# Create dictionary with word as key and its length as value
word_length_dict = {word: len(word) for word in words}

print("Word Length Dictionary:", word_length_dict)
