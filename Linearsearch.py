def linear_search(data_list, target):
    for index, item in enumerate(data_list):
        if item == target:
            return index
    return -1

# Usage
nums = [10, 50, 30, 70]
print(linear_search(nums, 70))  # Output: 3
