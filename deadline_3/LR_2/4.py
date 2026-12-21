def my_range(start, end, step=1):
    current = start
    if step > 0:
        while current < end:
            yield current
            current = round(current + step, 10)
    elif step < 0:
        while current > end:
            yield current
            current = round(current + step, 10)


for i in my_range(1, 3, 0.5):
    print(i)
