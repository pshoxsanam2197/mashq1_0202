# 1.6
values = [12, 5, 8, 19, 3, 15]

max_val = max(values)
min_val = min(values)
print( max_val)
print( min_val)

difference = max_val - min_val
print( difference)

max_index = values.index(max_val)
print( max_index)

values.remove(min_val)
print( values)
