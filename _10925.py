#Write a function to count how many times each word appears in a sentence.
#Example: "the cat and the dog" → {"the": 2, "cat": 1, "and": 1, "dog": 1}

word_list = [] 

def count(sentence):
    splitted = sentence.split()
    for word in splitted:
        word_list.append(word)
        print(word)

count('the cat and the dog')
print('\n\n')


#Write a program that finds the second largest number in a list without using sorted().
#Example: [10, 5, 20, 8, 15] → 15


num_list = [10, 5, 20, 8, 15]
num_list.remove(max(num_list))
print(max(num_list))