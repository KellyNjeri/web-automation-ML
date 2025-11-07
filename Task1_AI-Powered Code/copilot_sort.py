# Write a Python function to sort a list of dictionaries by a specific key
def sort_dicts_by_key(dicts, key):
    return sorted(dicts, key=lambda x: x[key])
# Example usage
data = [{'name': 'Alice', 'age': 30}, {'name': 'Bob', 'age': 25}, {'name': 'Charlie', 'age': 35}]
sorted_data = sort_dicts_by_key(data, 'age')
print(sorted_data)  # Output: [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}]





