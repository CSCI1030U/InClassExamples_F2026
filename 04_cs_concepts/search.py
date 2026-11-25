# O(n)
def linear_search(items, target):
    comparison_count = 0
    for i in range(len(items)):
        comparison_count += 1
        if items[i] == target:
            # print(f'linear_search: {comparison_count = }')
            return i , comparison_count
    # print(f'linear_search: {comparison_count = }')
    return None, comparison_count

# print(f'{linear_search([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20], 4) = }')
# print(f'{linear_search([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20], 31) = }')

# draw a graph of the operation counts

print('Linear search:')
scale_factor = 100
for n in [1000, 2000, 3000, 4000, 5000]:
    index, comparisons = linear_search(range(n), -1)
    print(f'{n:05d}:' + '*' * (comparisons // scale_factor))

# O(log n)
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    comparison_count = 0
    while low <= high:
        middle = (low + high) // 2
        comparison_count += 1
        if items[middle] == target:
            # found it!
            # print(f'binary_search: {comparison_count = }')
            return middle, comparison_count
        elif items[middle] > target:
            # search the first half of the list
            high = middle - 1
        else: # items[middle] < target
            # search the second half of the list
            low = middle + 1
    # print(f'binary_search: {comparison_count = }')
    return None, comparison_count

# print(f'{binary_search([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20], 4) = }')
# print(f'{binary_search([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20], 31) = }')

# draw a graph of the operation counts

print('Binary search:')
for n in [1000, 2000, 3000, 4000, 5000]:
    index, comparisons = binary_search(range(n), -1)
    print(f'{n:05d}:' + '*' * comparisons)