#EXERCISE 1

list0 = [1, 2, 3]
list1 = [4, 5]

t = [list0, list1]
print(t)

list1.append(6)
print(t)

#EXERCISE 2

#WE ALREADY DID THIS
#PTSD

#EXERCISE 3
def value_counts(input):
    counter = {}
    for letter in input:
        counter[letter] = counter.get(letter, 0) + 1
    return counter

def most_frequent_letters(input):
    freq = value_counts(input)
    descending = dict(sorted(freq.items(), reverse=True))
    return descending

print(most_frequent_letters('supercalifragilisticespialadocious'))

#EXERCISE 4

def is_anagram(word1, word2):       #from exercise 9
    word1_sort = sorted(word1)
    word2_sort = sorted(word2)

    if word1_sort == word2_sort:
        return True
    else:
        return False

def anagram_finder(input, words):   #from exercise 9
    counter = 0
    log = ()
    word1_sort = sorted(input)
    for word in words:
        word_sorted = sorted(word)
        if is_anagram(word1_sort, word_sorted) == True:
            counter += 1
            log.append(word)
    return log

def anagram_organizer():
    anagram_log = tuple()
    with open('words.txt', "r", encoding="utf-8") as file:
        for line in file:
            word = line.strip().lower()
            
            if is_anagram(word, file) == True:
                list = anagram_finder(word, file)
                anagram_log = anagram_log + list
            else:
                pass
    return anagram_log

print(anagram_organizer())

#EXERCISE 5

def word_distance(word1, word2):
    counter = 0
    if len(word1) != len(word2):
        print("Words not the same length.")
        return False
    else:
        zipped = zip(word1, word2)
        for key, value in zipped:
            if key == value:
                counter += 1
            else:
                pass
    return counter

print(word_distance("house", "mouse"))

#EXERCISE 6

file = open("words.txt", "r", encoding="utf-8")

def metathesis_pair(input):
    cleanword = input.strip().lower()
    anafind = anagram_finder(cleanword, file)
    for entry in anafind:
        if len(entry) == len(cleanword):
            diff_count = sum(1 for c1, c2 in zip(entry, cleanword) if c1 == c2)
            if diff_count == 1:
                pairs = entry
                print(pairs)
    #print(f"Your word, {cleanword}, has {len(pairs)} pairs.")
    #print(pairs)

print(metathesis_pair("two"))

#is not workin ;_;
