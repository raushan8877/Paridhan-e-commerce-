def max_element_tuple(s):
    max = 0
    for i in s:
        if i[1] > max:
            max = i[1]
    return max
print(max_element_tuple((('a', 3), ('b', 5), ('c', 2))))  # Output should be 5