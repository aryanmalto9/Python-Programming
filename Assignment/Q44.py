#44. Merge two dic􀆟onaries. If a key exists in both, add their values.

dict1 = {'a': 100, 'b': 200, 'c': 300}
dict2 = {'b': 150, 'c': 250, 'd': 400}

merged_dict = dict1.copy()
for key, value in dict2.items():
    if key in merged_dict:
        merged_dict[key] += value
    else:
        merged_dict[key] = value
print("Merged Dictionary:")
print(merged_dict)
