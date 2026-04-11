nums = [1,1,1,2,2,3]
k = 2
dict = {} 
for i, num in enumerate(nums): 
    if num not in dict:
        dict[num] = 1
    else:
        dict[num] += 1
print(dict)
items = dict.items()
print(items)
sorted_items = sorted(items, key=lambda x: x[1], reverse=True)
print(sorted_items)
top_k = [item[0] for item in sorted_items[:k]]
print(top_k)