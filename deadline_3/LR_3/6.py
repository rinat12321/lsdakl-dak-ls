def deep_flatten(lst):
    if not lst:
        return []

    first = lst[0]
    rest = deep_flatten(lst[1:])

    if isinstance(first, list):
        return deep_flatten(first) + rest
    return [first] + rest


complex_list = list((1, list((2, list((3, 4)), 5)), 6, list((list((7,)), 8))))
print(deep_flatten(complex_list))
