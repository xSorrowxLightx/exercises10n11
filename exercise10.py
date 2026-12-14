#EXERCISE 1

def value_counts(input):
    counter = {}
    for letter in input:
        counter[letter] = counter.get(letter, 0) + 1
    return counter

print(value_counts("supercalifragilisticespialadocious"))

#EXERCISE 2

def has_duplicates(sequence):
    counter = {}
    for letter in sequence:
        counter[letter] = counter.get(letter, 0) + 1
    for key, value in counter.items():
        if value > 1:
            return True
        else:
            return False

print(has_duplicates("unpredictably"))

#EXERCISE 3

def find_repeats(input):
    counter = {}
    for key, value in value_counts(input).items():
        if value > 1:
            counter[key] = value
        else:
            pass
    return counter

print(find_repeats("supercalifragilisticespialadocious"))

#EXERCISE 4

from collections import Counter

counter1 = value_counts("boondollars")
counter2 = value_counts("buildgrist")

def add_counters(dict1, dict2):
    newdict = dict(Counter(dict1) + Counter(dict2))
    return newdict

print(add_counters(counter1, counter2))

#EXERCISE 5

word = 'schooled'
first = word[0:None:2]
second = word[1::2]

print(first, second)

#sick as hell but way too abstract for me rn