import json
a1 = '{"name": "sanjar", "age":17}'
with open('date.json','w', encoding='utf-8 ') as f:
     f.write(a1)
d = json.loads(a1)
print(d)

