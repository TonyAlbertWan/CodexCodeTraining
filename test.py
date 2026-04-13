import string
s = "cbaebabacd"
p = "abc"
n = len(s)
m = len(p)
if m > n: return []
ans = []
dicts = {char: 0 for char in string.ascii_lowercase}
dictp = {char: 0 for char in string.ascii_lowercase}
for char in p:
    dictp[char] += 1
print(dictp)

for j in range(m):
    dicts[s[j]] += 1
print(dicts)

left = 0
right = m-1 
while right <= n-1:
    if dicts == dictp:
        ans.append(left)
    dicts[s[left]] -= 1
    left += 1
    right += 1
    if right < n:
        dicts[s[right]] += 1
print(ans)
    

    
