import copy
spam = ['A','B','C']
cheese = copy.copy(spam)
cheese[1] = 42

# eggs[1] = 'Hello!'
print(spam)
print(cheese)