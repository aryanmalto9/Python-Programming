#43. Sort a list of tuples based on the second element.

tuples_list = [(1, 3), (4, 1), (5, 2), (2, 4)]
sorted_list = sorted(tuples_list, key=lambda x: x[1])
print("Sorted list based on second element:", sorted_list)
