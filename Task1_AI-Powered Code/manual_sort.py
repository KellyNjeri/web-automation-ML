# Manual function to sort list of dictionaries
def sort_by_key(data, key):
    return sorted(data, key=lambda x: x[key])
