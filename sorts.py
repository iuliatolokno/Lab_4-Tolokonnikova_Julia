def bubble_sort(data):
    if not isinstance(data, list):
        raise TypeError("нужен список")
    new_list = list(data)  
    n = len(new_list)
    for i in range(n):
        for j in range(n - 1 - i):
            if new_list[j] > new_list[j + 1]:
                new_list[j], new_list[j + 1] = new_list[j + 1], new_list[j]
    return new_list
