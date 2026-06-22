student_data={1:{"name":"Vyom","subject":"python"},

2:{"name":"Vyom","subject":"python"},

3:{"name":"Amrutha","subject":"python"}}
result={}
keys=[]
for key in student_data:
    if student_data [key]["name"] not in keys:
        keys.append(student_data[key]["name"])
        result[key]=student_data[key]
print(result)
        



