d = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'cherry': 'crimson'}
print("Original dictionary:", d)
sorted_keys = dict(sorted(d.items()))
print("Sorted by keys:", sorted_keys)
sorted_values = dict(sorted(d.items(), key=lambda item: item[1]))
print("Sorted by values:", sorted_values)
