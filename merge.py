def merge_sort(data):
    if not isinstance(data, list):
        raise TypeError("нужен список")
    new_list = list(data)  
    if len(new_list) <= 1:
        return new_list
    middle = len(new_list) // 2
    left = merge_sort(new_list[:middle])
    right = merge_sort(new_list[middle:])
    return merge(left, right)
def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1
    return result
