#42. Count frequency of each element in a list using a dictionary.

elements = ['apple', 'banana', 'orange', 'apple', 'orange', 'banana', 'apple']
frequency = {}
for element in elements:
    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1
print("Element frequency:", frequency)
